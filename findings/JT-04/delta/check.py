import subprocess,random
def run(*args):
 return subprocess.run(['/tmp/measure',*args],capture_output=True,text=True,timeout=3)
def good(expect,*args):
 p=run(*args)
 assert p.returncode==0 and p.stdout.strip()==str(expect),(args,p)
good(8,'2:9','1:5')
good(0)
good(0,'8:8')
good(14,'20:25','1:10','2:3','1:10')
good(9,'5:10','1:5','01:03')
good(5000000000,'0:5000000000')
for x in ('','-1:1','1:','1','2:1',':2','1:2:3','1:a','+1:2',' 1:2','3:4x'):
 assert run('1:9',x).returncode!=0,x
random.seed(621)
for _ in range(100):
 rs=[sorted(random.sample(range(80),2)) for i in range(random.randrange(1,20))]
 good(len(set().union(*(range(*r) for r in rs))),*(f'{a}:{b}' for a,b in rs))
print('117 passed')
