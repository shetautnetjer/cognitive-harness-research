"""Offline audit. Provider inputs are observed correctness flags, not a live replay."""
import csv, json
from pathlib import Path

b = Path(__file__).resolve().parent
a = b.parent / 'MEM-01-skill-discovery'

def load(folder, key):
    return json.loads((folder / (key + '.json')).read_text())

def scores(folder, expected):
    with (folder / 'scores.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert [int(x['case']) for x in rows] == list(range(1, expected+1))
    data = {k: [int(x[k]) for x in rows] for k in rows[0] if k != 'case'}
    assert all(set(v) <= {0, 1} for v in data.values())
    print(folder.name, {k: sum(v) for k,v in data.items()})
    return data

old = scores(a, 24)
y1 = [x[0] for x in load(a, 'protocol')['test']]
for k in ['router', 'lexical']:
    assert old[k] == [x == y for x,y in zip(load(a,'predictions')[k], y1)]
assert [sum(old[k]) for k in ('auto','with_suggestions','lexical','router')] == [8,13,20,22]
new = scores(b, 36)
y2 = [x[0] for x in load(b,'protocol')['R']]
local = load(b,'local')
assert len(y2) == len(local) == 36
assert all(y2.count(k)==6 for k in 'SPJONA')
assert all(y in x['rank'][:2] for x,y in zip(local,y2) if y in 'SPJO')
assert new['local'] == [x['label'] == ('N' if y=='A' else y) for x,y in zip(local,y2)]
for allow_none in (False, True):
    remote = [x['p'] < .65 or (x['label']=='N' and not allow_none) for x in local]
    hits = [j if r else l for r,j,l in zip(remote,new['jev'],new['local'])]
    unseen = sum(h for h,y in zip(hits,y2) if y in 'JO')
    if not allow_none:
        assert hits == new['hybrid']
    assert (sum(remote),sum(hits),unseen) == ((18,30,7) if allow_none else (26,35,12))
for k in new:
    print(k, [sum(h for h,y in zip(new[k],y2) if y in g) for g in ('SP','JO','NA')])
assert [sum(new[k]) for k in ('auto','suggested','local','jev','bge_jev','hybrid','jev80')] == [12,19,20,34,34,35,33]
