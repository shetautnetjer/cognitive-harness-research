import core as c
from core import *
c.tools=[tool("consult_sol","Optional independent Sol Low opinion. Pass your question.","question"),tool("consult_terra","Optional independent Terra Medium opinion. Pass your question.","question"),tool("trial","Compile a candidate on five examples. Argument is a JSON string of the same form as your final submission.","submission")]
def tag(t):return hashlib.sha256(t.encode()).hexdigest()[:14]
def apply(kit,x):
 out={k:v for k,v in kit.items() if k not in (x.get('drop') or [])}
 out.update(x.get('edits') or {})
 return out
def run(l,g,arm,kit):
 model=[sol,terra][l]
 id=f'{l}-{g}-{arm}'
 started=time.monotonic()
 row=dict(id=id,before=kit,model=model,events=[],log=[])
 path=Path(id+'.json')
 q="""Deliver a reusable Rattle solution for this job: """+tasks[g]+"""
Each valid input is zero to 20 unordered half-open intervals [a,b) of unsigned units 0<=a<=b<=1000. A driver sorts by start. The optional Rattle library below carries across jobs according to your submission. Choose what to keep, remove, change or add. Only source bodies carry forward. Your answer does not carry forward. You have at most two optional trial calls and one optional consultation with either model. Your final submission must be JSON:
{"answer":"Rattle body computing job result","edits":{"name":"new or replacement Rattle body"},"drop":["name"],"note":"brief basis for choices"}
Omitted edits and drop default to empty. All unmentioned entries remain as is. Each body is inserted inside fn name(spans: &[(u64,u64)]) -> u64 { BODY }. Use plain bounded integer Rattle with let, if, for &(a,b) in spans { ... }, unsigned e.g. 0u64, final expression. Calls to library functions take spans. No macros, imports, unsafe, std, recursion, comments, while or loop. Use lowercase function names. Any number of optional functions up to ten. No markdown.
Current library: """+json.dumps(kit)
 calls=[0,0]
 def h(n,args):
  if n=='trial' and calls[0]<2:
   calls[0]+=1
   try:
    x=json.loads(args['submission'])
    res=evaluate(apply(kit,x),x['answer'],g)
   except Exception as e:res={'error':type(e).__name__}
  elif n in ('consult_sol','consult_terra') and calls[1]<1:
   calls[1]+=1
   peer=sol if n=='consult_sol' else terra
   ps=session(peer[0],bare=True)
   try:
    rr=[]
    res=ask(ps,peer[1],'Independent adviser. Respond with {"advice":"concise recommendation"}. Context: '+q+'\nQuestion: '+args['question'][:1600],rr)
    row['peer']=[tag(ps[3]),peer,rr]
   except Exception as e:res={'error':type(e).__name__}
   finally:close(ps)
  else:res={'error':'budget exhausted'}
  row['events'].append([n,args,res])
  return json.dumps(res)
 s=None
 try:
  s=session(model[0])
  row['thread']=tag(s[3])
  x=ask(s,model[1],q,row['log'],h)
  row.update(answer=x,after=apply(kit,x))
 except Exception as e:row.update(error=str(e)[:100],after=kit)
 finally:
  if s:close(s)
 row['seconds']=round(time.monotonic()-started,2)
 path.write_text(json.dumps(row))
 print(id,row.get('error','ok'),calls,row['seconds'],list(row['after']),flush=True)
 return row
def experiment():
 boot()
 rng=random.Random(400617)
 pool=concurrent.futures.ThreadPoolExecutor(4)
 bank=[seed,seed]
 for g in range(3):
  jobs=[(l,g,arm,bank[l] if arm=='carry' else seed) for l in (0,1) for arm in ('reset','carry')]
  rng.shuffle(jobs)
  results=[pool.submit(run,*job) for job in jobs]
  for job,f in zip(jobs,results):
   row=f.result()
   if job[2]=='carry':bank[job[0]]=row['after']
 print('TASKS_DONE',flush=True)
def grade():
 for p in sorted(Path('.').glob('?-?-*.json')):
  row=json.loads(p.read_text())
  if 'score' in row:continue
  try:row['score']=evaluate(row['after'],row['answer']['answer'],int(row['id'][2]),True)
  except Exception as e:row['score']={'error':type(e).__name__}
  print(row['id'],row['score'].get('passed',row['score'].get('error','')[:160]),flush=True)
  p.write_text(json.dumps(row))
if __name__=='__main__':experiment();grade();print('DONE')

