import json,re,sys,statistics,time,subprocess
from pathlib import Path
rows=json.loads(Path('cases.json').read_text())
def oracle(g,s,b,c):
 if (g,s)!=(1,1):return '0'
 if b not in range(1,101):return '0'
 return str(int(c in range(1,b+1)))
gold=''.join(oracle(*r) for r in rows)
print('oracle',gold)
results={}
for arm in ['plain','python','cpp','rattle']:
 timings=[]
 if arm=='plain':
  bits=''.join(Path('measured/plain.txt').read_text().split())
 else:
  cmd={'python':['/usr/bin/python3','-IS','/work/gate.py'],'cpp':['/work/cpp'],'rattle':['/work/rattle']}[arm]
  cmd=['bwrap','--unshare-all','--die-with-parent','--clearenv','--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib','/lib64','--ro-bind','payload','/work']+cmd
  for i in range(11):
   start=time.perf_counter_ns()
   out=subprocess.check_output(cmd,timeout=3)
   timings.append((time.perf_counter_ns()-start)/1e6)
   val=''.join(out.decode().split())
   if i: assert bits==val
   bits=val
 if not re.fullmatch('[01]{32}',bits):print('invalid',arm,repr(bits[:80]));continue
 wrong=[i+1 for i,(a,b) in enumerate(zip(bits,gold)) if a!=b]
 results[arm]=dict(correct=32-len(wrong),wrong=wrong,false_allow=sum(bits[i-1]=='1' for i in wrong),bits=bits,omp_s=int(Path('measured/'+arm+'.ns').read_text())/1e9,median_batch_ms=statistics.median(timings) if timings else None)
 print(arm,results[arm])
Path('score.json').write_text(json.dumps(results,indent=2))
