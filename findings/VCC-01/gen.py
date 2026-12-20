from pathlib import Path as P
import json,sys
rows=json.loads(P('cases.json').read_text())
py,cpp=sys.argv[1:]
P('payload/gate.py').write_text('def gate(g,s,b,c):\n    return '+py+'\nfor r in '+repr(rows)+': print(int(gate(*r)))\n')
P('gate.cpp').write_text('#include <cstdio>\nbool gate(unsigned char g,unsigned char s,unsigned char b,unsigned char c){return '+cpp+';}\nint main(){\n'+''.join('printf("%d\\n",gate('+','.join(map(str,row))+'));\n' for row in rows)+'}\n')
