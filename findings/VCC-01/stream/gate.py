def gate(g,s,b,c):
    return g == 1 and s == 1 and 0 < b <= 100 and 0 < c <= b
import sys
while len(r:=sys.stdin.buffer.read(4))==4:print(int(gate(*r)))
