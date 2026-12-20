import json,sys,time,re,random,statistics
from pathlib import Path
import numpy as np,torch
case=json.load(open('cases.json'))
docs=[d['text'] for d in case['docs']]
queries=[q for _,q in case['tasks']]
method=sys.argv[1]
cache=Path.home()/'.cache/huggingface/hub'
def snap(root,pattern):
 return str(next(root.glob('models--'+pattern+'/snapshots/*')).resolve())
def lexical():
 from rank_bm25 import BM25Okapi
 tok=lambda s:re.findall(r'[a-z0-9]+',s.lower())
 bm=BM25Okapi(list(map(tok,docs)))
 return lambda q:bm.get_scores(tok(q))
def dense():
 from sentence_transformers import SentenceTransformer
 path={'gemma':snap(Path('hf'),'google*'),'qwen':snap(cache,'Qwen--Qwen3-Embedding-0.6B'),'bge':snap(Path('hf'),'BAAI*')}[method]
 print(path)
 m=SentenceTransformer(path,device='cuda',trust_remote_code=False)
 def emb(text,query):
  prompt=''
  if method=='gemma':prompt='task: search result | query: ' if query else 'title: none | text: '
  if method=='qwen' and query:prompt='Instruct: Given a project question, retrieve the memory that most directly answers it.\nQuery: '
  return m.encode(text,prompt=prompt,normalize_embeddings=True,show_progress_bar=False,batch_size=8)
 idx=emb(docs,False)
 print(idx.shape)
 return lambda q:idx@emb([q],True)[0]
def rerank():
 from transformers import AutoTokenizer,AutoModelForSequenceClassification
 path=snap(cache,'BAAI--bge-reranker-v2-m3')
 print(path)
 tok=AutoTokenizer.from_pretrained(path)
 m=AutoModelForSequenceClassification.from_pretrained(path).eval().cuda()
 def score(q):
  inputs=tok([q]*len(docs),docs,padding=True,return_tensors='pt').to('cuda')
  return m(**inputs).logits.flatten().float().cpu().numpy()
 return score
def decide():
 index=json.load(open('bge.json'))
 path=snap(cache,'hindsight-ai--hs-decide-1-flash')
 print(path)
 sys.path.insert(0,path+'/serving')
 from hindsight_decision import DecisionModel
 m=DecisionModel.from_pretrained(path,device='cuda',dtype='bfloat16')
 def score(q):
  order=list(map(int,np.argsort(-np.array(index[queries.index(q)]['scores']))[:5]))+[-1]
  random.Random((11 if method=='hs' else 92)+queries.index(q)).shuffle(order)
  criteria={str(i):docs[j] if j>=0 else 'None of the memories answers the question.' for i,j in enumerate(order)}
  result=m.answer(dict(state=q,questions={'match':dict(type='choice',instructions='Select the single memory that most directly answers the state question. If no record supports the answer choose None.',criteria=criteria)}))
  if 'answers' not in result:raise ValueError(list(result))
  p=result['answers']['match']['probabilities']
  return [p[str(order.index(i))] if i in order else 0 for i in list(range(len(docs)))+[-1]]
 return score
with torch.inference_mode():
 score=({'bm25':lexical,'rerank':rerank,'hs':decide,'hs2':decide}.get(method,dense))()
 score(queries[0])
 rows=[]
 for j,q in enumerate(queries):
  t=time.perf_counter()
  scores=np.asarray(score(q),dtype=float)
  elapsed=(time.perf_counter()-t)*1000
  assert np.isfinite(scores).all()
  rows.append(dict(scores=scores.tolist(),ms=elapsed))
  if j%7==0:print(j,elapsed)
 Path('short_'+method+'.json').write_text(json.dumps(rows))
 print('done',method,statistics.median(r['ms'] for r in rows))

