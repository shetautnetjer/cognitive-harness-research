import subprocess as sp,json,os,tempfile
def start():
 d=tempfile.mkdtemp(prefix='jt06-api-',dir='/tmp')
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
def guest(script):
 return sp.run(['cua','sb','exec','--local','-i','jt06-example','sh'],input=script,text=True,capture_output=True,timeout=60,check=True).stdout.strip()
sol=('gpt-6.2-sol','low')
terra=('gpt-6.1-terra','medium')
import random,threading,re,base64
seed={'cover':'let mut end=0u64; let mut total=0u64; for &(a,b) in spans { if b>end { total+=b-if a>end {a} else {end}; } end=b; } total','work':'let mut t=0u64; for &(a,b) in spans { t+=b-a; } t','longest':'let mut m=0u64; for &(a,b) in spans { if b-a>m {m=b-a;} } m'}
tasks=['Ocean survey: total distance sampled at least once.','Factory: number of separate nonempty uninterrupted operating periods. Touching periods form one.','Rail billing: charge 17 per distinct covered unit plus a setup fee of 113 per uninterrupted nonempty stretch. Touching stretches form one.']
public=[[],[(2,9)],[(0,4),(4,8)],[(2,5),(6,8),(2,5)],[(11,11)]]
def expect(xs,g):
 used={i for a,b in xs for i in range(a,b)}
 groups=sum(x-1 not in used for x in used)
 return [len(used),groups,17*len(used)+113*groups][g]
def held(g):
 r=random.Random(6050+g)
 cases=[[],[(0,12),(3,4),(6,8)],[(0,8),(8,9)],[(2,2),(5,5)],[(3,10),(1,2),(2,2)],[(0,0),(0,5)]]
 for _ in range(58):
  pairs=[]
  for j in range(r.randint(1,18)):
   a=r.randrange(180)
   pairs.append((a,a+r.randrange(38)))
  r.shuffle(pairs);cases.append(pairs)
 return cases
lock=threading.Lock()
def evaluate(kit,ans,g,hidden=False):
 if not isinstance(kit,dict) or len(kit)>10: return {'error':'bad library'}
 parts=[]
 for k,v in list(kit.items())+[('answer',ans)]:
  if not re.fullmatch('[a-z][a-z_0-9]{0,25}',k) or not isinstance(v,str) or len(v)>3000 or re.search(r'[^a-zA-Z0-9_\s{}();.,:<>=!&+*/%|\[\]-]|::|//|/\*|\b(unsafe|extern|std|asm|fn|loop|while|include|mod|use)\b|!\s*[(\[{]',v):return {'error':'Only pure Rattle bodies, no std, loops except for, macros or definitions'}
  parts.append('fn '+k+'(spans: &[(u64,u64)]) -> u64 { '+v+' }')
 code=Path('base.rt').read_text()+'\n'.join(parts)
 cases=held(g) if hidden else public
 data=base64.b64encode(json.dumps(dict(code=code,cases=cases)).encode()).decode()
 with lock:
  result=json.loads(guest("echo "+data+" | base64 -d | python3 /tmp/check6.py"))
 if 'error' in result:return result
 gold=[expect(x,g) for x in cases]
 errors=[i for i,(a,b) in enumerate(zip(gold,result['values'])) if a!=b]
 return dict(sha=result['sha'],passed=len(gold)-len(errors),total=len(gold),failed=errors,**({} if hidden else dict(actual=result['values'],expected=gold)))

