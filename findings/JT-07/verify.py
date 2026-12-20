import json,csv,statistics,sys
from cases import cases
from pathlib import Path
def tokens(log,k):
 return next((e.get(k,0) for e in reversed(log) if isinstance(e,dict)),0)
def correct(x,y):
 return str(x).strip().lower()==str(y).lower()
seen=set();metrics=[]
data=json.loads(Path('sessions.json').read_text())
assert len(data)==48
for i,(name,q,g,ta,sa) in enumerate(cases):
 for p in ('free','always','never','router'):
  r=data[f'{i:02}-{p}']
  assert 'error' not in r and r['case']==name and r['policy']==p
  assert r['log'].count('dynamicToolCall')==1
  assert all(not isinstance(e,str) or e in ['userMessage','dynamicToolCall','reasoning','agentMessage'] for e in r['log']+r['advice_log'])
  for key in ('worker','peer'):
   if key in r:
    assert r[key] not in seen
    seen.add(r[key])
  need={1:'terra',2:'sol',5:'terra',6:'sol',8:'terra',10:'sol'}.get(i,'none')
  chosen=r['chosen']; assert (chosen!='none')==('peer' in r)
  if p=='always':assert chosen!='none'
  if p=='never':assert chosen=='none'
  if p=='free':assert chosen==r['checkpoint']['choice']
  if p=='router':assert chosen==r['route']['answers']['route']['choice']
  pre=r['checkpoint']['provisional'];final=r['result']['answer']
  was=int(correct(pre,g));now=int(correct(final,g))
  m=dict(case=name,policy=p,worker=r['model'][0],need=need,choice=chosen,adviser=int(chosen!='none'),right_route=int(chosen==need),pre=pre,final=final,gold=g,correct=now,helped=int(now>was),harmed=int(now<was),seconds=r['seconds'],advice_s=r.get('advice_s',0),route_s=r.get('route_s',0))
  for field in ['inputTokens','outputTokens','totalTokens','cachedInputTokens']:
   m[field]=sum(tokens(r[t],field) for t in ('log','advice_log'))
  m['peer_tokens']=tokens(r['advice_log'],'totalTokens')
  m['local_tokens']=sum(r.get('route',{}).get('usage',{}).get(k,0) for k in ['input_tokens','output_tokens'])
  metrics.append(m)
with open('results.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=metrics[0]);w.writeheader();w.writerows(metrics)
print('unique model sessions',len(seen))
for p in ('free','always','never','router'):
 group=[m for m in metrics if m['policy']==p]
 print(p,{k:round(sum(m[k] for m in group),3) for k in ['correct','adviser','helped','harmed','seconds','advice_s','route_s','totalTokens','peer_tokens','outputTokens','cachedInputTokens','local_tokens']},'median',statistics.median(m['seconds'] for m in group))
 print('errors',[m['case'] for m in group if not m['correct']],'off-route',[m['case'] for m in group if not m['right_route']])

