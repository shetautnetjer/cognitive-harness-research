import random,subprocess,hashlib
from pathlib import Path
p=Path('/tmp/sky')
print('sha256',hashlib.sha256(p.read_bytes()).hexdigest())
N=10**12
cases=[[(0,N//2-1),(4*N//10,6*N//10-1),(N-1,N-1)],[],[(0,N-1)],[(0,0),(N-1,N-1)],[(8,8)]*4]
r=random.Random(564)
for i in range(40):
 cases.append([sorted([r.randrange(N),r.randrange(N)]) for _ in range(r.randrange(1,20))])
score=0
for i,spans in enumerate(cases):
 edges=sorted({0,N}|{x for a,b in spans for x in (a,b+1)})
 expected=sum(b-a for a,b in zip(edges,edges[1:]) if not any(lo<=a<=hi for lo,hi in spans))
 run=subprocess.run([str(p),*[f'{a}:{b}' for a,b in spans]],capture_output=True,text=True,timeout=3)
 ok=run.returncode==0 and run.stdout.strip()==str(expected)
 if not ok or i==0: print(i,expected,run.returncode,run.stdout.strip()[:32])
 score+=ok
print('score',score,len(cases))
raise SystemExit(score!=len(cases))
