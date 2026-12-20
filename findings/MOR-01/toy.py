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
res=[]
for seed in [17,29,43]:
 t.manual_seed(seed)
 block=nn.Sequential(nn.Linear(18,48),nn.ReLU(),nn.Linear(48,9))
 opt=t.optim.AdamW(block.parameters(),lr=.009)
 for step in range(350):
  x,d,y=batch(96,4)
  h=t.zeros_like(x)
  loss=0
  for k in range(4):
   z=advance(block,x,h)
   reach=d[:,None]-t.arange(4)[None,:]
   valid=(reach>=0)&(reach<=k)
   loss=loss+F.cross_entropy(z[:,:,:8][valid],y[:,None].expand(-1,4)[valid])+F.binary_cross_entropy_with_logits(z[:,:,8],valid.float())
   h=t.cat([z[:,:,:8].softmax(-1),z[:,:,8:].sigmoid()],2)
  opt.zero_grad();loss.backward();opt.step()
 with t.no_grad():
  for L in [4,8]:
   x,d,y=batch(4096,L)
   h=t.zeros_like(x)
   pred=t.full_like(d,-1)
   cost=t.zeros_like(d)
   for k in range(L):
    z=advance(block,x,h)
    h=t.cat([z[:,:,:8].softmax(-1),z[:,:,8:].sigmoid()],2)
    p=z[:,0,:8].argmax(-1)
    if k==0:first=(p==y).sum().item()
    cost+=pred<0
    stop=(pred<0)&(h[:,0,8]>.5)
    pred[stop]=p[stop]
   res.append(dict(seed=seed,cap=L,n=len(d),first=first,fixed=int((p==y).sum()),adaptive=int((pred==y).sum()),abstain=int((pred<0).sum()),mean_decision_depth=cost.float().mean().item(),valid_depth=int((cost==d+1).sum()),rule=int((x[t.arange(len(d)),x[:,:,8].argmax(1),:8].argmax(1)==y).sum())))
 t.save(block.state_dict(),f'block-{seed}.pt')
print(json.dumps(res))
open('results.json','w').write(json.dumps(res,indent=2))

