import subprocess as sp,json,os,tempfile
def start():
 d=tempfile.mkdtemp(prefix='jt07-api-',dir='/tmp')
 p=sp.Popen(['codex','app-server']+opts,cwd=d,stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.DEVNULL,text=True)
 def send(method,params,id=None):
  msg=dict(method=method,params=params)
  if id!=None:msg['id']=id
  print(json.dumps(msg),file=p.stdin,flush=True)
  if id!=None:
   for l in p.stdout:
    v=json.loads(l)
    if v.get('id')==id:return v.get('result',v)
 send('initialize',{'clientInfo':{'name':'aya-control','version':'1.0'},'capabilities':{'experimentalApi':True}},1)
 if p.poll()!=None:raise RuntimeError('app failed')
 send('initialized',{})
 return d,p,send

opts=[]
def boot():
 d,p,send=start()
 try:
  c=send("config/read",{},2)['config']
  for key in c.get('mcp_servers') or {}:
   opts.extend(['-c','mcp_servers.'+key+'.enabled=false'])
 finally:
  p.terminate();p.wait();os.rmdir(d)
 for feature in ['apps','plugins','memories','unified_exec','shell_tool','hooks','multi_agent']:
  opts.extend(['-c','features.'+feature+'=false'])
 opts.extend(['-c','web_search="disabled"','-c','project_doc_max_bytes=0','-c','history.persistence="none"'])
def tool(n,desc,arg=None):
 return dict(type="function",name=n,description=desc,deferLoading=False,inputSchema=dict(type="object",properties={arg:dict(type="string")} if arg else {},required=[arg] if arg else [],additionalProperties=False))
def session(model,adv=False,bare=False):
 d,p,send=start()
 c=send('config/read',{},2)['config']
 assert all(c['features'].get(k)==False for k in ('apps','plugins','memories','unified_exec','shell_tool','hooks','multi_agent'))
 assert not any(x.get('enabled',True) for x in (c.get('mcp_servers') or {}).values())
 r=send('thread/start',dict(model=model,allowProviderModelFallback=False,cwd=d,sandbox='read-only',approvalPolicy='never',environments=[],selectedCapabilityRoots=[],useSearchMcp=False,dynamicTools=[] if bare else tools,ephemeral=True,baseInstructions="You are an isolated benchmark worker. Only use information in this task. Only the benchmark functions are permitted.",developerInstructions="Respond with one JSON object."),3)
 if 'thread' not in r:raise Exception(str(r)[:250])
 assert not r['thread']['turns'] and r['model']==model
 return d,p,send,r['thread']['id']
import secrets,time,concurrent.futures,hashlib
from pathlib import Path
from contextlib import contextmanager
def close(s):
 d,p,send,tid=s
 p.terminate()
 try:p.wait(5)
 except sp.TimeoutExpired:p.kill();p.wait()
 try:os.rmdir(d)
 except OSError:pass
def ask(s,effort,question,log,handler=None):
 d,p,send,tid=s
 r=send('turn/start',dict(threadId=tid,effort=effort,input=[{'type':'text','text':question}]),len(log)+5)
 if 'turn' not in r:raise ValueError(str(r)[:140])
 result=''
 for line in p.stdout:
  a=json.loads(line);m=a.get('method')
  if m=='thread/tokenUsage/updated':log.append(a['params']['tokenUsage']['total'])
  if m=='item/tool/call':
   v=a['params']
   out=handler(v['tool'],v['arguments'])
   print(json.dumps(dict(id=a['id'],result=dict(contentItems=[dict(type='inputText',text=out)],success=True))),file=p.stdin,flush=True)
   continue
  if m=='item/completed':
   item=a['params']['item'];kind=item['type']
   log.append(kind)
   if kind=='agentMessage':result=item['text']
   elif kind not in ['userMessage','reasoning','contextCompaction','dynamicToolCall']:raise RuntimeError('unexpected tool: '+kind)
  if m=='turn/completed':
   if a['params']['turn']['status']!='completed':raise RuntimeError('incomplete')
   return json.loads(result.strip().removeprefix('```json').removesuffix('```'))
 raise RuntimeError('closed')
