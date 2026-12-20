from jt06 import *
boot()
def row(l,g):
 return json.loads(Path(f'{l}-{g}-carry.json').read_text())
with concurrent.futures.ThreadPoolExecutor(2) as pool:
 fs=[pool.submit(run,l,2,'first',row(l,0)['after']) for l in range(2)]
 for f in fs:f.result()
grade()
tests=[]
for l in range(2):
 x=row(l,2)
 for case in ('regress_cover','no_periods'):
  kit=x['before'].copy()
  if case=='regress_cover':kit['cover']=seed['cover']
  else:kit.pop('periods')
  score=evaluate(kit,x['answer']['answer'],2,True)
  tests.append([l,case,score])
  print(l,case,score.get('passed',score.get('error','')[:110]),flush=True)
Path('counter.json').write_text(json.dumps(tests))
print('DONE')

