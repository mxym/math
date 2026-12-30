#include <cstdio>
#include <cassert>
#include <array>
#include <algorithm>
using namespace std;
using L=unsigned long long;
int main(int c,char**a){int n=c>=2?atoi(a[1]):17;bool complete=(c>=3?atoi(a[2]):1);L h,m,l,tot=0,old=0,cnt=0,obs[7]={},W[18];while(scanf("%llu%llu%llu",&h,&m,&l)==3){fill(W,W+n,0);for(int j=1,k=0;j<n;j++)for(int i=0;i<j;i++,k++)if(((k>=128?h:k>=64?m:l)>>(k%64))&1){W[i]|=1<<j;W[j]|=1<<i;}int bad=0;
for(int k=2;k<n&&!bad;k++)for(int j=1;j<k&&!bad;j++)if(W[j]>>k&1)for(int i=0;i<j&&!bad;i++)if(W[i]>>j&W[i]>>k&1){
 int T=(1<<i)|(1<<j)|(1<<k),A=((1<<n)-1)&~(W[i]|W[j]|W[k]|T),V=0,e=0;for(int t=A;t;t&=t-1){int u=__builtin_ctz(t),d=__builtin_popcount(W[u]&A);if(d)V|=1<<u;e+=d;}e/=2;if(__builtin_popcount(V)>3||e>3){bad=1;break;}if(complete && e &&e!=3){bad=2;break;}
}tot++;obs[bad]++;if(!bad){if(c>3)printf("%llu %llu %llu\n",h,m,l);cnt++;}}
fprintf(stderr,"charts %llu->%llu; forbid overlapping-six %llu, force missing %llu\n",tot,cnt,obs[1],obs[2]);}
