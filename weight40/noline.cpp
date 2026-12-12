#include<bits/stdc++.h>
using namespace std;
using row=array<int,16>;
int c(int v){return __builtin_parity(v)?-1:1;}
int d[]={1,2,4,7};
row s;
struct p{row a;};
vector<p> opts[8];
row trans(row w){for(int j=1;j<16;j*=2)for(int i=0;i<16;i++)if(!(i&j)){int a=w[i],b=w[i^j];w[i]=a+b;w[i^j]=a-b;}return w;}
row wa[8];
void rec(int j,int u,row &w){
 if(j==16){
   row a=trans(w);
   for(int i=0;i<16;i++){
      if((a[i]-16*s[i])%32||abs(a[i])>16*s[i])return;
      a[i]/=16;
   }
   opts[u].push_back({a});return;
 }
 for(int k=-8;k<=8;k+=4)if((abs(wa[u][j]+k+4)%8)==0 && abs(wa[u][j]+4)+abs(k)<=8){
   w[j]=k;rec(j+1,u,w);
 }
}
using Mask=bitset<256>;
using Domains=array<Mask,16>;
Mask dom[8][17];
int order[7]={7,1,6,2,5,3,4};
long long nodes[8],total;
void dive(int n, Domains &D){
  nodes[n]++;
  if(n==7){
    int f[256]={},Dset[256]={};
    for(int i=0;i<4;i++){f[15^(1<<i)]=1;f[(15^(1<<i))+(d[i]<<4)]=1;}
    for(int x=0;x<8;x++)if(c(x)==1)f[15+(x<<4)]=1;
    for(int i=0;i<16;i++){
       assert(D[i].count()==1);int v=0;for(int j=0;j<256;j++)if(D[i][j])v=j;
       for(int k=0;k<8;k++)if(v>>k&1)f[128+16*k+i]=1;
    }
    for(int i=1;i<256;i++){int v=0;for(int x=0;x<256;x++)v+=f[x]*c(i&x);assert(v==-12||v==4||v==-4);if(v==-12)Dset[i]=1;}
    int tri=0;for(int i=1;i<256;i++)for(int j=1;j<i;j++)if(Dset[i]&&Dset[j]&&Dset[i^j])tri++;
    assert(tri>0);total++;
    return;
  }
  int u=order[n];
  for(auto&o:opts[u]){
    Domains dd;bool ok=true;
    for(int i=0;i<16;i++)if((dd[i]=D[i]&dom[u][o.a[i]+8]).none()){ok=false;break;}
    if(ok)dive(n+1,dd);
  }
}
extern "C" int run(){
 for(int u=0;u<8;u++)for(int s=0;s<256;s++){
    int k=0;for(int x=0;x<8;x++)if(s>>x&1)k+=c(u&x);
    dom[u][k+8][s]=1;
 }
 for(int u=0;u<8;u++){
   row a{};for(int i=0;i<4;i++)a[15^(1<<i)]=1+c(d[i]&u);
   for(int x=0;x<8;x++)if(c(x)==1)a[15]+=c(u&x);
   wa[u]=trans(a);
 }
 for(int b:{-8,0,8})for(int r=0;r<16;r++){
    row w{};w[0]=24;w[15]=b;
    for(int i=0;i<4;i++){
       w[1<<i]=4;w[15^(1<<i)]=4*c(r&(1<<i));
    }
    s=trans(w);bool ok=true;
    for(int&i:s){if(i<0||i>128||i%16)ok=false;i/=16;}if(!ok)continue;
    fprintf(stderr,"b=%d r=%d",b,r);
    for(int u=1;u<8;u++){
       opts[u].clear();rec(0,u,w);fprintf(stderr," %zu",opts[u].size());
    }
    Domains D;for(int i=0;i<16;i++)D[i]=dom[0][s[i]+8];
    memset(nodes,0,sizeof(nodes));dive(0,D);
    fprintf(stderr,":");for(auto x:nodes)fprintf(stderr," %lld",x);fprintf(stderr,"\n");
 }
 fprintf(stderr,"COMPLETE: %lld solutions, each negative spectrum contains a line\n",total);
 return 0;
}
int main(){return run();}

