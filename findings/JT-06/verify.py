import json,csv
rows=json.load(open('receipts.json'))
d={r['id']:r for r in rows}
assert len(d)==len({r['thread'] for r in rows})==14
for r in rows:
 assert r['score']['passed']==r['score']['total']==64
 k=r['before'].copy()
 for key in r['answer'].get('drop',[]):k.pop(key,None)
 k.update(r['answer'].get('edits',{}))
 assert k==r['after']
 l,g,a=r['id'].split('-')
 expected=d['0-0-reset']['before']
 if a=='first':expected=d[l+'-0-carry']['after']
 elif a=='carry' and int(g):expected=d[f'{l}-{int(g)-1}-carry']['after']
 assert r['before']==expected
for _,kind,score in json.load(open('counter.json')):
 if kind=='regress_cover':assert score['passed']==29
 else:assert 'nothing named' in score['error']
for group in ('carry','reset','first'):
 for final in (False,True):
  s=[r for r in rows if r['id'].endswith(group) and (not final or r['id'][2]=='2')]
  print(group,final,len(s),sum(r['log'][-1]['outputTokens'] for r in s),sum(r['log'][-1]['totalTokens'] for r in s),round(sum(r['seconds'] for r in s),2))
print('Receipts, unique threads and library transfers verified')

