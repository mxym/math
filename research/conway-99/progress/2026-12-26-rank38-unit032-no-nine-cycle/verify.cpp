#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;
int wt(U s){return __builtin_popcountll(s);}
struct Neigh {U p,n;};struct Vertex{int site;Neigh s;};
bool has(Neigh v,int i){return ((i<36?v.p:v.n)>>(i%36))&1;}
int com(Neigh a,Neigh b){return wt(a.p&b.p)+wt(a.n&b.n);}
int cap(int i,int j){return (j-i+9)%9%2;} // T_i: offsets 1,3,5,7
int pairid[9][9];array<int,36> L,H;
U bits(int j){return 1ULL<<j;}
bool star(int i,int v){return L[v]==i?cap(i,H[v]):(H[v]==i?cap(i,L[v]):false);}
vector<Vertex> gen(){
 int n=0;for(int i=0;i<9;i++)for(int j=i+1;j<9;j++){pairid[i][j]=pairid[j][i]=n;L[n]=i;H[n++]=j;}
 array<U,9> source{},X{};for(int i=0;i<9;i++)for(int v=0;v<36;v++){if(L[v]==i||H[v]==i)source[i]|=bits(v);if(star(i,v))X[i]|=bits(v);}
 vector<Vertex> vs;array<int,5> orbit{};
 for(int t=0;t<36;t++){int a=L[t],b=H[t];vector<int> outside;for(int v=0;v<36;v++)if(!(bits(v)&(source[a]|source[b])))outside.push_back(v);assert(outside.size()==21);
  auto row=[&](int i,int j){vector<int>opp;for(int k=0;k<9;k++)if(k!=i&&cap(i,k)!=cap(i,j))opp.push_back(pairid[i][k]);assert(opp.size()==4);vector<U> ans;U full=bits(t);for(int z:opp)full|=bits(z);for(int z:opp)ans.push_back(full^bits(z));return ans;};
  array<int,9> f{},x{};for(int i=0;i<9;i++){int fe=i==a||i==b;int xi=star(i,t);
   int ge=1-int(a!=i&&!cap(i,a))-int(b!=i&&!cap(i,b));
   f[i]=-4*fe;x[i]=3*xi-ge-3*fe;}
  int k=0;for(U r:row(a,b))for(U s:row(b,a)){U neg=r|s;assert(wt(neg)==7);
   for(int l=0;l<21;l++)for(int m=0;m<l;m++)for(int h=0;h<m;h++){
    U pos=bits(outside[l])|bits(outside[m])|bits(outside[h]);bool ok=true;
    for(int i=0;i<9&&ok;i++)if(wt(pos&source[i])-wt(neg&source[i])!=f[i]||wt(pos&X[i])-wt(neg&X[i])!=x[i])ok=false;
    if(ok){vs.push_back({t,{pos,neg}});vs.push_back({36+t,{neg,pos}});k++;}
   }}
  int j=min(b-a,9-(b-a));assert(k==(j<3?1:13));orbit[j]+=k;
 }
 assert((orbit==array<int,5>{0,9,9,117,117}));
 sort(vs.begin(),vs.end(),[](Vertex a,Vertex b){if(a.site!=b.site)return a.site<b.site;if(a.s.n!=b.s.n)return a.s.n<b.s.n;return a.s.p<b.s.p;});
 for(int i=1;i<(int)vs.size();i++)assert(vs[i].site!=vs[i-1].site||vs[i].s.p!=vs[i-1].s.p||vs[i].s.n!=vs[i-1].s.n);
 return vs;
}
// Exact clique-decision by an independent-set coloring upper bound on each remaining prefix.
const int W=8;
struct Set{array<U,W> v{};int first()const{for(int i=0;i<W;i++)if(v[i])return 64*i+__builtin_ctzll(v[i]);return -1;}
 void add(int i){v[i/64]|=bits(i%64);}void erase(int i){v[i/64]&=~bits(i%64);}void sub(const Set&b){for(int i=0;i<W;i++)v[i]&=~b.v[i];}Set cut(const Set&b)const{Set r;for(int i=0;i<W;i++)r.v[i]=v[i]&b.v[i];return r;}};
struct Search{vector<Set> rel;int target;uint64_t nodes=0;
 bool go(Set S,int depth){++nodes;if(depth>=target)return true;
  array<unsigned short,W*64> vs{},cs{};Set todo=S;int n=0,cl=0;
  while(todo.first()>=0){Set rem=todo;++cl;for(int i=rem.first();i>=0;i=rem.first()){vs[n]=i;cs[n++]=cl;rem.erase(i);todo.erase(i);rem.sub(rel[i]);}}
  while(n){--n;if(depth+cs[n]<target)return false;int i=vs[n];if(go(S.cut(rel[i]),depth+1))return true;S.erase(i);}return false;}
 bool run(){assert(rel.size()<=64*W);Set all;for(int i=0;i<(int)rel.size();i++)all.add(i);return go(all,0);}
};
bool compat(const Vertex&a,const Vertex&b){return a.site!=b.site&&has(a.s,b.site)==has(b.s,a.site)&&com(a.s,b.s)<=2-int(has(a.s,b.site));}
int main(){
 // Same decision code must accept a full 44-clique, and reject when one edge is missing.
 Search test{vector<Set>(44),44};for(int i=0;i<44;i++)for(int j=0;j<44;j++)if(i!=j)test.rel[i].add(j);assert(test.run());test.rel[0].erase(1);test.rel[1].erase(0);assert(!test.run());
 auto v=gen();int n=v.size();assert(n==504);vector<int> idx(n),deg(n);iota(idx.begin(),idx.end(),0);
 int edges=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(compat(v[i],v[j]))deg[i]++,deg[j]++,edges++;
 sort(idx.begin(),idx.end(),[&](int i,int j){return deg[i]>deg[j]||(deg[i]==deg[j]&&i<j);});
 Search s{vector<Set>(n),44};for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(compat(v[idx[i]],v[idx[j]]))s.rel[i].add(j),s.rel[j].add(i);
 assert(!s.run());cout<<"PASS: 36 labels; 1/1/13/13; 504 signed profiles; "<<edges<<" compatible pairs; 44-clique absent, "<<s.nodes<<" exact nodes.\n";
}
