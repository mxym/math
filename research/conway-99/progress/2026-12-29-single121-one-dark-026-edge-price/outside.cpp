#include <bits/stdc++.h>
using namespace std;
int bit(unsigned q){return __builtin_popcount(q);}
int main(){array<vector<int>,10>opts[8];int n;string tag;while(cin>>tag){
 if(tag=="C"){int cid,t,sz;cin>>cid>>t>>sz;opts[cid][t].resize(sz);for(int&v:opts[cid][t])cin>>v;continue;}
 if(tag!="H")return 3;
 int cid;cin>>cid>>n;vector<int>tp(n),D(n),F(n);vector<unsigned>h(n);for(auto&v:tp)cin>>v;for(auto&v:D)cin>>v;for(auto&v:F)cin>>v;for(auto&v:h)cin>>v;
 const int pop[]={1,1,1,6,6,6,6,3,3,66};int R[10][10]{};
 auto S=[&](int i,initializer_list<pair<int,int>> a){for(auto [j,z]:a)R[i][j]=z;};
 S(0,{{1,1},{2,1},{3,6},{4,6}});S(1,{{0,1},{2,1},{5,6},{6,6}});S(2,{{0,1},{1,1},{9,12}});S(3,{{0,1},{4,1},{6,1},{8,1},{9,10}});S(4,{{0,1},{3,1},{5,1},{7,1},{9,10}});S(5,{{1,1},{4,1},{6,1},{8,1},{9,10}});S(6,{{1,1},{3,1},{5,1},{7,1},{9,10}});S(7,{{4,2},{6,2},{8,2},{9,8}});S(8,{{3,2},{5,2},{7,2},{9,8}});
 unsigned mm[10]{},yp=0,yn=0,fp=0,fn=0;int Z[]={0,0,0,1,-1,1,-1,2,-2,0};
 for(int i=0;i<n;i++){mm[tp[i]]|=1u<<i;if(D[i]>0)yp|=1u<<i;if(D[i]<0)yn|=1u<<i;if(F[i]>0)fp|=1u<<i;if(F[i]<0)fn|=1u<<i;}
 vector<unsigned>bad(n);unsigned nop=0,noall=0,roles[10]{};int ep=0,en=0;
 for(int i=0;i<n;i++){if(F[i]>0)ep+=bit(h[i]&fp);if(F[i]<0)en+=bit(h[i]&fn);
  for(int j=0;j<n;j++)if(i!=j&&bit(h[i]&h[j])>=2-int(h[i]>>j&1))bad[i]|=1u<<j;
  if(bit(h[i])==14)noall|=1u<<i;if(bit(h[i]&yp)>=bit(h[i]&yn)+2-4*D[i])nop|=1u<<i;
  if(tp[i]!=9)for(int t=0;t<10;t++)if(bit(h[i]&mm[t])==R[tp[i]][t])roles[t]|=1u<<i;
 }ep/=2;en/=2;
 for(int t=2;t<10;t++)if(bit(mm[t])<pop[t]){
  for(int om:opts[cid][t]){
   int ds=-int(om&1)+int(om>>1&1),xx=om>>2&1,dz=(ds-Z[t])/2+xx,fz=(ds+Z[t])/2;
   if(dz<0||dz>1||abs(fz)>1)continue;
   for(int em=0;em<(1<<(n-16));em++){
    unsigned m=om|(em<<16);
    if((noall&m)||(roles[t]&m)||(dz&&(nop&m)))continue;
    int mn=bit(m&yn),mp=bit(m&yp);
    if(mn>(dz?4:3)||mp>mn+2-4*dz||(dz&&mn<2))continue;
    if((fz>0&&ep+bit(m&fp)>4)||(fz<0&&en+bit(m&fn)>4))continue;
    bool ok=true;for(unsigned a=m;a;a&=a-1)if(bad[__builtin_ctz(a)]&m){ok=false;break;}if(!ok)continue;
    if(t!=9)for(int u=0;u<10;u++)if(bit(m&mm[u])>R[t][u]){ok=false;break;}if(!ok)continue;
    for(int i=0;i<n;i++)if(bit(h[i]&m)>2-int(m>>i&1)){ok=false;break;}
    if(ok)cout<<m<<","<<t<<","<<dz<<","<<fz<<" ";
   }
  }
 }cout<<endl;
}}
