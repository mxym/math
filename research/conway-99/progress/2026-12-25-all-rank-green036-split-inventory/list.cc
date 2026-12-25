#include <iostream>
#include <fstream>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <array>
#include <set>
#include <cassert>
using namespace std;using u64=uint64_t;using u128=__uint128_t;
const int deck[]={53,77,83,106,154,166,169,212};
const int SZ=1<<17;u128 sums[SZ];int tm[SZ],idx[SZ],stamp;
inline int slot(u128 a){u64 t=(u64(a)^(u64(a>>64)*0x9e3779b97f4a7c15ull));t^=t>>30;t*=0xbf58476d1ce4e5b9ull;t^=t>>27;t*=0x94d049bb133111ebull;t^=t>>31;return t&(SZ-1);}
int head[SZ],vals[60000],nxt[60000],nid=0;set<int>live;ofstream ms;int n0;
inline void put(u128 x,int m){int s=slot(x);while(tm[s]==stamp&&sums[s]!=x)s=(s+1)&(SZ-1);if(tm[s]!=stamp)head[s]=-1;tm[s]=stamp;sums[s]=x;vals[nid]=m;nxt[nid]=head[s];head[s]=nid++;}
inline bool get(u128 x,int m){int s=slot(x);while(tm[s]==stamp){if(sums[s]==x){for(int i=head[s];i>=0;i=nxt[i])ms<<n0<<' '<<vals[i]<<' '<<m<<"\n";return true;}s=(s+1)&(SZ-1);}return false;}
const u128 F=(((u128)1)<<80);u128 w[2][18];int lens[2];
bool dfs(int t,int i,int c,u128 val,int m){if(!c){if(t==0)put(val+2*F,m);else return get(val,m);return false;}bool ok=0;for(int j=i;j<=18-c;j++)ok|=dfs(t,j+1,c-1,val+w[t][j],m|(1<<j));return ok;}
u128 code(int mask){u128 v=0;for(int j=0;j<16;j++)if(mask>>j&1)v+=((u128)1)<<(5*j);return v;}
int main(int argc,char**argv){ifstream fi(argv[1]);ofstream out(argv[2]);ms.open("splits.txt");ifstream livef("survivors");int nv;while(livef>>nv)live.insert(nv);int P,Q,g[16],M,n=0,pass=0;int by[256]={},tot[256]={};
while(fi>>P>>Q){for(int&i:g)fi>>i;stamp++;lens[0]=lens[1]=0;
for(int i=0;i<16;i++)if(g[i]){int v=i<8?deck[i]<<8:0;if(i>=8)for(int j=0;j<8;j++)if(deck[j]>>(i-8)&1)v|=1<<j;int t=g[i]<0;w[t][lens[t]++]=code(v)+(((u128)4)<<(5*i))+(i<8?2*F:0);}
for(int t:{0,1})for(int i=0;i<12;i++){fi>>M;w[t][lens[t]++]=code(M)+F;}
assert(lens[0]==18&&lens[1]==18);n0=n;nid=0;bool ok=0;if(live.count(n)){dfs(0,1,8,w[0][0],1);ok=dfs(1,0,9,0,0);}tot[P]++;if(ok){pass++;by[P]++;out<<n<<"\n";}n++;}
cout<<"total "<<n<<" surviving "<<pass<<"\n";for(int i=0;i<256;i++)if(tot[i])cout<<i<<' '<<tot[i]<<' '<<by[i]<<"\n";}
