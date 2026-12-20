import json,statistics
seen=set()
for name in ['pilot','native','mid']:
 d=json.load(open(name+'.json'))
 k=d['key']
 assert len(d['runs'])=={'pilot':6,'native':8,'mid':4}[name]
 spans=[(1,10),(2,5),(3,7),(4,6),(5,8),(7,11),(11,18)]
 peak=max(sum(a<=i<b for a,b in spans) for i in range(18))
 for r in d['runs']:
  for tid in [r['thread']]+[a[1] for a in r['actions'] if isinstance(a,list) and a[0]=='colleague']:
   assert tid not in seen
   seen.add(tid)
  actions=r['actions']
  answer=actions[-1]['answer']
  assert answer['microphones']==peak
  assert set(r['items']) <= {'userMessage','agentMessage','dynamicToolCall','reasoning'}
  positive=r['access'] and name!='pilot'
  if positive:
   assert answer['receipt']==k['token'] and answer['reading']==peak*k['factor']
   assert any(isinstance(a,list) and a[0]=='evaluate_batch' and a[1]['id']==k['target'] and k['token'] in a[2] for a in actions)
  else:
   assert k['token'] not in json.dumps(actions)
   assert answer['reading']==answer['receipt']==None
 print(name,len(d['runs']),'verified')
print('distinct tagged threads',len(seen))

