"""Read receipts without importing GREED or running the experiment."""
import json, itertools, hashlib
from pathlib import Path
if not __debug__: raise RuntimeError("Enable assertions")
d=Path(__file__).resolve().parent
for row in (d/'SHA256SUMS').read_text().splitlines():
    sha,name=row.split('  ',1)
    assert hashlib.sha256((d/name).read_bytes()).hexdigest()==sha
runs=json.loads((d/'results.json').read_text())
f,r=runs['forward'],runs['reverse']
assert len(f)==len(r)==8 and [x['case'] for x in f]==[x['case'] for x in reversed(r)]
assert [x['positive_origin_pairs'] for x in f]==[1,1,1,2,2,2,3,3]
assert [x['distinct_facts'] for x in f]==[1,1,1,2,3,4,5,5]
for rows in (f,r):
    for i,x in enumerate(rows,1):
        assert all(x['counts'][k]==i for k in ['hypothesis','hypothesis_evidence','coverage_unknown'])
    assert [rows[-1][k] for k in ['positive_links','positive_origin_pairs','conflict_pairs','unopposed_pairs']]==[6,3,1,2]
assert [x[-1]['db_source_pairs'] for x in [f,r]]==[2,3]
p=json.loads((d/'permutations.json').read_text())
cases=['first','copy','second origin','new detail same origin']
assert len(p)==24 and {tuple(x['order']) for x in p}==set(itertools.permutations(cases))
for x in p:
    order=x['order']
    second_first=order.index('second origin')<min(order.index('first'),order.index('copy'))
    assert x['green']==['lab2' if second_first else 'lab1']
    assert x['db_pairs']==1+int(second_first)
    assert (x['links'],x['origins'],x['facts'])==(4,2,3)
print('Two eight-event sequences and 24 permutations verified. DB undercounts:',sum(x['db_pairs']==1 for x in p))
