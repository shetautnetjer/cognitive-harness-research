import torch as t, json
from torch import nn
import torch.nn.functional as F
t.set_num_threads(2)
# Each row is an independent correction chain. Only the terminal record has the valid class.
def batch(n,L):
 d=t.randint(0,L,(n,))
 y=t.randint(0,8,(n,))
 j=t.arange(L)[None,:]
 labels=t.randint(0,8,(n,L))
 labels[t.arange(n),d]=y
 x=t.cat([F.one_hot(labels,8).float(),(j==d[:,None]).float().unsqueeze(2)],2)
 return x,d,y
def advance(m,x,h):
 neighbor=t.cat([h[:,1:],t.zeros_like(h[:,:1])],1)
 return m(t.cat([x,neighbor],2))

import time,statistics
res=[]
with t.no_grad():
 for seed in [17,29,43]:
  t.manual_seed(seed+2000)
  m=nn.Sequential(nn.Linear(18,48),nn.ReLU(),nn.Linear(48,9))
  m.load_state_dict(t.load(f'block-{seed}.pt',weights_only=True))
  x,d,y=batch(4096,8)
  def measure(mode):
   if mode=='rule':return x[t.arange(len(d)),x[:,:,8].argmax(1),:8].argmax(1),0
   idx=t.arange(len(y));a=x;h=t.zeros_like(a);p=t.full_like(y,-1);cost=0
   for k in range(8):
    cost+=len(idx)
    z=advance(m,a,h)
    h=t.cat([z[:,:,:8].softmax(-1),z[:,:,8:].sigmoid()],2)
    if mode=='adaptive':
     done=z[:,0,8]>0
     p[idx[done]]=z[done,0,:8].argmax(1)
     idx,a,h=idx[~done],a[~done],h[~done]
     if not len(idx):break
   return (p if mode=='adaptive' else z[:,0,:8].argmax(1)),cost
  for mode in ['rule','adaptive','fixed']:
   times=[]
   for _ in range(8):
    start=time.perf_counter()
    p,c=measure(mode)
    times.append((time.perf_counter()-start)*1000)
   res.append([seed,mode,int((p==y).sum()),c/len(y),round(statistics.median(times[2:]),3)])
print(res)
open('timings.json','w').write(json.dumps(res))
