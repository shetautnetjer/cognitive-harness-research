import json,time,sys
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score
def encoder(path):
 return SentenceTransformer(str(path),device="cuda",trust_remote_code=False)
def route(z):
 a=np.load('router.npz')
 return a['labels'][(z@a['W'].T+a['b']).argmax(axis=-1)]
if __name__=='__main__':
 if len(sys.argv)>1:
  m=encoder(Path(np.load('router.npz')['path'].item()))
  print(route(m.encode(sys.argv[1:],normalize_embeddings=True)))
  sys.exit()
 t=json.load(open("train.json"))
 X,y=zip(*[(q,k) for k,v in t.items() for q in v])
 assert len(set(X))==48
 path=next(Path('../hf/models--BAAI--bge-m3/snapshots').glob('5617a9f61b028005a4858fdac845db406aefb181')).resolve()
 m=encoder(path)
 def enc(q):return m.encode(list(q),normalize_embeddings=True,show_progress_bar=False,batch_size=8)
 z=enc(X)
 model=LogisticRegression(C=10,random_state=17,max_iter=1500).fit(z,y)
 np.savez('router.npz',W=model.coef_,b=model.intercept_,labels=model.classes_,path=str(path))
 lexical=make_pipeline(TfidfVectorizer(),LogisticRegression(C=10,random_state=17)).fit(X,y)
 spec=json.load(open('protocol.json'))
 Q=[q for k,q in spec['test']]
 assert not set(Q)&set(X) and len(set(Q))==24
 assert all(k.replace('-',' ') not in q.lower() for q in Q for k in ['situational-learning','project-foundation'])
 times=[];pred=[]
 enc(['warmup'])
 for q in Q:
  start=time.perf_counter()
  v=enc([q])
  middle=time.perf_counter()
  p=model.predict(v)[0]
  end=time.perf_counter()
  assert route(v)[0]==p
  pred.append(p);times.append([(end-start)*1000,(end-middle)*1000])
 out=dict(path=str(path),parameters=model.coef_.size+3,fit=model.score(z,y),router=pred,lexical=lexical.predict(Q).tolist(),ms=times,median_ms=np.median(times,axis=0).tolist())
 json.dump(out,open('predictions.json','w'),indent=2)
 print(out['parameters'],out['median_ms'])
