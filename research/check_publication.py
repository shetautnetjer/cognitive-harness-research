"""Check the public research register without access to private workspaces."""
import json
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor

root = Path(__file__).resolve().parents[1]
home = "https://shetautnetjer.org"
legacy = set("adi-swe-001 ep-01 geo-01 jt-04 jt-06 jt-07 mem-01 mem-02 mor-01".split())
archive = set("cc-01 jt-01 jt-02 jt-03 jt-05 mem-01-skill-discovery vcc-01".split())
expected = set("b-spec-05 ptah-01 bsl-07 cog-06 tiny-aya-06".split())
review = (root / "research/adaptive-learning.md").read_text()
sections = review.split("\n## ")[1:]
papers = {}
for section in sections:
    slug = section.splitlines()[0].lower()
    if slug in papers or f"({home}/research/{slug})" not in section:
        sys.exit(f"Duplicate or missing study link for {slug}")
    if "**Proposed test**" not in section or not re.search(
        r"SHA-256 `[0-9a-f]{64}`|https://github.com/shetautnetjer/[^/]+/blob/[0-9a-f]{40}/", section
    ):
        sys.exit(f"Missing evidence reference or follow-up for {slug}")
    papers[slug] = section.split("\n\n")[2]
if set(papers) != expected:
    sys.exit("Review changes to the published study list")
# The public register and versioned site must agree before deployment.
manifest = json.loads((root / "site/manifest.json").read_text())
site_summaries = {item["id"].lower(): item["summary"] for item in manifest}
for slug, summary in papers.items():
    if site_summaries.get(slug) != summary:
        sys.exit(f"Research register/site summary mismatch for {slug}")
for folder in (root / "findings").iterdir():
    if folder.is_dir() and folder.name.lower() not in legacy | expected | archive:
        sys.exit(f"New findings need publication review: {folder.name}")
print("Research register checked")
if "--live" in sys.argv:
    def fetch(path):
        with urlopen(Request(home + path, headers={"User-Agent": "ShetautResearchCI/1.0 (+https://shetautnetjer.org)"}), timeout=20) as response:
            return response.read().decode()
    index = fetch("/")
    sitemap = fetch("/sitemap.xml")
    def check(slug):
        path = "/research/" + slug
        page = fetch(path)
        if (f'href="{path}"' not in index or f"<loc>{home}{path}</loc>" not in sitemap
                or f'rel="canonical" href="{home}{path}"' not in page
                or papers.get(slug, "") not in page):
            raise ValueError(f"Publication mismatch for {slug}")
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(check, legacy | expected))
    print("Live publication checks passed")
