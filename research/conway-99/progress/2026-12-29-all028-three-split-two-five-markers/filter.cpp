// Exact audit of four-column 20-site signed tables. Each eight-neighborhood
// is tested separately (a relaxation); even the two independent tests fail.
#include <array>
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;using Row=array<int,10>;
int a[16],P[16],N[16];long long c[4]={};int pc(int x){return __builtin_popcount(x);}
int flags(Row const&t, Row const&other){
 bool found=false;
 for(int i=0;i<10;i++)for(int j=0;j<i;j++){
  int s=1023^(1<<i)^(1<<j);bool bal=true;
  for(int b=0;b<4;b++){
   int n=0;for(int k=0;k<10;k++)n+=((s>>k)&1)*((t[k]>>b)&1);
   if(n!=4){bal=false;break;}}
  if(!bal)continue;found=true;
  bool ok=true;for(int u:other){int n=0;for(int k=0;k<10;k++)if((s>>k&1)&&pc(u^t[k])<=1)n++;if(n>2){ok=false;break;}}
  if(ok)return 2;
 }
 return found?1:0;
}
void test(){
 c[0]++;for(int i=0;i<16;i++)N[i]=a[i]-P[i];
 for(int i=0;i<16;i++)for(int b=0;b<4;b++)if(!(i>>b&1)){
  int j=i^(1<<b);if(P[i]+P[j]>2||N[i]+N[j]>2)return;}
 c[1]++;Row p,n;int t=0,u=0;
 for(int x=0;x<16;x++){for(int k=0;k<P[x];k++)p[t++]=x;for(int k=0;k<N[x];k++)n[u++]=x;}
 int l=flags(p,n),r=flags(n,p);if(l&&r)c[2]++;if(l==2&&r==2)c[3]++;
}
void gen(int i,int t,int rem){
 if(t>10||t+rem<10)return;if(i==16){test();return;}
 for(P[i]=max(0,a[i]-2);P[i]<=min(2,a[i]);P[i]++)gen(i+1,t+P[i],rem-a[i]);
}
int main(){int n=0;while(cin>>a[0]){for(int j=1;j<16;j++)cin>>a[j];gen(0,0,20);n++;}cout<<n;for(long long x:c)cout<<' '<<x;cout<<'\n';}
