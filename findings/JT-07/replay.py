from run import *
import run
def swap(s):
 return s.replace('terra','TEMP1').replace('sol','terra').replace('TEMP1','sol').replace('Terra Medium','TEMP2').replace('Sol Low','Terra Medium').replace('TEMP2','Sol Low')
# Swap model role labels, keeping the same options in the same display order.
run.directory=swap(directory)
import inspect
src=inspect.getsource(route)
src=src.replace('terra\':\'Need a missing detail from the methods or policy archive held by Terra.','terra\':\'Need a missing result from the execution or telemetry archive held by Terra.').replace('sol\':\'Need a missing result from the execution or telemetry archive held by Sol.','sol\':\'Need a missing detail from the methods or policy archive held by Sol.')
assert 'policy archive held by Sol' in src
exec(src,vars(run))
results=[]
for i,(name,task,*_) in enumerate(cases):
 r=json.load(open(f'{i:02}-router.json'))
 a=run.route(task+' Provisional answer: '+str(r['checkpoint']['provisional'])[:50])
 results.append([name,r['chosen'],a['answers']['route']['choice'],a['usage']])
print(json.dumps(results))
