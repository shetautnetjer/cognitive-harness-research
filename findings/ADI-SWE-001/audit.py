"""Offline receipt checks only. Does not execute targets."""
import ast, hashlib, json, sys
from pathlib import Path
if not __debug__: raise RuntimeError("Enable assertions")
base=Path(__file__).resolve().parent
def read(name):return (base/name).read_text()
for line in read('SHA256SUMS').splitlines():
    digest,path=line.split('  ',1)
    assert hashlib.sha256((base/path).read_bytes()).hexdigest()==digest,path
assert len(read('commits.txt').splitlines())==11
check=read('check-repeat.log')
assert '21 manifest rows, 40 files' in check and '75 passed, 0 failed, 0 skipped' in check
assert check.split('\n',1)[1]==read('checker.log')
assert '2 passed' in read('m1/pytest.log')
for n in (2,4):assert f'0 tests failed out of {n}' in read('m1/ctest.log')
for step,end in [('retry2','failures=3, errors=1)'),('pathonly','errors=1)'),('pathgit','OK')]:
    log=read('m1/'+step+'.log')
    assert 'Ran 18 tests' in log and log.strip().endswith(end)
print('M1 pytest 2/2, environment diagnostics 14/18, 17/18, 18/18')
k=json.loads(read('m2/kernels.json'))
assert k['host_release_distinct'] and len(set(k['guest_releases']))==2
assert 'unsupported' in read('m2/screen.log') and read('m2/readback.txt').strip()=='ORCHID001'
assert len({x.split()[0] for x in read('m2/capture-hashes').splitlines()})==2
print('M2 partial: failed service, successful X11 readback')
rows=[ast.literal_eval(l.split(' ',1)[1]) for l in read('m3/loads.txt').splitlines()]
for key,counts in dict(artifact=[1,1,1],observation=[2,2,2],hypothesis=[1,2,3],hypothesis_evidence=[1,2,3],coverage_unknown=[2,4,6],tool_run=[2,2,3]).items():
    assert [r[key] for r in rows]==counts
print('M3 observations stable, hypotheses and links increased')
d=json.loads(read('m4/response-metadata.json'))
assert len(read('m4/questions.tsv').splitlines())==12
for key,n in [('Area',11),('Tile',15),('Disc',19),('new',36),('main',3),('add_points',3)]:
    assert d[key][0][0]['line']==n
assert [v['line'] for v in d['area'][0]]==[12,24,30]
assert [v['line'] for v in d['shapes'][1][0]['references'] if v['by_name']]==[46,55]
assert [(r['relative_path'],r['line']) for r in d['add_points_refs'][0]['references']]==[('src/main.cpp',5),('src/score.h',2)]
assert d['score']==d['score.h']==[]
print('M4 line evidence consistent with 6/6 Rust, 4/6 C++ including manual signature review')
a,b=read('m5/trees').splitlines()
assert a==b and len(a)==40
gate=json.loads(read('m5/gate.json'))
assert gate['verdict']=='pass' and gate['offline'] and int(read('m5/gate.rc'))==0
for rev in ('base','head'):
    for test in ('cargo check','cargo test'):assert gate['steps'][rev][test]['exit']==0
assert '1 passed; 0 failed' in read('m5/cargo.log') and '443' in read('m5/probe.txt')
print('M5 tree equality, one test, gate pass and separate development egress receipt')