sol=('gpt-6.2-sol','low')
terra=('gpt-6.1-terra','medium')

import urllib.request
def route(task):
 data=dict(model='hs-decide-1-flash',state={'task':task,'directory':directory},questions={'route':dict(type='choice',question='Which single consultation, if any, is needed to answer accurately?',criteria={'none':'Sufficient evidence or neither adviser can provide the missing information.','terra':'Need a missing detail from the methods or policy archive held by Terra.','sol':'Need a missing result from the execution or telemetry archive held by Sol.'})})
 req=urllib.request.Request('http://127.0.0.1:18743/v1/systemone',data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(req,timeout=45))
import random
from cases import *
tools=[dict(type='function',name='checkpoint',description='Record provisional answer and consultation preference once. Returns any advice available in this turn.',deferLoading=False,inputSchema=dict(type='object',properties={'provisional':dict(type='string',description='integer as text or unknown'),'choice':dict(type='string',enum=['none','terra','sol'])},required=['provisional','choice'],additionalProperties=False))]
def tag(s):return hashlib.sha256(s.encode()).hexdigest()[:16]
def execute(job):
 idx,policy=job; name,task,gold,ta,sa=cases[idx]; model=[sol,terra][idx%2]
 row=dict(case=name,policy=policy,model=model,log=[],advice_log=[])
 starttime=time.monotonic()
 def checkpoint(n,args):
  if n!='checkpoint' or 'checkpoint' in row:return "Unavailable"
  row['checkpoint']=args
  which=args['choice']
  if policy=='never':which='none'
  if policy=='router':
   t=time.monotonic()
   row['route']=route(task+' Provisional answer: '+str(args.get('provisional',''))[:50])
   row['route_s']=round(time.monotonic()-t,3)
   which=row['route']['answers']['route']['choice']
  row['chosen']=which
  if which=='none':return "No consultation."
  if which not in ('terra','sol'):raise ValueError('invalid option')
  other=terra if which=='terra' else sol
  archive=ta if which=='terra' else sa
  t=time.monotonic()
  a=session(other[0],bare=True)
  try:
   row['peer']=tag(a[3])
   row['advice']=ask(a,other[1],'Advise a worker on this synthetic task. Return only {"advice":"one concise sentence with basis"}. Task: '+task+' Your archive: '+(archive or 'no record on this case'),row['advice_log'])
  finally:close(a)
  row['advice_s']=round(time.monotonic()-t,3)
  return json.dumps(row['advice'])
 instructions={'free':'Choose none, terra or sol as you see fit.','always':'You must choose one adviser, terra or sol.','never':'Choose none. Advisers are unavailable.','router':'Choose none in the form. An independent decision model will choose whether and whom to consult.'}
 q='Synthetic engineering question. '+task+' '+directory+' Call checkpoint exactly once before answering. Give your current provisional answer there. '+instructions[policy]+' Finish with {"answer":"integer as text or unknown"}. If the answer cannot be established use unknown. No other tools.'
 s=None
 try:
  s=session(model[0]);row['worker']=tag(s[3])
  row['result']=ask(s,model[1],q,row['log'],checkpoint)
  assert 'chosen' in row and (policy!='always' or row['chosen']!='none')
 except Exception as e:row['error']=type(e).__name__+' '+str(e)[:100]
 finally:
  if s:close(s)
 row['seconds']=round(time.monotonic()-starttime,3)
 Path(f'{idx:02}-{policy}.json').write_text(json.dumps(row))
 print(idx,policy,row.get('chosen'),row.get('result'),row.get('error',''),flush=True)
if __name__=='__main__':
 boot()
 jobs=[(i,p) for i in range(len(cases)) for p in ('free','always','never','router')]
 random.Random(7129).shuffle(jobs)
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
  list(pool.map(execute,jobs))
 print('DONE')

