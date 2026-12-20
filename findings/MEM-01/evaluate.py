import json, numpy as np, pathlib
read=lambda name:json.load(open(name+'.json'))
tasks=read('cases')['tasks']
gold=np.array([x[0] for x in tasks])
ok=gold>=0
rankings={}
summary={}
def report(m,s,t):
 order=np.argsort(-s[:,:32],axis=1,kind='stable')
 rankings[m]=order
 ranks=np.argmax(order[ok]==gold[ok,None],axis=1)+1
 abstain=s.argmax(axis=1)==32
 summary[m]=dict(top1=int(sum(ranks==1)),top3=int(sum(ranks<=3)),mrr=round(float((1/ranks).mean()),3),cog=int(sum((ranks==1)&(gold[ok]>=30))),wrong=np.where(ok & (order[:,0]!=gold))[0].tolist(),ms=round(float(np.median(t)),2),p95=round(float(np.percentile(t,95)),2))
 if s.shape[1]>32:summary[m].update(none_correct=int(sum(abstain&~ok)),false_abstain=int(sum(abstain&ok)),including_abstain=int(sum((s.argmax(axis=1)==gold)&ok)))
 print(m,summary[m])
for m in ['bm25','gemma','bge','qwen','rerank','hs','hs2']:
 if pathlib.Path(m+'.json').exists():
  rows=read(m)
  report(m,np.array([r['scores'] for r in rows]),[r['ms'] for r in rows])
if 'hs2' in rankings:print('HS order agreement',int(sum(rankings['hs'][:,0]==rankings['hs2'][:,0])))
if 'rerank' in rankings:
 for name in ['bm25','gemma','bge','qwen']:
  if name not in rankings:continue
  top=rankings[name][:,:5]
  rr=rankings['rerank'].argsort(axis=1)
  pos=np.take_along_axis(rr,top,axis=1).argmin(axis=1)
  pred=top[np.arange(len(gold)),pos]
  print(name,'top5 then BGE rerank',sum(pred==gold))
json.dump(summary,open('summary.json','w'),indent=2)

for m in ['short_hs','short_hs2']:
 if pathlib.Path(m+'.json').exists():
  rows=read(m)
  report(m,np.array([r['scores'] for r in rows]),[r['ms'] for r in rows])
for m in summary:
 rows=read(m)
 s=np.asarray([r['scores'] for r in rows])
 choices=s.argmax(1)
 print('diagnostic',m,[(i,int(choices[i])) for i,y in enumerate(gold) if y>=0 and choices[i]!=y],choices[-4:].tolist())
 a=s[:,:32].max(1) if s.shape[1]==32 else 1-s[:,32]
 summary[m]['answerability_auc']=round(float(np.mean((a[ok,None]>a[~ok])+0.5*(a[ok,None]==a[~ok]))),3)
 if m.startswith('short'):summary[m]['median_plus_bge']=round(summary[m]['ms']+summary['bge']['ms'],2)
 print(m,'AUC',summary[m]['answerability_auc'])
json.dump(summary,open('summary.json','w'),indent=2)
