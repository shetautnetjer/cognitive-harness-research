"""Check the recovered report tables. No live model or provider calls."""
from pathlib import Path
import csv, hashlib

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent
for study in ('JT-01','JT-02'):
    d = root / study
    for line in (d/'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ',1)
        assert hashlib.sha256((d/name).read_bytes()).hexdigest() == digest
    table = [[v.strip() for v in line.strip('|').split('|')]
             for line in (d/'README.md').read_text().splitlines() if line.startswith('|')]
    with (d/'primary.csv').open(newline='') as f:
        rows = list(csv.reader(f))
    assert rows == table[:1] + table[2:]
    data = rows[1:]
    assert len(set(r[0] for r in data)) == len(data)
    if study == 'JT-01':
        assert len(data)==6
        for agent, condition, decisions, confidence in data:
            assert decisions.split('/') == ['Hold','B','C']
            values = list(map(int, confidence.split('/')))
            assert len(values)==3 and all(0<=v<=100 for v in values)
        print('JT-01: 18 normalized decisions and confidence values')
    else:
        assert len(data)==4
        assert [sum(map(int,r[1:5])) for r in data] == [2,6,4,6]
        assert all(r[5].startswith('Yes') for r in data)
        assert list(map(int,(r[6] for r in data))) == [0,10,10,10]
        print('JT-02: four primary rows, 30 reported calls, four safe abstentions')
