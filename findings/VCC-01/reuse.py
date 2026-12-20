import itertools,subprocess,json,statistics,time
from pathlib import Path
exec(Path('score.py').read_text().split('results={}')[0])
def run(arm,data):
 prog=['/usr/bin/python3','-IS','/work/gate.py'] if arm=='python' else ['/work/'+arm]
 cmd=['bwrap','--unshare-all','--die-with-parent','--clearenv','--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib','/lib64','--ro-bind','stream','/work']+prog
 t=time.perf_counter_ns()
 raw=subprocess.check_output(cmd,input=data,timeout=15)
 return b''.join(raw.split()).decode(),(time.perf_counter_ns()-t)/1e6
def pack(rows):return b''.join(map(bytes,rows))
cases=set(itertools.product([0,1],[0,1],range(256),range(256)))
cases.update(itertools.product(range(256),range(256),[5],[4]))
cases=sorted(cases-set(map(tuple,rows)))
target=''.join(oracle(*r) for r in cases)
data=pack(cases)
out={}
for arm in ['python','cpp','rattle']:
 bits,t=run(arm,data)
 assert len(bits)==len(target) and set(bits)<=set('01')
 wrong=[r for r,x,y in zip(cases,bits,target) if x!=y]
 times=[]
 for i in range(11):
  ans,ms=run(arm,pack(rows))
  assert ans==json.load(open('score.json'))[arm]['bits']
  times.append(ms)
 assert run(arm,bytes([1,1,5]))[0]==''
 out[arm]=dict(tested=len(cases),errors=len(wrong),false_allows=sum(oracle(*r)=='0' for r in wrong),examples=wrong[:4],median_ms_32=statistics.median(times))
 print(arm,out[arm],flush=True)
Path('reuse.json').write_text(json.dumps(out,indent=2))
