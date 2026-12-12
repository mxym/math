#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <numeric>
using namespace std;
using U=__uint128_t;
constexpr int N=4096, B=66;
constexpr U F=(U(1)<<B)-1;
constexpr U RING=(U(1)<<65)-1;
int pc(U a){return __builtin_popcountll(uint64_t(a))+__builtin_popcountll(uint64_t(a>>64));}
int f64[64][64],alpha,gen;
int trace(int x){int t=0;for(int j=0;j<6;j++){t^=x;x=f64[x][x];}assert(t<2);return t;}
int prod(int a,int b){int x=a>>6,y=a&63,u=b>>6,v=b&63;int p=f64[x][u];return ((p^f64[x][v]^f64[y][u])<<6)|(f64[y][v]^f64[alpha][p]);}
int norm(int a){int x=a>>6,y=a&63;return f64[y][y]^f64[x][y]^f64[alpha][f64[x][x]];}
int xn(int a){return prod(a,gen);}
inline U rot(U d){return ((d<<1)&RING)|((d>>64)&1)|(d&(U(1)<<65));}
array<int,B> core;
array<array<int,N>,65> lift;
array<vector<U>,N> tr;
array<bool,N> in;
vector<pair<U,int>> edges;
vector<int> old,picked;
array<unsigned char,N> used;
long long dfsCalls, win, fullGen;
int need;
void emit(U mask,int x){
 int i=0,j=0;U v=mask,m=mask;
 while((v=rot(v))!=mask){++i;if(v<m){m=v;j=i;}}
 edges.emplace_back(m,lift[j][x]);++fullGen;
}
void extra(U mask,U allow,int d,int x){
 if(!d){emit(mask,x);return;}
 if(pc(allow)<d)return;
 for(;allow;allow&=allow-1){
  U b=allow&-allow;
  extra(mask|b,allow^b,d-1,x);
 }
}
void generate(const vector<U>& edgesForX,int i,U mask,U allow,int d,int x){
 if(i==int(edgesForX.size())){extra(mask,allow,d,x);return;}
 U a=edgesForX[i];
 for(;a;a&=a-1){
  U b=a&-a;U later=a^b;
  generate(edgesForX,i+1,mask|b,(allow&~edgesForX[i])|later,d,x);
 }
}
bool visit(const vector<int>& cand,int at){
 ++dfsCalls;
 int todo=need-(int)picked.size();
 if(todo==0)return true;
 vector<int> d;
 for(int i=at;i+todo<=int(cand.size());i++){
  int x=cand[i];if(in[x])abort();
  d.clear();bool ok=true;
  for(int y:old){int z=x^y;if(used[z]){ok=false;break;}d.push_back(z);}
  if(ok)for(int y:picked){int z=x^y;if(used[z]){ok=false;break;}d.push_back(z);}
  if(!ok)continue;
  for(int z:d)used[z]=1;
  picked.push_back(x);
  if(visit(cand,i+1))return true;
  picked.pop_back();for(int z:d)used[z]=0;
 }
 return false;
}
extern "C" int run(int begin,int end,int target){
 for(int a=0;a<64;a++)for(int b=0;b<64;b++){int r=0,x=a;for(int y=b;y;y>>=1){if(y&1)r^=x;x<<=1;if(x&64)x^=67;}f64[a][b]=r;}
 alpha=1;while(!trace(alpha))++alpha;
 for(gen=2;gen<N;gen++)if(norm(gen)==1){int n=1,x=gen;while(x!=1&&n<=65){x=xn(x);++n;}if(n==65)break;}
 assert(gen<N);
 core[0]=1;for(int i=1;i<65;i++)core[i]=xn(core[i-1]);core[65]=0;
 assert(xn(core[64])==1);
 for(int a=0;a<N;a++){int v=a;for(int i=0;i<65;i++){lift[i][a]=v;v=xn(v);}assert(v==a);}
 for(int a:core){assert(!in[a]);in[a]=1;}
 array<int,N> one{};
 for(int i=0;i<B;i++)for(int j=0;j<i;j++)assert(one[core[i]^core[j]]++==0);
 for(int i=0;i<B;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)tr[core[i]^core[j]^core[k]].push_back((U(1)<<i)|(U(1)<<j)|(U(1)<<k));
 for(int a=0;a<N;a++)if(!in[a]){
  U b=0;for(U t:tr[a]){assert(!(b&t));b|=t;}assert(tr[a].size()>=9);
 }
 for(int d=begin;d<=end;d++){
  edges.clear();fullGen=dfsCalls=win=0;need=target-(B-d);
  int anchors=0;
  for(int x=0;x<N;x++)if(!in[x]&&int(tr[x].size())<=d){
   if(any_of(lift.begin(),lift.end(),[&](auto const&r){return r[x]<x;}))continue;
   ++anchors;
   generate(tr[x],0,0,F,d-(int)tr[x].size(),x);
  }
  printf("GENERATED d=%d anchors=%d pairs=%lld\n",d,anchors,fullGen);fflush(stdout);
  sort(edges.begin(),edges.end());edges.erase(unique(edges.begin(),edges.end()),edges.end());
  long long masks=0,eligible=0;
  map<int,long long> hist;
  for(size_t i=0,j=0;i<edges.size();i=j){
   U m=edges[i].first;
   for(j=i+1;j<edges.size()&&edges[j].first==m;j++);
   ++masks;
   int period=1;for(U b=rot(m);b!=m;b=rot(b))++period;
   vector<int> cand;
   for(size_t t=i;t<j;t++)for(int h=0;h<65;h+=period)cand.push_back(lift[h][edges[t].second]);
   sort(cand.begin(),cand.end());cand.erase(unique(cand.begin(),cand.end()),cand.end());
   ++hist[cand.size()];if((int)cand.size()<need)continue;++eligible;
   old.clear();picked.clear();used.fill(0);
   for(int n=0;n<B;n++)if(!((m>>n)&1))old.push_back(core[n]);
   for(int k=0;k<(int)old.size();k++)for(int t=0;t<k;t++)used[old[k]^old[t]]=1;
   if(visit(cand,0)){
    ++win;
    printf("WITNESS d=%d deleted=%llu:%llu old=",d,(unsigned long long)(m>>64),(unsigned long long)m);
    for(int x:old)printf("%d,",x);
    printf(" additions=");for(int x:picked)printf("%d,",x);printf("\n");fflush(stdout);
    break;
   }
  }
  printf("NORM66_GENERAL_TRADE_TERMINAL d=%d target=%d anchors=%d pairs=%lld unique=%zu masks=%lld eligible=%lld dfs=%lld positive=%lld hist",d,target,anchors,fullGen,edges.size(),masks,eligible,dfsCalls,win);
  for(auto [a,b]:hist)printf(" %d:%lld",a,b);printf("\n");fflush(stdout);
  if(win)return 0;
 }
 return 0;
}