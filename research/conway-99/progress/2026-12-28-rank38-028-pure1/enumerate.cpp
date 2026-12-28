#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
using namespace std;using U=unsigned;using Rows=array<U,30>;constexpr int R[]={53,77,83,106,154,166,169,212};int pc(U x){return __builtin_popcount(x);}U bit(int i){return 1u<<i;}
struct Q{Rows A{}; int f[16],g[16],rs[8],cs[8],hf[30]={},hg[30]={};int p=0,q=3,e;};long long nbase,nt,nraw,naccept,nblind,nbad;
void edge(Rows&a,int x,int y){a[x]|=bit(y);a[y]|=bit(x);}
bool valid(Rows&a){for(int i=0;i<30;i++)for(int j=0;j<i;j++)if(pc(a[i]&a[j])>2-int((a[i]>>j)&1))return false;return true;}
bool btest(Q&z,bool fs){
 U high=0,low=0,blind=0;int*d=fs?z.hf:z.hg;for(int i=0;i<30;i++)if(d[i]>=0){if(d[i]==0)blind|=bit(i);else if(d[i]==1)low|=bit(i);else if(d[i]==2)high|=bit(i);else return false;}
 int hdeg=0,zdeg=0,trix=0,ti=0,hf=0;for(int i=0;i<30;i++)if(d[i]>=0){int H=pc(z.A[i]&high),Z=pc(z.A[i]&blind);
  if(d[i]==0){int val=max(Z,H-2);if(val>3)return false;zdeg+=val;trix+=val*(val-1)/2;}
  if(d[i]==1){int val=max(H,Z-1);trix+=val*(val-1)/2;}
  if(d[i]==2){int val=max(H,Z-4);hdeg+=val;if(val>1)return false;trix+=val*(val-1)/2;}
 }
 for(int eh=0;eh<2;eh++)if(hdeg<=2*eh && zdeg<=10+2*eh && trix<=9-5*eh)return true;
 return false;

}
void rec(Q&z,int i){
 if(i==8){for(int j=0;j<8;j++)if(z.cs[j])return;nraw++;
  if(!valid(z.A))return;naccept++;
  if(!btest(z,true)||!btest(z,false))return;nblind++;
  cout<<"B";for(U a:z.A)cout<<" "<<a;cout<<"\n";return;}
 int x=z.f[i+8];int n=z.rs[i];assert(n<=2&&n>=0);
 for(U mask=0;mask<256;mask++)if(pc(mask)==n){
  bool good=true;for(int h=0;h<8;h++)if(mask>>h&1){int y=z.g[8+h];if(z.cs[h]<=0||pc(z.A[x]&z.A[y])>=2){good=false;break;} // pair would become adjacent
    for(int v=0;v<30;v++){if((z.A[x]>>v&1)&&pc(z.A[y]&z.A[v])>=2-int(z.A[y]>>v&1)){good=false;break;}
     if((z.A[y]>>v&1)&&pc(z.A[x]&z.A[v])>=2-int(z.A[x]>>v&1)){good=false;break;}}
    if(!good)break;}
  if(!good)continue;
  for(int h=0;h<8;h++)if(mask>>h&1){edge(z.A,x,z.g[8+h]);z.cs[h]--;}
  rec(z,i+1);
  for(int h=0;h<8;h++)if(mask>>h&1){z.A[x]^=bit(z.g[8+h]);z.A[z.g[8+h]]^=bit(x);z.cs[h]++;}
 }}
int main(){
 for(int flip=0;flip<2;flip++)for(int ip:{1,2,4,5,6,7})for(int jp:{1,2,4,5,6,7})for(int k=0;k<8;k++)for(int l=0;l<8;l++){
  Q z;for(int i=0;i<16;i++)z.f[i]=i;int o=16;for(int j=0;j<16;j++)z.g[j]=(j==0?flip*3:j==3?(1-flip)*3:o++);
  for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(R[i]>>j&1){edge(z.A,z.f[i],z.f[8+j]);edge(z.A,z.g[i],z.g[8+j]);}
  for(int j=0;j<8;j++){int c=((R[0]>>j)&1)+((R[3]>>j)&1);z.rs[j]=c+(l==j);z.cs[j]=c+(k==j);}
  if(z.rs[l]>2||z.cs[k]>2)continue;nbase++;
  edge(z.A,z.f[ip],z.g[jp]);edge(z.A,z.f[ip],z.g[8+k]);edge(z.A,z.g[jp],z.f[8+l]);
  for(int i=0;i<16;i++){z.hf[z.f[i]]=-1;z.hg[z.g[i]]=-1;}for(int i=0;i<8;i++){if(i!=0&&i!=3){z.hf[z.g[i]]=(i==jp);z.hg[z.f[i]]=(i==ip);}z.hf[z.g[8+i]]=z.cs[i];z.hg[z.f[8+i]]=z.rs[i];}
  if(!valid(z.A))continue;if(!btest(z,true)||!btest(z,false))continue;nt++;rec(z,0);
 }
 cerr<<nbase<<" "<<nt<<" "<<nraw<<" "<<naccept<<" "<<nblind<<"\n";
}

