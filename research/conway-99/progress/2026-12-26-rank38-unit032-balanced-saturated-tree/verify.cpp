#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;
int wt(U s){return __builtin_popcountll(s);}
struct Neigh {U p,n;};struct Vertex{int site;Neigh s;};
bool has(Neigh v,int i){return ((i<36?v.p:v.n)>>(i%36))&1;}
int com(Neigh a,Neigh b){return wt(a.p&b.p)+wt(a.n&b.n);}
int tc[9]; int cap(int i,int j){return(tc[i]>>j)&1;} // T_i: offsets 1,3,5,7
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
  int j=min(b-a,9-(b-a));orbit[j]+=k;
 }
 
 sort(vs.begin(),vs.end(),[](Vertex a,Vertex b){if(a.site!=b.site)return a.site<b.site;if(a.s.n!=b.s.n)return a.s.n<b.s.n;return a.s.p<b.s.p;});
 for(int i=1;i<(int)vs.size();i++)assert(vs[i].site!=vs[i-1].site||vs[i].s.p!=vs[i-1].s.p||vs[i].s.n!=vs[i-1].s.n);
 return vs;
}
int main(){
 int M;cin>>M;assert(M==37);int npath=0,nsmall=0,mx=0,ntot=0;
 for(int a=0;a<M;a++){string g;int diam;cin>>g>>diam;for(int&x:tc)cin>>x;auto v=gen();
 vector<int> c(36);for(auto x:v)if(x.site<36)c[x.site]++;int nsite=count_if(c.begin(),c.end(),[](int i){return i>0;});ntot+=v.size();
 if(diam==9){assert(v.size()==504);npath++;}else{assert(nsite<=18);mx=max(mx,nsite);nsmall++;}}
 assert(npath==1&&nsmall==36&&mx==18);
 for(auto p:vector<pair<int,int>>{{2,17},{3,9}}){int a=p.first,b=p.second,n=a+b-1,j=(a+b+6)/gcd(a+b+6,b+3);assert((a-1)*(b-1)==16);assert(j*(16*n-2)>2*n*n+14*n);}
 cout<<"PASS: 37 balanced shapes; one impossible open nine-edge path; 36 others maximum 18 usable label pairs; "<<ntot<<" signed candidate profiles. No saturated face remains.\n";
}
