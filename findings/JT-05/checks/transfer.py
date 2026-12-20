from pathlib import Path
import hashlib,random,subprocess,sys,json
mode=sys.argv[1]
M=2**64-1
cases=[[],[(0,0)],[(2,3)],[(0,M)],[(M,M)],[(0,4),(4,6)],[(1,3)]*6,[(4,9),(2,4),(5,7),(8,9)],[(1,14),(2,5),(6,9)],[(0,M-2),(M-2,M)],[(M-12,M),(M-7,M-5),(M-4,M)]]
r=random.Random(952026)
for i in range(89):
 base=r.choice([0,M-100,10**12])
 spans=[tuple(sorted([base+r.randrange(101),base+r.randrange(101)])) for _ in range(r.randrange(2,20))]
 if i%4==0: spans+=spans[:2]
 r.shuffle(spans)
 cases.append(spans)
def oracle(spans,kind):
 edges=sorted({n for pair in spans for n in pair})
 counts=[(b-a,sum(lo<=a<hi for lo,hi in spans)) for a,b in zip(edges,edges[1:])]
 return max([0]+[n for _,n in counts]) if kind=='peak' else sum(width for width,n in counts if n)
for path in ['/tmp/kit/measure','/tmp/result']:
 p=Path(path)
 if not p.exists():
  print(path,'missing')
  continue
 digest=hashlib.sha256(p.read_bytes()).hexdigest()
 kind='union' if 'kit/' in path else mode
 errors=[]
 for i,spans in enumerate(cases):
  expected=oracle(spans,kind)
  try:
   a=subprocess.run([path]+[f'{x}:{y}' for x,y in spans],timeout=1,capture_output=True)
   if a.returncode!=0 or a.stdout.strip()!=str(expected).encode():errors.append([i,expected,a.returncode,a.stdout[:30].decode(errors='replace')])
  except Exception as e: errors.append([i,str(e)])
 print(json.dumps(dict(path=path,kind=kind,sha256=digest,passed=len(cases)-len(errors),total=len(cases),first=errors[:2],failed_indices=[e[0] for e in errors])))
for p in Path('/tmp').glob('*.rt'):
 print('SOURCE',p.name,hashlib.sha256(p.read_bytes()).hexdigest())
