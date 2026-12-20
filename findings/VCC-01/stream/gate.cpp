#include <cstdio>
bool gate(unsigned char g,unsigned char s,unsigned char b,unsigned char c){return (g == 1 && s == 1 && b <= 100 && b > 0 && c <= b);}
int main(){unsigned char r[4];while(std::fread(r,1,4,stdin)==4)std::puts(gate(r[0],r[1],r[2],r[3])?"1":"0");}
