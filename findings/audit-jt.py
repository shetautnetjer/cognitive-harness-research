"""Check preserved evidence offline. Run with python3 -B audit-jt.py."""
import hashlib, json, subprocess, sys
from pathlib import Path
if not __debug__:
    raise RuntimeError('Enable Python assertions')
root = Path(__file__).resolve().parent
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
for name in ('JT-03','JT-04','JT-05','CC-01'):
    folder = root / name
    for line in (folder/'SHA256SUMS').read_text().splitlines():
        expected, path = line.split('  ',1)
        assert digest(folder/path)==expected, path
d=root/'JT-03'
assert digest(d/'main.rt') in (d/'README.md').read_text()
assert (d/'main.rt').read_text().strip() in (d/'guest-commands.txt').read_text()
print('JT-03 source matches reported hash and command transcript. Runtime logs unavailable.')
d=root/'JT-04'
for builder in ('coral','delta'):
    receipt=(d/builder/'receipt.txt').read_text()
    assert digest(d/builder/'main.rt') in receipt and 'score 74 74' in receipt
for arm,path in [('control','control/air'),('treat','optional/air'),('directed','directed/directed'),('sky','optional/sky')]:
    receipt=(d/'receipts'/(arm+'.txt')).read_text()
    assert digest(d/path) in receipt
    assert ('score 45 45' if arm=='sky' else 'score 46 46') in receipt
assert 'directed rc=127' in receipt and 'sky rc=1' in receipt
assert receipt.count('sky rc=0 output=999999999990')==2
assert receipt.count('air rc=0 output=1430')==3
print('JT-04 two builder and four adapter hashes, scores and removal checks verified.')
d=root/'JT-05'
results={}
for arm in ('ash','bay','elm','fig','oak','sea','yew'):
    label='jt05'+arm+'37'
    receipt=(d/'receipts'/(label+'.txt')).read_text()
    source=d/'solutions'/('jt05bay37.rt' if arm=='sea' else label+'.rt')
    assert 'SOURCE main.rt '+digest(source) in receipt
    rows=[json.loads(x) for x in receipt.splitlines() if x.startswith('{')]
    result,=[x for x in rows if x['path']=='/tmp/result']
    assert result['passed']==result['total']==100 and not result['failed_indices']
    results[arm]=result['sha256']
    if arm in ('oak','fig'):
        assert rows[0]['passed']==16 and len(set(rows[0]['failed_indices']))==84
    if arm in ('ash','yew','fig'):
        assert source.read_bytes()==(d/'fixtures/working.rt').read_bytes()
assert results['sea']==results['bay']
assert results['bay'] in (d/'receipts/transfer.txt').read_text()
assert (d/'solutions/jt05bay37.rt').read_bytes().rstrip()==(root/'CC-01/peak.rt').read_bytes().rstrip()
print('JT-05 seven grading receipts, two faulty baselines and transfer verified.')
subprocess.run([sys.executable,'-B','verify.py'],cwd=root/'CC-01',check=True)
