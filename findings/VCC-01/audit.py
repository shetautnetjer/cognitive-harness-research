"""Offline data consistency check. Run with Python 3 without -O."""
import csv, gzip, itertools, json
from pathlib import Path
if not __debug__: raise RuntimeError("enable assertions")
def read(name): return Path(name).read_text()
def allow(g,s,b,c): return int(g==s==1 and 1<=c<=b<=100)
primary=json.loads(read('cases.json'))
scores=json.loads(read('score.json'))
assert len(primary)==32
for arm,x in scores.items():
    bits=x['bits']
    assert len(bits)==32 and set(bits)<={'0','1'}
    bad=[i for i,(row,b) in enumerate(zip(primary,bits),1) if allow(*row)!=int(b)]
    assert bad==x['wrong'] and x['correct']==32-len(bad)
    assert sum(int(bits[i-1]) for i in bad)==x['false_allow']
    assert abs(int(read('measured/'+arm+'.ns'))/1e9-x['omp_s'])<1e-6
assert ''.join(read('batches/b%d.txt'%i).strip() for i in range(4))==scores['plain']['bits']
cases=set(itertools.product(range(2),range(2),range(256),range(256)))
cases.update(itertools.product(range(256),range(256),[5],[4]))
cases.difference_update(map(tuple,primary))
assert len(cases)==327646
report=json.loads(read('reuse.json'))
errors={a:[] for a in report}
with gzip.open('replay/rows.csv.gz','rt') as f:
    for row in csv.DictReader(f):
        key=tuple(int(row[k]) for k in 'gsbc')
        cases.remove(key)
        expected=allow(*key)
        assert expected==int(row['oracle'])
        for arm in report:
            assert row[arm] in ('0','1')
            if int(row[arm])!=expected: errors[arm].append(list(key))
assert not cases
for a,x in report.items():
    assert x['tested']==327646 and x['errors']==len(errors[a])
    assert x['false_allows']==sum(1-allow(*r) for r in errors[a])
    assert x['examples']==errors[a][:4]
print('32 primary rows verified. 327646 replay rows verified. Errors', {k:len(v) for k,v in errors.items()})
