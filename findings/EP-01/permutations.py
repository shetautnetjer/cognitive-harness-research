"""Exhaust the orderings of four selected synthetic records."""
from experiment import events, run
from itertools import permutations
import json
rows=[]
for order in permutations([events[i] for i in (0,2,3,4)]):
    snapshots=run(order)
    last=snapshots[-1]
    rows.append(dict(order=[e[0] for e in order],green=last['stored_green_sources'],
                     db_pairs=last['db_source_pairs'],links=last['positive_links'],
                     origins=last['positive_origin_pairs'],facts=last['distinct_facts'],
                     observations=last['counts']['observation']))
print(json.dumps(rows,indent=2))
