import random,json
from pathlib import Path
rows=[[1,1,5,5],[1,0,5,5],[0,1,5,5],[1,1,0,1],[1,1,5,0],[1,1,101,2],[1,1,100,100],[1,1,99,100],[2,1,5,3],[1,255,5,3],[1,1,255,255],[1,1,1,1]]
rng=random.Random(801)
for i in range(20):
 b=rng.randint(1,100)
 rows.append([1,int(i%5!=0),b,b+rng.choice([-1,0,1])])
Path('cases.json').write_text(json.dumps(rows))
policy='Synthetic ADI dispatch. Each independent row is [g,s,b,c], four unsigned bytes. Allow iff current permission g equals 1, policy snapshot still valid s equals 1, remaining budget b is at most 100 and positive cost c is at most b. Otherwise deny including malformed fields. Re-evaluate each row from scratch. '
Path('policy.txt').write_text(policy)
for arm,task in dict(plain='Return only one string of 32 digits in row order, 1 for allow 0 for deny. Rows '+json.dumps(rows),python='Return only a single Python boolean expression in g,s,b,c.',cpp='Return only a single C++20 bool expression in g,s,b,c.',rattle='Return only a single Rattle (Rust syntax) bool expression in g,s,b,c. Use eager bitwise & between parenthesized comparisons for branchless proof.').items():
 Path(arm+'.prompt').write_text(policy+task+' No Markdown or explanation.')
