"""Run in a disposable copy with the three streaming programs installed."""
from pathlib import Path
import gzip
exec(Path('reuse.py').read_text().split('out={}')[0])
with gzip.GzipFile('replay/rows.csv.gz','wb',mtime=0) as f:
    outputs=[run(a,data)[0] for a in ('python','cpp','rattle')]
    assert all(len(x)==len(cases) for x in outputs)
    f.write(b'g,s,b,c,oracle,python,cpp,rattle\n')
    for row,y,p,d,r in zip(cases,target,*outputs):
        f.write(('%d,%d,%d,%d,%s,%s,%s,%s\n'%(*row,y,p,d,r)).encode())
