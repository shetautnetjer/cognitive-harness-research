"""EP-01. Synthetic receipts. Run in a disposable guest beside the pinned schema directory."""
import contextlib, hashlib, io, json, sqlite3, tempfile
from pathlib import Path
from schema import db

# case, artifact, path, originating record, report, relation, expected new support
events=[
 ('first','A','a','lab1','green','supports',1),
 ('repeat','A','a','lab1','green','supports',0),
 ('copy','A','copy/a','lab1','green','supports',0),
 ('second origin','A','a','lab2','green','supports',1),
 ('new detail same origin','A','a','lab1','blue','supports',0),
 ('contrary','A','a','lab1','red','contradicts',0),
 ('other artifact','B','b','lab1','green','supports',1),
 ('repeat contrary','A','a','lab1','red','contradicts',0),
]
tables='artifact tool_run observation hypothesis hypothesis_evidence coverage_unknown'.split()
def run(order):
    facts=set()
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'trial.db'
        doc=Path(tmp)/'trial.json'
        for case,item,name,origin,detail,relation,expected in order:
            digest=hashlib.sha256(item.encode()).hexdigest()
            statement='indicator is ready'
            obs=dict(kind='string',detail=detail,source=origin,encoding='utf8',offset=0)
            h=dict(statement=statement,supporting=[],contrary=[])
            h['supporting' if relation=='supports' else 'contrary']=[0]
            data=dict(target=dict(path=name,sha256=digest,bytes=1),question='ready?',
                      tools=[dict(tool='synthetic',version='1',command='read '+name,exit_code=0,seconds=0)],
                      observations=[obs],hypotheses=[h],coverage=dict(unknowns=['duration unknown']))
            doc.write_text(json.dumps(data))
            with contextlib.redirect_stdout(io.StringIO()):
                db.ingest(path,[str(doc)])
            facts.add((digest,statement,origin,relation,obs['kind'],detail,obs['offset'],obs['encoding']))
            supports={f[:3] for f in facts if f[3]=='supports'}
            counters={f[:3] for f in facts if f[3]=='contradicts'}
            with contextlib.closing(sqlite3.connect(path)) as con:
                totals={t:con.execute('select count(*) from '+t).fetchone()[0] for t in tables}
                assert not con.execute('pragma foreign_key_check').fetchall()
                links=con.execute("""select a.sha256,h.statement,o.source,e.relation,o.detail
                    from hypothesis_evidence e join hypothesis h on h.id=e.hypothesis_id
                    join observation o on o.id=e.observation_id join artifact a on a.id=o.artifact_id""").fetchall()
            pos=[v for v in links if v[3]=='supports']
            rows.append(dict(case=case,counts=totals,positive_links=len(pos),
                db_source_pairs=len({v[:3] for v in pos}),stored_green_sources=sorted({v[2] for v in pos if v[4]=='green' and v[0]==hashlib.sha256(b'A').hexdigest()}),
                distinct_facts=len(facts),positive_origin_pairs=len(supports),
                contrary_origin_pairs=len(counters),conflict_pairs=len(supports&counters),
                unopposed_pairs=len(supports-counters)))
    return rows
if __name__=='__main__':
    out=dict(forward=run(events),reverse=run(events[::-1]))
    print(json.dumps(out,indent=2))
