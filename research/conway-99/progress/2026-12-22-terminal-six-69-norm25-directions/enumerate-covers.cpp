#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using B = array<uint64_t,3>;
using V = array<int,4>;
static int mod7(int x){x%=7;return x<0?x+7:x;}
static int dot(V x,V y){return mod7(x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+3*x[3]*y[3]);}
static void put(B &a,int i){a[i/64]|=1ull<<(i%64);}
static void del(B &a,int i){a[i/64]&=~(1ull<<(i%64));}
static B cross(B a,B b){return {a[0]&b[0],a[1]&b[1],a[2]&b[2]};}
static int num(B a){return popcount(a[0])+popcount(a[1])+popcount(a[2]);}
static vector<int> members(B a){vector<int> r;for(int k=0;k<3;++k)while(a[k]){int b=countr_zero(a[k]);a[k]&=a[k]-1;r.push_back(64*k+b);}return r;}
vector<uint64_t> mask;
vector<B> hitters;
set<B> tangent;
uint64_t nodes=0, an=0, with7=0;
bool has_tangent(B a){for(auto b:tangent)if(cross(a,b)==b)return true;return false;}
void dfs(uint64_t u,B options,int residual,B chosen){
 ++nodes;
 if(!u){
  if(residual)return;
  ++an;
  if(has_tangent(chosen)){++with7;return;}
  auto v=members(chosen);
  for(int i:v)cout<<i<<' ';cout<<'\n';
  return;
 }
 const int q=popcount(u);if(residual*8<q)return;
 const int minc=max(1,q-8*(residual-1));
 B can{};array<int,9> count{};
 for(int j:members(options)){int k=popcount(mask[j]&u);if(k>=minc){put(can,j);++count[k];}}
 int sum=0,left=residual;
 for(int j=8;j>0;--j){int how=min(left,count[j]);sum+=j*how;left-=how;}
 if(sum<q)return;
 int nmin=200;B best{};
 for(uint64_t t=u;t;t&=t-1){
  B b=cross(can,hitters[countr_zero(t)]);int k=num(b);
  if(!k)return;
  if(k<nmin){best=b;nmin=k;if(k==1)break;}
 }
 auto seq=members(best);
 stable_sort(seq.begin(),seq.end(),[&](int i,int j){return popcount(mask[i]&u)>popcount(mask[j]&u);});
 for(int j:seq){del(can,j);put(chosen,j);dfs(u&~mask[j],can,residual-1,chosen);del(chosen,j);}
}
int main(int argc,char**argv){
 vector<V>n,p;
 for(int a=0;a<7;++a)for(int b=0;b<7;++b)for(int c=0;c<7;++c)for(int d=0;d<7;++d){
  V v={a,b,c,d};auto j=find_if(v.begin(),v.end(),[](int t){return t;});
  if(j==v.end())continue;if(*j<=3&&dot(v,v)==2)n.push_back(v);if(*j==1&&dot(v,v)==0)p.push_back(v);
 }
 if(n.size()!=175||p.size()!=50)return 1;
 mask.resize(175);hitters.resize(50);
 for(int i=0;i<175;++i)for(int j=0;j<50;++j)if(dot(n[i],p[j])==0){mask[i]|=1ull<<j;put(hitters[j],i);}
 for(auto x:n)for(auto y:p)if(dot(x,y)==0){
  B S{};
  for(int t=0;t<7;++t){
   V z;for(int k=0;k<4;++k)z[k]=mod7(x[k]+t*y[k]);
   if(*find_if(z.begin(),z.end(),[](int g){return g;})>3)for(auto&g:z)g=mod7(-g);
   put(S,lower_bound(n.begin(),n.end(),z)-n.begin());
  }
  tangent.insert(S);
 }
 cerr<<"tangent "<<tangent.size()<<'\n';
 B opts{},start{};put(start,0);for(int i=1;i<175;i++)put(opts,i);
 dfs(((1ull<<50)-1)&~mask[0],opts,(argc>1?stoi(argv[1]):8)-1,start);
 cerr<<nodes<<" nodes, "<<an<<" covers reached, "<<with7<<" simple\n";
}
