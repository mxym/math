
#include <bits/stdc++.h>
using namespace std;using L=uint64_t;
int p(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}int main(){L star[9]{},cut[512]{},g;for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(i!=j)star[i]|=1ull<<p(i,j);for(int j=1;j<512;j++)cut[j]=cut[j&(j-1)]^star[__builtin_ctz(j)];
 int d[4]={};FILE*f=fopen("n13bases.bin","rb");while(fread(&g,8,1,f)){d[0]++;bool yes=true;for(L x:star)if(__builtin_parityll(x&g))yes=false;if(!yes)continue;d[1]++;
 int m=__builtin_popcountll(g);for(int s=0;s<512;s++){int h=9-2*__builtin_popcount(s);if(h<0)continue;int k=63+4*h*h-7*m+14*__builtin_popcountll(g&cut[s]);if(k%2||((k/2-11*h)%2)||k<22*h||(h==1&&k<42)){yes=false;break;}}if(!yes)continue;
 d[2]++;int eight=36-m;bool some=false;for(int t8=0;t8<=9;t8++)for(int t6=0;t6<=20;t6++){int z=7*eight-63-24*t8-12*t6; if(z<0||z%4)continue;int t4=z/4,t2=99-2*t4-3*t6-4*t8;if(t2<0)continue;
 bool ok=true;for(int i=0;i<9;i++){int b=8-__builtin_popcountll(g&star[i]),U=7*b-14;if(U<0||U%2||U/2>t4+2*t6+3*t8)ok=false;}if(ok)some=true;}if(some){d[3]++;printf("%llu\n",(unsigned long long)g);}
 }fprintf(stderr,"%d %d %d %d\n",d[0],d[1],d[2],d[3]);}

