"""Offline integrity and consistency checks. No model or private dataset access."""
import csv, hashlib, json, statistics, subprocess, sys, tempfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parent
geo,mor,mem=[root/name for name in ('GEO-01','MOR-01','MEM-01')]
def read(p):
    return json.loads(p.read_bytes())
for d in (geo,mor,mem):
    for line in (d/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        assert hashlib.sha256((d/name).read_bytes()).hexdigest()==digest,name
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    for f in geo.glob('*/*.json'):
        (work/f.parent.name).mkdir(exist_ok=True)
        (work/f.parent.name/f.name).write_bytes(f.read_bytes())
    subprocess.run([sys.executable,'-B',geo/'summarize.py'],cwd=work,check=True,stdout=subprocess.DEVNULL)
    assert (work/'metrics.csv').read_bytes()==(geo/'metrics.csv').read_bytes()
rows=list(csv.DictReader((geo/'metrics.csv').open()))
assert len(rows)==24 and all(int(r['new75'])==16 for r in rows)
for prefix,target in [(('oft71','pairedoft181','pairedoft197'),171),(('r71','pairedreplicate181','pairedreplicate197'),0)]:
    retained=[int(r['baseline'])-int(r['lost']) for r in rows if r['subject']=='old' and r['trial'] in prefix]
    assert len(retained)==3 and sum(retained)==target
print('GEO-01: 24 exact rows, paired retention verified')
assert read(mor/'results.json')==read(mor/'replay/results.json')
assert {(r['seed'],r['cap']) for r in read(mor/'results.json')}=={(s,c) for s in [17,29,43] for c in [4,8]}
for r in read(mor/'results.json'):
    assert r['fixed']==r['adaptive']==r['rule']==r['n']==4096
timings=read(mor/'timings.json')
assert len(timings)==9
assert [x[:4] for x in timings]==[x[:4] for x in read(mor/'replay/timings.json')]
assert all(x[2]==4096 and x[4]>0 for x in timings)
assert round(statistics.mean(x[3] for x in timings if x[1]=='adaptive'),2)==4.51
print('MOR-01: original and repeat agree on accuracy and depths')
agg=read(mem/'aggregate.json')
allowed=set('top1 top3 mrr ms p95 none_correct false_abstain including_abstain answerability_auc median_plus_bge'.split())
assert set(agg)==set('bm25 gemma bge qwen rerank hs hs2 short_hs short_hs2'.split())
for name,x in agg.items():
    assert set(x)<=allowed and all(type(v) in (int,float) for v in x.values())
    assert 0<=x['top1']<=x['top3']<=24
    if name.startswith(('hs','short')):
        assert x['including_abstain']+x['none_correct']==26
        assert 0<=x['none_correct']<=4
print('MEM-01: nine aggregate rows consistent. Private traces excluded.')
