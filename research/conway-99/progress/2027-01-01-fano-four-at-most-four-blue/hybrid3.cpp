// Four Fano axes through one point, with exactly five absolute-two contacts.
// Necessary integer local incidence constraints; no LP or numerical checks.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <cstdint>
#include <vector>
namespace engine {
#include "rowfixed.inc"
}
using namespace std;
int pc(int n){return __builtin_popcount((unsigned)n);}
int ff(int n){return __builtin_ctz((unsigned)n);}
constexpr int N=408,W=(N+63)/64;
using mask=array<uint64_t,W>;
int in(int j,int i){return (j>>i)&1;}
bool has(mask a,int i){return (a[i/64]>>(i%64))&1;}
void put(mask&a,int i){assert(i>=0&&i<N);a[i/64]|=1ULL<<(i%64);}
int PT(int t,int i){return 12*t+i;}
int NN(int i,int j){if(i<j)swap(i,j);assert(i!=j);return 168+i*(i-1)/2+j;}
int DE(int i){return 234+i;}
int NP(int i,int j){return 246+4*i+j;}
int NW(int i,int j){return 294+4*i+j;}
int WT(int i){return 398+i;}
int WW(int i,int j){if(i<j)swap(i,j);assert(i!=j);return 402+i*(i-1)/2+j;}
int f[4],n[12],L[84],neg[84],home[84],D[12],w[12],tips[14],targ[N];
int id;
long long raw=0,cheap=0,props=0,open=0,trees=0;
struct Opt{int adj,wm,supp;mask k{};};array<vector<Opt>,84> opts;
void genopt(int v,int j,int a,int b,int s){
 if(j<4){int hit=pc(L[v]&f[j]);
  if(hit==2){for(int pair:{3,5,6})genopt(v,j+1,a|(pair<<(3*j)),b,s|(1<<j));}
  else if(hit==1)genopt(v,j+1,a,b,s);
  else{genopt(v,j+1,a,b|(1<<j),s);for(int t=0;t<3;t++)genopt(v,j+1,a|(1<<(3*j+t)),b,s);}
  return;
 }
 Opt o{a,b,s,{}};mask&k=o.k;
 for(int i=0;i<12;i++)if(in(a,i)){put(k,DE(i));
  for(int j=0;j<i;j++)if(in(a,j))put(k,NN(i,j));
  for(int t=L[v];t;t&=t-1)put(k,PT(ff(t),i));
  for(int j=s;j;j&=j-1)put(k,NP(i,ff(j)));
 }
 for(int j=0;j<4;j++)if(in(b,j)){put(k,WT(j));
  for(int t=L[v];t;t&=t-1)put(k,NW(ff(t),j));
  for(int t=a;t;t&=t-1)put(k,NW(14+ff(t),j));
  for(int i=0;i<j;i++)if(in(b,i))put(k,WW(i,j));
 }
 opts[v].push_back(o);
}
using Fam=array<vector<const Opt*>,84>;
bool prop(Fam&g,int depth){
 for(;;){
  array<mask,84> bot{},top{};int lo[N]{},hi[N]{};
  for(int v=0;v<84;v++)if(neg[v]<0){
   auto&G=g[v];if(G.empty())return false;
   mask a=G[0]->k,b=a;
   for(int t=1;t<(int)G.size();t++)for(int x=0;x<W;x++){a[x]&=G[t]->k[x];b[x]|=G[t]->k[x];}
   bot[v]=a;top[v]=b;
   for(int x=0;x<W;x++){
    for(uint64_t z=a[x];z;z&=z-1)lo[64*x+__builtin_ctzll(z)]++;
    for(uint64_t z=b[x];z;z&=z-1)hi[64*x+__builtin_ctzll(z)]++;
   }
  }
  mask off{},on{};for(int r=0;r<N;r++){if(targ[r]<lo[r]||targ[r]>hi[r])return false;
   if(targ[r]==lo[r])put(off,r);if(targ[r]==hi[r])put(on,r);}
  bool again=false;
  for(int v=0;v<84;v++)if(neg[v]<0&&g[v].size()>1){
   mask kill{},need{};for(int x=0;x<W;x++){kill[x]=off[x]&~bot[v][x];need[x]=on[x]&top[v][x];}
   auto&G=g[v];int k=0;for(auto o:G){bool good=true;
    for(int x=0;x<W;x++)if((o->k[x]&kill[x])||(need[x]&~o->k[x])){good=false;break;}
    if(good)G[k++]=o;}
   if(!k)return false;
   if(k!=(int)G.size()){again=true;G.resize(k);}
  }
  if(!again)break;
 }
 if(!depth)return true;
 int v0=-1;for(int v=0;v<84;v++)if(g[v].size()>1&&(v0<0||g[v].size()<g[v0].size()))v0=v;
 if(v0<0)return true;
 for(auto o:g[v0]){auto h=g;h[v0]={o};trees++;if(prop(h,depth-1))return true;}return false;
}
int lim=0;
void test(){
 raw++;int T[26]{};for(int i=0;i<14;i++)T[i]=(1<<(i^1))|(tips[i]<<14);
 for(int i=0;i<12;i++)T[14+i]=L[n[i]]|(D[i]<<14);
 for(int i=0;i<12;i++){
  int G=T[14+i];targ[DE(i)]=14-pc(G);
  for(int j=0;j<14;j++)targ[PT(j,i)]=2-pc(G&T[j])-in(G,j);
  for(int j=0;j<i;j++)targ[NN(i,j)]=2-pc(G&T[14+j])-in(D[i],j);
  for(int j=0;j<4;j++)targ[NP(i,j)]=(i/3==j?4:1-in(w[i],j));
 }
 for(int j=0;j<4;j++){int b=0;for(int i=0;i<12;i++)if(in(w[i],j))b|=1<<i;
  targ[WT(j)]=15-pc(b);
  for(int i=0;i<26;i++){
   int s=i<14?in(f[j],i):int((i-14)/3==j||in(w[i-14],j));
   targ[NW(i,j)]=3*(1-s)-pc((T[i]>>14)&b);
  }
  for(int i=0;i<j;i++){int c=0;for(int t=b;t;t&=t-1)c+=in(w[ff(t)],i);
   targ[WW(i,j)]=((f[i]&f[j])?2:3)-c;}
 }
 mask avoid{};for(int r=0;r<N;r++){if(targ[r]<0){cheap++;return;}if(!targ[r])put(avoid,r);}
 Fam dom;
 for(int v=0;v<84;v++)if(neg[v]<0){
  for(const auto&o:opts[v]){bool good=true;
   for(int j=0;j<W;j++)if(o.k[j]&avoid[j]){good=false;break;} if(!good)continue;
   for(int b=o.adj;b;b&=b-1)if(w[ff(b)]&(o.wm|o.supp)){good=false;break;} if(!good)continue;
   int row=L[v]|(o.adj<<14);
   for(int i=0;i<26;i++)if(pc(row&T[i])+in(row,i)>2){good=false;break;}
   if(good)dom[v].push_back(&o);
  }
  if(dom[v].empty()){cheap++;return;}
 }
 if(!prop(dom,lim)){props++;return;}
 int mb[84]{},ub[84]{};for(int v=0;v<84;v++)if(neg[v]<0){
   int b=4095,a=0;for(auto&o:dom[v]){a|=o->adj;b&=o->adj;}mb[v]=b;ub[v]=a;
 }
 for(int v=0;v<84;v++){auto& opts=engine::opt84[v];opts.clear();for(auto op:dom[v])opts.push_back(op->adj);}
 if(engine::complete(D,w,mb,ub))open++;else props++;
}
void enumerate(int i,int j){
 if(i==4){test();return;}if(j==4){enumerate(i+1,i+2);return;}
 vector<int>a,b;for(int t=0;t<3;t++){if(!(f[j]&L[n[3*i+t]]))a.push_back(3*i+t);
 if(!(f[i]&L[n[3*j+t]]))b.push_back(3*j+t);}
 if(a.size()!=b.size())return;bool blue=f[i]&f[j];
 auto la=blue?a:vector<int>{-1},lb=blue?b:vector<int>{-1};
 for(int x:la)for(int y:lb){
  vector<int>A,B;for(int t:a)if(t!=x)A.push_back(t);for(int t:b)if(t!=y)B.push_back(t);
  if(blue){w[x]^=1<<j;w[y]^=1<<i;}
  do {for(size_t k=0;k<A.size();k++){D[A[k]]^=1<<B[k];D[B[k]]^=1<<A[k];}
   enumerate(i,j+1);
   for(size_t k=0;k<A.size();k++){D[A[k]]^=1<<B[k];D[B[k]]^=1<<A[k];}
  }while(next_permutation(B.begin(),B.end()));
  if(blue){w[x]^=1<<j;w[y]^=1<<i;}
 }
}
int main(int argc,char**argv){
 engine::initlabels();engine::lim=3000000;if(argc>1)lim=stoi(argv[1]);if(argc>2)engine::lim=stoi(argv[2]);int k=0;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if((i^1)!=j)L[k++]=1<<i|1<<j;
 assert(k==84);long long count=0,raw0=0,c0=0,p0=0,o0=0,b0=0;
 while(cin>>id){fill(neg,neg+84,-1);fill(tips,tips+14,0);
  for(int j=0;j<4;j++){cin>>f[j];assert(pc(f[j])==4);
   for(int k=0;k<3;k++){int i=3*j+k;cin>>n[i];assert(neg[n[i]]<0);neg[n[i]]=i;for(int z=L[n[i]];z;z&=z-1)tips[ff(z)]|=1<<i;}
  }
  for(int v=0;v<84;v++){opts[v].clear();if(neg[v]<0)genopt(v,0,0,0,0);}
  engine::prepare(f,n);raw=cheap=props=open=trees=0;enumerate(0,1);assert(raw==cheap+props+open);
  cout<<id<<" "<<raw<<" "<<cheap<<" "<<props<<" "<<open<<" "<<trees<<endl;
  count++;raw0+=raw;c0+=cheap;p0+=props;o0+=open;b0+=trees;
 }
 cerr<<"TOTAL "<<count<<" "<<raw0<<" "<<c0<<" "<<p0<<" "<<o0<<" "<<b0<<endl;
}
