from pathlib import Path
import json,csv
def read(s):return json.loads(Path(s).read_text())
with open('metrics.csv','w') as f:
 w=csv.writer(f)
 w.writerow('trial subject count baseline post lost restored75 correct75 broken75 new100 new75'.split())
 for name in ['s17','s29','s43','r71','r89','r113','oft71','pairedoft181','pairedreplicate181','pairedoft197','pairedreplicate197','gs17','gr29','gr43']:
  d=read(name+('/sweep.json' if 's' in name else '/rep.json'))
  for task in ['old','chem']:
   if task not in d['1']:continue
   b,p,r=[set(d[k][task]) for k in ['0','1','0.75']]
   if 's' in name:
    z=read(('g17b' if name=='gs17' else 'q'+name[1:])+'/results.json')
    assert b==set(z['base']) and p==set(z['post'])
   row=[name,task,100 if task=='old' else 40,len(b),len(p),len(b-p),len((b-p)&r),len(r),len(p-r),len(d['1']['new']),len(d['0.75']['new'])]
   w.writerow(row)
   print(*row)

