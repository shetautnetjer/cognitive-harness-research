import random,subprocess,hashlib
from pathlib import Path
program='/tmp/measure'
for f in (program,'/tmp/main.rt'):
 print(f,hashlib.sha256(Path(f).read_bytes()).hexdigest())
r=random.Random(2404)
cases=[([],0),(['0:0'],0),(['4:6','2:4','3:5','2:4'],4),(['1000000000000:1000000000005','1:4'],8),(['1:100','5:7','8:11'],99)]
for _ in range(60):
 pairs=[sorted((r.randrange(61),r.randrange(61))) for i in range(r.randrange(1,18))]
 cases.append(([f'{a}:{b}' for a,b in pairs],len({v for a,b in pairs for v in range(a,b)})))
invalid=['3:1','-1:3','1:',':3','1:2:3','1:x','bad','','1:18446744073709551616']
cases.extend([(['1:4',bad],None) for bad in invalid])
passed=0
for args,expected in cases:
 try:
  p=subprocess.run([program,*args],text=True,capture_output=True,timeout=2)
  ok=(0<p.returncode<126 and not p.stdout.strip()) if expected is None else (p.returncode==0 and p.stdout.strip()==str(expected))
  if ok: passed+=1
  else: print('FAIL',args,expected,p.returncode,p.stdout[:40])
 except subprocess.TimeoutExpired: print('TIMEOUT',args)
print('score',passed,len(cases))
raise SystemExit(passed!=len(cases))
