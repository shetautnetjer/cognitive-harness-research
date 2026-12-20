import numpy as np,json,time
from sentence_transformers import SentenceTransformer
from scipy.special import softmax
from pathlib import Path
base=Path('../MEM-01-skill-discovery')
a=np.load(base/'router.npz')
spec=json.load(open('protocol.json'))
R=spec['R']; D=spec['D']
assert not set(q for _,q in R)&set(q for qs in json.load(open(base/'train.json')).values() for q in qs)
m=SentenceTransformer(a['path'].item(),device='cuda',trust_remote_code=False)
def e(q):return m.encode(q,normalize_embeddings=True,show_progress_bar=False)
index=e([D[k] for k in 'SPJO'])
out=[]
for _,q in R:
 t=time.monotonic()
 v=e(q)
 p=softmax(a['W']@v+a['b'])
 order=''.join('SPJO'[i] for i in np.argsort(-(index@v)))
 out.append(dict(label=str(a['labels'][p.argmax()]),p=float(max(p)),rank=order,ms=1000*(time.monotonic()-t)))
json.dump(out,open('local.json','w'),indent=1)
