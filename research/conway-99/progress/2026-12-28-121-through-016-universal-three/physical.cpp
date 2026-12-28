#include <bits/stdc++.h>
using namespace std;using Col=uint64_t;using A39=array<Col,39>;int pop(Col u){return __builtin_popcountll(u);}int ind(Col u){return __builtin_ctzll(u);}
#include "proj.hpp"
#include "neg39.hpp"
struct XCol{Col m;int ur,vr;};
#include "direct.hpp"
// H is already fully named on 39 sites in canonical order old27 followed by six extra U+, six V−.
// X0 are the necessary H27 external masks of type 9. All actual external sites have that type.
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int nb;while(cin>>nb){int p,q,c;cin>>p>>q>>c;array<int,12>U,V;for(int&i:U)cin>>i;for(int&i:V)cin>>i;int nc;cin>>nc;vector<Col>X0(nc);for(auto &u:X0)cin>>u;
 array<int,39>ff;for(int&i:ff)cin>>i;
 vector<Col>um[3],vm[3];
 for(int m=0;m<64;m++)if(pop(m)<=2){um[pop(m)].push_back(Col(m)<<27);vm[pop(m)].push_back(Col(m)<<33);}
 int perm[39];perm[p]=0;perm[q]=1;{int j=2;for(int i=0;i<39;i++)if(i!=p&&i!=q)perm[i]=j++;}
 auto rep=[&](Col v){Col m=0;for(;v;v&=v-1)m|=Col(1)<<perm[ind(v)];return m;};
 Col us[2]{};for(int i:U)us[0]|=1ULL<<i;for(int i:V)us[1]|=1ULL<<i;
 for(int di=0;di<nb;di++){int id;cin>>id;A39 H{},A{};for(auto&v:H)cin>>v; if(negative_integer39(H)){cout<<id<<" "<<-8<<" "<<0<<"\n";continue;}
 for(int i=0;i<39;i++)A[perm[i]]=rep(H[i]);
 auto calc=[&]()->pair<int,int>{
  int idu[2][4096]{};int nslot[2]{};
  for(int o=0;o<2;o++){const auto &wing=o?V:U;
   for(int i=0;i<12;i++){int x=wing[i];if((H[x]&H[c])==(1ULL<<(o?q:p)))idu[o][1<<i]=++nslot[o];
    for(int j=0;j<i;j++){int y=wing[j];int need=2-int(H[x]>>y&1)-pop(H[x]&H[y]);if(need<0||need>1)return {-6,0};if(need)idu[o][1<<i|1<<j]=++nslot[o];}}
   if(nslot[o]!=60)return {-5,0};}
  Col bad[39]{};
  for(int i=0;i<39;i++)for(int j=0;j<i;j++)if(2-int(H[i]>>j&1)-pop(H[i]&H[j])==0)bad[i]|=1ULL<<j,bad[j]|=1ULL<<i;
  auto compatible=[&](Col m){for(Col v=m;v;v&=v-1)if(bad[ind(v)]&m||pop(H[ind(v)]&m)>1)return false;return true;};
  Proj pr{};pr.init(A);
  long long ds[39][39]{},s[39]{},total=0;for(int i=0;i<39;i++)if(i!=p&&i!=q)for(int j=0;j<39;j++)if(j!=p&&j!=q){auto d=pr.d[perm[i]-2][perm[j]-2];ds[i][j]=d;s[i]+=d;total+=d;}
  auto feas=[&](Col m){long long b=28*pr.h*pr.h-total;for(Col z=m;z;z&=z-1){int i=ind(z);b+=18*s[i]-81*ds[i][i];for(Col r=z&(z-1);r;r&=r-1)b-=162*ds[i][ind(r)];}return b>=0;};
  vector<XCol>X;int Uct[60]{},Vct[60]{},cnt[39][39]{};
  for(Col m:X0){
   if(!compatible(m))continue;int n1=2-int(m>>c&1)-pop(m&us[0]),n2=2-int(m>>c&1)-pop(m&us[1]);if(n1<0||n2<0||n1>2||n2>2)continue;
   for(Col u:um[n1]){
    Col mu=m|u;if(!compatible(mu))continue;int ui=0;for(int j=0;j<12;j++)ui|=int((mu>>U[j])&1)<<j;int ir=idu[0][ui]-1;if(ir<0)continue;
    for(Col v:vm[n2]){Col w=mu|v;if(!compatible(w)||!feas(w))continue;
     int a=0;for(int j=0;j<12;j++)a|=int((w>>V[j])&1)<<j;int jr=idu[1][a]-1;if(jr<0)continue;
     bool ok=true;for(int i=0;i<39;i++)if(pop(H[i]&w)>2-int(w>>i&1))ok=false;if(!ok)continue;
     ++Uct[ir];++Vct[jr];X.push_back({w,ir,jr});for(Col z=w;z;z&=z-1){int i=ind(z);cnt[i][i]++;for(Col r=z&(z-1);r;r&=r-1)cnt[i][ind(r)]++;}
    }
   }
  }
  if(*min_element(Uct,Uct+60)==0||*min_element(Vct,Vct+60)==0)return {-2,(int)X.size()};
  for(int i=0;i<39;i++){if(cnt[i][i]<14-pop(H[i]))return {-3,(int)X.size()};for(int j=i+1;j<39;j++)if(cnt[i][j]<2-int(H[i]>>j&1)-pop(H[i]&H[j]))return {-3,(int)X.size()};}
  auto price=directPrice(H,X,180);if(price>0)return {-4,(int)X.size()}; if(getenv("DUMP"))for(auto x:X)cout<<"C "<<id<<" "<<x.m<<" "<<x.ur<<" "<<x.vr<<"\n";return {0,(int)X.size()};};
  auto [a0,b0]=calc();cout<<id<<" "<<a0<<" "<<b0<<"\n";
 }cout<<flush;}}
