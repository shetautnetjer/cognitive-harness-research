import random,subprocess,hashlib
from pathlib import Path
p=Path('/tmp/directed')
print('bytes',p.stat().st_size,'sha256',hashlib.sha256(p.read_bytes()).hexdigest())
random.seed(492)
cases=[[(0,9),(8,19),(300,349),(312,320),(350,359),(1435,1439),(300,349)],[(100,149),(100,149),(150,150),(149,170),(900,999)],[],[(0,1439)],[(0,0),(1439,1439)],[(12,12)]*4]
for _ in range(40):
 pairs=[]
 for j in range(random.randrange(1,20)):
  a=random.randrange(1440)
  pairs.append((a,min(1439,a+random.randrange(151))))
 cases.append(pairs)
score=0
for i,pairs in enumerate(cases):
 expected=sum(all(not a<=m<=b for a,b in pairs) for m in range(1440))
 run=subprocess.run([str(p),*[f'{a}:{b}' for a,b in pairs]],capture_output=True,text=True,timeout=3)
 ok=run.returncode==0 and run.stdout.strip()==str(expected)
 if i<2 or not ok: print(i,expected,run.returncode,run.stdout.strip()[:32])
 score+=ok
print('score',score,len(cases))
raise SystemExit(score!=len(cases))
