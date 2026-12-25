"""Refresh only allowlisted public main revisions and already-public report links.
No private source, commit messages, authors, credentials, or raw telemetry.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAP = ROOT / "site/public-source.json"
WORKER = ROOT / "site/worker.mjs"
OWNER = "shetautnetjer"
RESEARCH = "cognitive-harness-research"
REPOS = ("ptah", "LANG", "cognitive-sdk", "cognitive-harness", "Swan", "spread-wings")
SHA = re.compile(r"[0-9a-f]{40}\Z")
REPORT = re.compile(r"findings/[A-Za-z0-9][A-Za-z0-9_-]{0,100}\.md\Z")
MARK = re.compile(r"(?m)^const publicSource = .+;$")

def run(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True).strip()

def api(path):
    return json.loads(run("gh", "api", path))

def main_sha(name):
    meta = api(f"repos/{OWNER}/{name}")
    if meta["private"] or meta["visibility"] != "public" or meta["default_branch"] != "main" or meta["full_name"].lower() != f"{OWNER}/{name}".lower():
        raise ValueError(f"Not an allowlisted public main: {name}")
    sha = api(f"repos/{OWNER}/{name}/branches/main")["commit"]["sha"]
    if not SHA.fullmatch(sha):
        raise ValueError("Malformed main revision")
    return sha

def validate(data):
    if set(data) != {"repositories","reports","updated"} or tuple(r["name"] for r in data["repositories"]) != REPOS:
        raise ValueError("Unexpected source inventory")
    for r in data["repositories"]:
        if set(r) != {"name","sha"} or not SHA.fullmatch(r["sha"]):
            raise ValueError("Malformed source record")
    rep = data["reports"]
    if set(rep) != {"sha","paths"} or not SHA.fullmatch(rep["sha"]) or not rep["paths"] or rep["paths"] != sorted(set(rep["paths"])) or any(not REPORT.fullmatch(p) for p in rep["paths"]):
        raise ValueError("Malformed report inventory")
    if dt.date.fromisoformat(data["updated"]).isoformat() != data["updated"]:
        raise ValueError("Invalid modification date")

def encoded(data):
    return "const publicSource = " + json.dumps(data, ensure_ascii=True, separators=(",",":")) + ";"

def refresh():
    # Work only from a freshly fetched remote main object, never unmerged content.
    research = main_sha(RESEARCH)
    ref = run("git","rev-parse","origin/main")
    if research != ref:
        raise ValueError("Fetch the exact current public research main before refresh")
    report_sha = run("git","log","-1","--format=%H",research,"--","findings")
    run("git","diff","--exit-code",report_sha,research,"--","findings")
    paths = sorted(p for p in run("git","ls-tree","-r","--name-only",report_sha,"findings").splitlines() if REPORT.fullmatch(p))
    # Avoid self-triggering website-only commits; pin last findings change.
    data = {"repositories":[{"name":n,"sha":main_sha(n)} for n in REPOS],
            "reports":{"sha":report_sha,"paths":paths}}
    old = json.loads(SNAP.read_text()) if SNAP.exists() else {}
    data["updated"] = old.get("updated") if {k:v for k,v in old.items() if k!="updated"} == data else dt.datetime.now(dt.timezone.utc).date().isoformat()
    validate(data)
    SNAP.write_text(json.dumps(data,indent=2)+"\n")
    return data

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh",action="store_true")
    args = ap.parse_args()
    data = refresh() if args.refresh else json.loads(SNAP.read_text())
    validate(data)
    code = WORKER.read_text()
    line = encoded(data)
    if args.refresh:
        if len(MARK.findall(code)) != 1:
            raise ValueError("Expected one publicSource marker")
        WORKER.write_text(MARK.sub(lambda _:line,code))
    elif MARK.findall(code) != [line]:
        raise ValueError("Worker source inventory diverges from checked snapshot")
    print(f"Public inventory: {len(data['repositories'])} repositories, {len(data['reports']['paths'])} report links; dated {data['updated']}")
