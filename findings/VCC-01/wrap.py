from pathlib import Path as P
import json,sys
rows=json.loads(P('cases.json').read_text())
expr=sys.argv[1]
source=P('kernel').read_text().replace('EXPR',expr)
source+='\n#[unconfined]\nfn main() {\n'
for row in rows:
 source+='    if gate('+','.join(map(str,row))+') { println!("1"); } else { println!("0"); }\n'
P('src/main.rt').write_text(source+'}\n')
