#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <cstdint>
#include <cstring>
#include <iostream>
#include <array>
using namespace std;using U=uint64_t;using L=long long;
const U S=(1ULL<<36)-(1ULL<<28),P=3ULL<<26,FTC=60ULL|(15ULL<<22);
int pc(U w){return __builtin_popcountll(w);}int lo(U w){return __builtin_ctzll(w);}
U a[46],ban[46];U b0[28],n,U0;int h,z,m,mreq,sz[28],pvt[2][2],nrts[2],m0[2][4]; U zUsed=0,ts[2][32][5];L counts[10];int ds[38];
void add(int i,U w){a[i]=w;for(U s=w;s;s&=s-1)a[lo(s)]|=1ULL<<i;}
void rem(int i,U w){for(U s=w;s;s&=s-1)a[lo(s)]^=1ULL<<i;a[i]=0;}
bool valid(int nn,U w){for(int j=0;j<nn;j++)if(pc(a[j]&w)>2-int((w>>j)&1))return false;
 for(U v=w;v;v&=v-1){int i=lo(v);for(U r=v&(v-1);r;r&=r-1){int j=lo(r);if(pc(a[i]&a[j])>=2-int(a[i]>>j&1))return false;}}return true;}
bool allgood(int nn){for(int i=0;i<nn;i++)for(int j=0;j<i;j++)if(pc(a[i]&a[j])>2-int(a[i]>>j&1))return false;return true;}
U co0=0,kernelN=0;int wanted[8],hits[8],choice[5],order5[5];vector<pair<int,U>> opts[5];
U sel[5];int mx[38][38],seen[38][38];
bool enough(U w,int depth){
 for(int i=0;i<depth;i++)if(pc(sel[i]&w)>2)return false;
 for(U m=w;m;m&=m-1){int a=lo(m);for(U z=m&(m-1);z;z&=z-1){int b=lo(z);if(seen[a][b]>=mx[a][b])return false;}}
 for(int j=0;j<8;j++)if((w>>(28+j)&1)&&hits[j]==wanted[j])return false;return true;
}
void counter(U w,int sgn){
 for(U m=w;m;m&=m-1){int a=lo(m);for(U z=m&(m-1);z;z&=z-1)seen[a][lo(z)]+=sgn;}for(int j=0;j<8;j++)hits[j]+=int(w>>(28+j)&1)*sgn;
}
#include "geo-ridge.inc"
#include "envelope.inc"
int stopafter=1;bool search(int depth,int used){
 counts[3]++;if(depth==5){for(int i=0;i<8;i++)if(hits[i]!=wanted[i])return false;
  counts[4]++;for(int i=0;i<5;i++)add(38+i,sel[i]);if(geo::permits(43,co0) && (++counts[7]) && ENV::pass(co0)){counts[5]++;if(true){cout<<"physical43 masks";for(int i=28;i<43;i++)cout<<" "<<a[i];cout<<"\n";}}
  for(int i=4;i>=0;i--)rem(38+i,sel[i]);return stopafter>0&&counts[5]>=stopafter;}
 int idx=order5[depth];
 for(auto [j,w]:opts[idx]){if((used>>j&1)||!enough(w,depth))continue;sel[depth]=w;counter(w,1);bool ok=true;for(int t=0;t<8;t++)if(wanted[t]-hits[t]>4-depth)ok=false;
  bool stop=ok&&search(depth+1,used|1<<j);counter(w,-1);if(stop)return true;}
 return false;
}
bool goT(U co){
 for(int i=0;i<8;i++)wanted[i]=ds[i+28];for(int i=0;i<38;i++)for(int j=i+1;j<38;j++)mx[i][j]=2-int(a[i]>>j&1)-pc(a[i]&a[j]);
 for(int l=0;l<nrts[0];l++)for(int r=0;r<nrts[1];r++){
  bool empty=false;for(int i=0;i<5;i++){opts[i].clear();order5[i]=i;for(int j=0;j<5;j++){U v=ts[0][l][i]|ts[1][r][j];int nf=pc(v&U0);
   for(int s=0;s<256;s++){U f=U(s)<<28;if((f&co)||pc(f)!=nf)continue;bool ok=true;for(int t=0;t<8;t++)if(s>>t&1&&!wanted[t])ok=false;if(!ok)continue;
    if(valid(38,v|f))opts[i].push_back({j,v|f});}}if(opts[i].empty()){empty=true;break;}}
  if(empty)continue;counts[2]++;sort(order5,order5+5,[](int a,int b){return opts[a].size()<opts[b].size();});if(search(0,0))return true;
 }
 return false;
}
bool advance(){
 for(int i=0;i<28;i++)a[i]=b0[i];
 int p[4]={22,23,24,25},q[4]={22,23,24,25};U fH=15ULL<<(28+4*h),fZ=S^fH;
 do{do{
  for(int i=0;i<8;i++)add(28+i,1ULL<<(i/4)|1ULL<<(2+i%4)|1ULL<<((i<4?p:q)[i%4]));
  U co=0;bool can=allgood(36);
  for(U w=fZ;w;w&=w-1){int idx=lo(w);int k=pc(a[idx]&zUsed);if(k==1)can=false;if(k==2)co|=1ULL<<idx;}
  if(can&&pc(co)==2){counts[0]++;
   for(int flip=0;flip<2;flip++){
    vector<U> pp[2];for(int i=0;i<2;i++){U c=1ULL<<z|1ULL<<pvt[0][i]|1ULL<<pvt[1][i^flip];
     for(int j=0;j<256;j++){U f=U(j)<<28;if(pc(f)!=2||(f&co)||!(f&fH))continue;if(valid(36,c|f))pp[i].push_back(c|f);}}
    for(U w:pp[0]){add(36,w);for(U v:pp[1])if(pc(w&fZ)+pc(v&fZ)==mreq&&valid(37,v)){
      add(37,v);U nc=n|co|(3ULL<<36);bool good=true;
      for(int i=0;i<38;i++){ds[i]=4-4*int(nc>>i&1)+4*int(P>>i&1)+pc(a[i]&P)-pc(a[i]&nc);if(ds[i]<0||ds[i]>4||(ds[i]&&((nc|P)>>i&1)))good=false;}
      if(good){counts[1]++;co0=co;if(geo::permits(38,co)){counts[6]++;if(goT(co))return true;}}
      rem(37,v);
     }rem(36,w);}
   }
  }
  for(int i=7;i>=0;i--)rem(28+i,a[28+i]);
 }while(next_permutation(q,q+4));}while(next_permutation(p,p+4));return false;
}
int main(int argc,char**argv){
 if(argc>1)stopafter=atoi(argv[1]);cin>>h>>n>>U0>>mreq;z=1-h;for(auto&w:b0)cin>>w;
 for(int side=0;side<2;side++){int ix=0;for(int j=0;j<4;j++){int v;cin>>v;zUsed|=1ULL<<v;if(!(FTC>>v&1))pvt[side][ix++]=v;}if(ix!=2)abort();
 cin>>nrts[side];if(nrts[side]>32)abort();for(int i=0;i<nrts[side];i++)for(int j=0;j<5;j++)cin>>ts[side][i][j];}
 bool op=advance();cout<<(op?"OPEN":"DOMAIN")<<" 36/38/shadows/nodes/43/open/38PSD/43PSD";for(int i=0;i<8;i++)cout<<" "<<counts[i];cout<<endl;}
