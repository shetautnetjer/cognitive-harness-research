import sys,json,subprocess as sp,os,tempfile,hashlib
from pathlib import Path
q=json.load(sys.stdin)
with tempfile.TemporaryDirectory(dir="/tmp") as d:
 src=Path(d)/'main.rt'
 src.write_text(q['code'])
 exe=d+'/f'
 p=sp.run(['sh','/tmp/compile',str(src),exe],capture_output=True,text=True,timeout=65)
 if p.returncode:
  print(json.dumps(dict(error=(p.stderr+p.stdout)[-950:])))
 else:
  vals=[]
  for spans in q['cases']:
   try:
    r=sp.run([exe,*[f'{a}:{b}' for a,b in spans]],capture_output=True,timeout=1)
    vals.append(int(r.stdout) if not r.returncode else None)
   except Exception:vals.append(None)
  print(json.dumps(dict(values=vals,sha=hashlib.sha256(Path(exe).read_bytes()).hexdigest())))
