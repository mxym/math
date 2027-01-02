#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <vector>
#include <iostream>
#include <numeric>
#include <gmpxx.h>
using namespace std;
using Z=mpz_class;using V=vector<int>;using A=array<int,20>;using LL=long;
int M[20][20];LL Inv[20][20],m;vector<A> rel;
struct Row{int i;A a;array<LL,20> b{};};
vector<Row> L;vector<vector<LL>> Base;vector<array<Z,21>> Di,Mix;Z dets[21];uint64_t calls=0,rejects=0,zeros=0;
LL base(int a,int b) {
 auto &x=L[a],&y=L[b];int i=x.i,j=y.i;
 int c=i==j?70:9*(abs(M[i][j])==1?7:abs(M[i][j])==2?6:8)-56;
 LL t=0;for(int p=0;p<20;p++)t+=x.a[p]*y.b[p];
 return m*c-63*t;
}
void gen(array<V,20> &D){
 for(int i=0;i<20;i++){
  V h;for(int j=0;j<20;j++)if(abs(M[i][j])==1)h.push_back(j);
  for(unsigned r=0;r<(1u<<h.size());r++){
   if(!i&&!h.empty()&&!(r&1))continue;
   Row x{};x.i=i;for(unsigned k=0;k<h.size();k++)x.a[h[k]]=1-2*int(r>>k&1);
   bool fail=false;for(auto &k:rel)if(inner_product(k.begin(),k.end(),x.a.begin(),0L))fail=true;
   if(fail)continue;
   for(int j=0;j<20;j++)for(int k=0;k<20;k++)x.b[j]+=Inv[j][k]*x.a[k];
   if(70*m<63*inner_product(x.b.begin(),x.b.end(),x.a.begin(),0L))continue;
   D[i].push_back(L.size());L.push_back(x);
  }
 }
 int n=L.size();Base.resize(n);Di.resize(n);Mix.resize(n);
 for(int a=0;a<n;a++){Base[a].resize(n);for(int b=0;b<=a;b++)Base[a][b]=Base[b][a]=base(a,b);Di[a][0]=Base[a][a];}
}
uint64_t cap=0;
bool dfs(array<V,20> const &D,V const &act,int rk){
 calls++;if(cap&&calls>cap){cerr<<"UNRESOLVED\n";exit(5);}if(calls%50000==0)cerr<<calls<<" "<<act.size()<<endl;
 if(act.empty())return true;
 int i=*min_element(act.begin(),act.end(),[&](int a,int b){return D[a].size()<D[b].size();});V rem;
 for(int j:act)if(j!=i)rem.push_back(j);
 sort(rem.begin(),rem.end(),[&](int a,int b){return D[a].size()<D[b].size();});
 for(int a:D[i]){
  bool zero=(Di[a][rk]==0);zeros+=zero;assert(Di[a][rk]>=0);if(!zero)dets[rk+1]=Di[a][rk];
  array<V,20>N;bool bad=false;
  for(int j:rem){
   for(int b:D[j]){
    if(abs(M[i][j])==1&&L[a].a[j]*L[b].a[i]!=M[i][j])continue;
    Z cross=Base[a][b];
    for(int k=0;k<rk;k++){
     cross=cross*dets[k+1]-Mix[a][k]*Mix[b][k];if(k)assert(mpz_divisible_p(cross.get_mpz_t(),dets[k].get_mpz_t()));if(k)mpz_divexact(cross.get_mpz_t(),cross.get_mpz_t(),dets[k].get_mpz_t());
    }
    if(zero){if(cross==0)N[j].push_back(b);continue;}
    Z d=Di[a][rk]*Di[b][rk]-cross*cross;
    if(d<0){rejects++;continue;}
    if(rk)assert(mpz_divisible_p(d.get_mpz_t(),dets[rk].get_mpz_t()));if(rk)mpz_divexact(d.get_mpz_t(),d.get_mpz_t(),dets[rk].get_mpz_t());
    N[j].push_back(b);Di[b][rk+1]=std::move(d);Mix[b][rk]=std::move(cross);
   }
   if(N[j].empty()){bad=true;break;}
  }
  if(!bad&&dfs(N,rem,rk+(!zero)))return true;
 }
 return false;
}
int main(int argc,char**argv){if(argc>1)cap=stoull(argv[1]);int k;cin>>m>>k;assert(0<m&&m<100000000);rel.resize(k);for(auto &p:rel)for(int &a:p)cin>>a;
 for(auto &r:M)for(int &a:r)cin>>a;for(auto &r:Inv)for(LL &a:r){cin>>a;assert(abs(a)<100000000);}assert(cin);
 array<V,20>D;gen(D);V a(20);iota(a.begin(),a.end(),0);dets[0]=1;
 cerr<<"domains";for(auto &v:D)cerr<<" "<<v.size();cerr<<endl;
 bool live=dfs(D,a,0);cout<<live<<" "<<calls<<" "<<rejects<<" "<<zeros<<endl;return live?2:0;}
