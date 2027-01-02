#include<bits/stdc++.h>
using namespace std;using ll=long long;using U=unsigned long long;
const int n=175;int w[n],P[n][n],v[49][n],B[49][49],idx[49],T[49],m,k,G[n],target;bool ban[n];ll raw=0,pos=0,alive1=0,alive2=0,mingap=LLONG_MAX;
int cmpv[n];
void price(int S){
 raw++; if(S<0)return;pos++;int cnt[120]{};int sum=0,ac=0,t=0;
 for(int i=0;i<n;i++)if(!ban[i])cnt[abs(G[i])]++;
 for(;ac+cnt[t]<100;t++){sum+=t*t*cnt[t];ac+=cnt[t];}sum+=(100-ac)*t*t;
 if(sum>112*S)return;alive1++;
 // Test exact tangent lower bounds using a short grid joining a boundary allocation to its minimizing support.
 int x[n],y[n],best[n],a[n];ll vals[n];vector<int> ids;for(int i=0;i<n;i++)if(!ban[i])ids.push_back(i);
 for(int i=0;i<n;i++)x[i]=ban[i]||abs(G[i])>t?0: abs(G[i])<t?256:((256*(100-ac)+cnt[t]/2)/cnt[t]);
 for(int step=0;step<16;step++){
  for(int i=0;i<n;i++)y[i]=((16-step)*x[i]+step*(step?best[i]:0)+8)/16*G[i];
  ll C=0;for(int i=0;i<n;i++){int z=0;for(int j=0;j<n;j++)z+=P[i][j]*y[j];a[i]=z;C+=(ll)z*y[i];vals[i]=56LL*256*256*G[i]*G[i]+512LL*G[i]*z;}
  sort(ids.begin(),ids.end(),[&](int i,int j){return make_pair(vals[i],i)<make_pair(vals[j],j);});
  ll D=-C-112LL*S*56*256*256;for(int j=0;j<100;j++)D+=vals[ids[j]];
  if(D>0){mingap=min(mingap,D);return;}
  if(!step){fill(best,best+n,0);for(int j=0;j<100;j++)best[ids[j]]=256;}
 }
 alive2++;if(alive2<12001){cout<<"OPEN "<<S;for(int i=0;i<k;i++)cout<<" "<<T[i];cout<<"\n";}
}
void go(int dep,int start,int S){
 if(dep==k){price(S);return;}for(int x=start;x<=49-(k-dep);x++){
  int cost=6;for(int j=0;j<dep;j++)cost+=B[T[j]][x];T[dep]=x;
  for(int a=0;a<n;a++)G[a]+=v[x][a];ban[idx[x]]=1;go(dep+1,x+1,S+cost);ban[idx[x]]=0;for(int a=0;a<n;a++)G[a]-=v[x][a];
 }}
int main(int argc,char**argv){for(int&i:w)cin>>i;for(int i=0;i<49;i++){cin>>idx[i];for(int&z:v[i])cin>>z;for(int&z:B[i])cin>>z;}for(auto&r:P)for(int&i:r)cin>>i;assert(cin);
 for(int j=1;j<argc;j++){k=atoi(argv[j]);assert(k>=1&&k<=9);raw=pos=alive1=alive2=0;mingap=LLONG_MAX;T[0]=0;
 for(int a=0;a<n;a++)G[a]=w[a]+v[0][a];ban[idx[0]]=1;go(1,1,-36);cout<<"TOTAL "<<k<<" "<<raw<<" "<<pos<<" "<<alive1<<" "<<alive2<<" "<<mingap<<endl;}
}
