#include <cstdio>
#include <vector>
#include <cstdlib>
#include <cassert>
#include <cstdint>
using namespace std;using L=unsigned long long;
struct S{int M,E;};int deg[18],n;int pop(unsigned v){return __builtin_popcount(v);}
int test(int p,int q){for(int i=0;i<n;i++){int t=2*((p>>i&1)-(q>>i&1))+pop(deg[i]&q)-pop(deg[i]&p);if(t==2)return 1;}return 0;}
int main(int c,char**arg){n=atoi(arg[1]);int save=c>2;L h,m,l,tot=0,pass=0,cnt[4]={};vector<int>M[8];for(int x=0;x<1<<n;x++){int t=pop(x);if(t<=7)M[t].push_back(x);}
while(scanf("%llu%llu%llu",&h,&m,&l)==3){for(int i=0;i<n;i++)deg[i]=0;for(int j=1,k=0;j<n;j++)for(int i=0;i<j;i++,k++)if(((k>=128?h:k>=64?m:l)>>(k%64))&1)deg[i]|=1<<j,deg[j]|=1<<i;
vector<S> rr[7][22];for(int size=3;size<=4;size++)for(int s:M[size]){int e=0;for(int x=s;x;x&=x-1){int i=__builtin_ctz(x);e+=pop(deg[i]&s);}rr[size][e/2].push_back({s,e/2});}
int bad=0;for(int a=0;a<=3&&!bad;a++)for(auto Q:rr[3][a]){int x=Q.M,u=__builtin_ctz(x);x&=x-1;int v=__builtin_ctz(x),w=__builtin_ctz(x&(x-1));for(int b=6-a;b<=6&&!bad;b++)for(auto P:rr[4][b]){int z=P.M;if(z&Q.M)continue;
int cross=pop(z&deg[u])+pop(z&deg[v])+pop(z&deg[w]),D=a+b-cross;if(D>6){bad=1;break;}if(D==6&&!test(z,Q.M)){bad=2;break;}}
if(bad)break;}++tot;++cnt[bad];if(!bad){++pass;if(save)printf("%llu %llu %llu\n",h,m,l);}}
fprintf(stderr,"4v3 charts %llu -> %llu; small norm %llu, new native %llu\n",tot,pass,cnt[1],cnt[2]);}
