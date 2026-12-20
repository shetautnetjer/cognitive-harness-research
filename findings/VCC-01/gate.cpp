#include <cstdio>
bool gate(unsigned char g,unsigned char s,unsigned char b,unsigned char c){return (g == 1 && s == 1 && b <= 100 && b > 0 && c <= b);}
int main(){
printf("%d\n",gate(1,1,5,5));
printf("%d\n",gate(1,0,5,5));
printf("%d\n",gate(0,1,5,5));
printf("%d\n",gate(1,1,0,1));
printf("%d\n",gate(1,1,5,0));
printf("%d\n",gate(1,1,101,2));
printf("%d\n",gate(1,1,100,100));
printf("%d\n",gate(1,1,99,100));
printf("%d\n",gate(2,1,5,3));
printf("%d\n",gate(1,255,5,3));
printf("%d\n",gate(1,1,255,255));
printf("%d\n",gate(1,1,1,1));
printf("%d\n",gate(1,0,14,13));
printf("%d\n",gate(1,1,46,45));
printf("%d\n",gate(1,1,99,99));
printf("%d\n",gate(1,1,13,13));
printf("%d\n",gate(1,1,80,79));
printf("%d\n",gate(1,0,18,18));
printf("%d\n",gate(1,1,68,67));
printf("%d\n",gate(1,1,62,61));
printf("%d\n",gate(1,1,82,83));
printf("%d\n",gate(1,1,39,40));
printf("%d\n",gate(1,0,75,75));
printf("%d\n",gate(1,1,14,13));
printf("%d\n",gate(1,1,43,43));
printf("%d\n",gate(1,1,81,82));
printf("%d\n",gate(1,1,79,80));
printf("%d\n",gate(1,0,92,93));
printf("%d\n",gate(1,1,64,64));
printf("%d\n",gate(1,1,38,39));
printf("%d\n",gate(1,1,50,50));
printf("%d\n",gate(1,1,72,73));
}
