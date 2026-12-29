#define OLD_PROP
#include "prop.hpp"
int main(int argc,char**argv){int key,ex[99],ix=0;while(cin>>key>>n){ix++;for(int i=0;i<99;i++)cin>>ex[i];board b{};int p[2]={31,7|32|(n==6?16:64)},r[2]={9,34};for(int i=0;i<99;i++){b.hi[i]=uni^bit(i);for(int j=0;j<n;j++)if(ex[i]>>j&1)b.lo[i]|=bit(j);else b.hi[i]&=~bit(j);}for(int i=0;i<n;i++){b.hi[i]=b.lo[i]=0;for(int j=0;j<99;j++)if(ex[j]>>i&1)b.lo[i]|=bit(j);b.hi[i]=b.lo[i];}
 auto dcol=[&](int x,int j){return x==j?3:-int(!!(b.lo[x]&bit(j)));};F.clear();bool bad=false;set<vector<int>>seen;
 auto add=[&](vector<int> v,int q,int mark,M roots)->bool{int k=0,l=0,hi=0;W w;w.q=q;w.roots=roots;for(int i=0;i<99;i++){w.f[i]=v[i];k+=v[i]*v[i];if(v[i]==1)w.po|=bit(i);if(v[i]==-1)w.ne|=bit(i);hi=max(hi,abs(v[i]));l+=v[i];}if(l!=-11*q)abort();if(q==0&&k==0)return true;if(!seen.insert(v).second)return true;
 if(q==0&&(k<14||k==16||k==20||k==24||(k<=24&&hi>1)||(k==26&&hi==1)))return false;if(q==1&&(k<21||(k==21&&hi>1)))return false;if(q==2&&(k<22||k==24||k==26||(k<=30&&hi>1)))return false;
 if(hi!=1)return true;w.cost=mark?-1:k;F.push_back(w);return true;};
 vector<vector<int>> arr;for(int j=0;j<2;j++){vector<int> y(99);for(int i=0;i<99;i++)y[i]=i<n&&(p[j]>>i&1)?1:-((ex[i]>>(7+j))&1);arr.push_back(y);if(!add(y,1,1,r[j]))abort();}
 for(int j=0;j<2;j++){auto y=arr[j];int a=first(r[j]),c=first(r[j]^bit(a));for(int i=0;i<99;i++)y[i]=dcol(a,i)+dcol(c,i)-y[i];arr.push_back(y);if(!add(y,1,0,r[j]))abort();}
 for(int i=0;i<4;i++)for(int j=0;j<i;j++){vector<int>z(99);for(int k=0;k<99;k++)z[k]=arr[i][k]-arr[j][k];if(!add(z,0,0,0))bad=true;
  for(int x=0;x<n;x++)if(abs(z[x])>=2){int sg=z[x]>0?1:-1;vector<int> y(99);for(int k=0;k<99;k++)y[k]=dcol(x,k)-sg*z[k];if(!add(y,1,0,0))bad=true;}}
 vector<int> v(99);for(int k=0;k<99;k++)v[k]=dcol(0,k)+dcol(1,k)+dcol(2,k)-arr[0][k]-arr[1][k];if(!add(v,1,0,0))bad=true;
 if(bad){continue;}int ref=prop(b);if(!ref){cout<<ix<<" "<<key;for(auto w:F){cout<<" F "<<w.q<<" "<<w.cost<<" ";pr(w.po);cout<<" ";pr(w.ne);}cout<<" A";for(int i=0;i<99;i++){cout<<" ";pr(b.lo[i]);cout<<" ";pr(b.hi[i]);}cout<<endl;}
}}
