#include <bits/stdc++.h>
using namespace std;
using U=uint32_t;int pc(U m){return __builtin_popcount(m);}const int hx[10]={3,12,5,5,10,10,9,9,6,6};const U P=15|(7u<<14);const U N=((1u<<25)-1)^P;using Gra=array<U,29>;using Arr=array<U,25>;
long long hist[8]={};long long src[8]={};int id0;
void put(Gra&a,int p,int q){a[p]|=1u<<q;a[q]|=1u<<p;}
void del(Gra&a,int p,int q){a[p]^=1u<<q;a[q]^=1u<<p;}
bool edge(Gra&a,int p,int q){if(pc(a[p]&a[q])>1)return false;
 for(U w=a[p];w;w&=w-1){int u=__builtin_ctz(w);if(pc(a[u]&a[q])>=2-int(a[u]>>q&1))return false;}
 for(U w=a[q];w;w&=w-1){int u=__builtin_ctz(w);if(pc(a[u]&a[p])>=2-int(a[u]>>p&1))return false;}
 put(a,p,q);return true;}
struct Branch{Gra a={};array<int,14> ord,want;int lim[3]={6,6,6};bool seen[8]={};int pg[4];
 void build(int *ed){
  put(a,0,1);put(a,2,3);
  for(int h=0;h<10;h++)for(int x=0;x<4;x++)if(hx[h]>>x&1)put(a,4+h,x);
  for(int i=0;i<4;i++){put(a,17+i,i);put(a,21+i,i);}put(a,17,18);put(a,19,20);
  auto cv=[](int k){return k<10?4+k:21+k-10;};for(int i=0;i<6;i+=2)put(a,cv(ed[i]),cv(ed[i+1]));
  for(int i=0;i<14;i++){ord[i]=cv(i);want[i]=pc(a[cv(i)]&N)+(i>=10);}
  for(int i=0;i<14;i++)if(want[i]>3)return;
  for(int i=0;i<25;i++)for(int j=i+1;j<25;j++)if(pc(a[i]&a[j])>2-int(a[i]>>j&1))return;
  pg[0]=3;pg[1]=5;
  for(int s:{3,5,6})for(int t:{3,5,6})if(s!=t){
   pg[2]=s;pg[3]=t;goP(-4);
  }
 }
 void end(){hist[0]++;seen[0]=true;cout<<"A "<<id0;for(int i=0;i<25;i++)cout<<" "<<hex<<a[i];cout<<dec<<endl;}
 void goP(int k){
  if(k==14){if(lim[0]||lim[1]||lim[2])return;end();return;}
  int z=k<0?17+k+4:ord[k];int need=k<0?2:want[k];if(!need){goP(k+1);return;}
  for(int s=1;s<8;s++)if(k<0?s==pg[4+k]:pc(s)==need){
   bool ok=true;int done=0;for(int j=0;j<3;j++)if(s>>j&1){
    if(lim[j]<=0||!edge(a,z,14+j)){ok=false;break;}lim[j]--;done|=1<<j;
   }
   if(ok)goP(k+1);for(int j=0;j<3;j++)if(done>>j&1){del(a,z,14+j);lim[j]++;}
  }
 }
};
int main(){int ee[6];while(cin>>ee[0]){for(int i=1;i<6;i++)cin>>ee[i];Branch b;b.build(ee);for(int i=0;i<5;i++)src[i]+=b.seen[i];id0++;if(id0%75==0)cerr<<id0<<" "<<hist[0]<<" "<<hist[1]<<" "<<hist[2]<<" "<<hist[3]<<endl;}
 cerr<<"parents "<<id0<<" labelled positive placements "<<hist[0]<<endl;}
