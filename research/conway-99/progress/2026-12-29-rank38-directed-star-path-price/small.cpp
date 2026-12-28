#include <algorithm>
#include <cstdio>
#include <vector>
#include <tuple>
#include <array>
using namespace std;
int c2(int x){return x*(x-1)/2;}
struct Col{int r,u,d,w,t;};
int main(int ac,char**av){int HMAX=ac>1?atoi(av[1]):4,NMAX=ac>2?atoi(av[2]):7;if(HMAX>NMAX||NMAX>=8)return 2;
 for(int k=4;k<=14;k++){
  vector<Col>C[2];for(int v=0;v<2;v++)for(int r=1;r<=20;r++)for(int u=0;u<=r;u++)for(int d=2;d<=min(12,k-1-v);d++)if(d<=3*r-u&&3*r-u<=5*d&&3*r-2*u<=c2(d)-max(0,d-6)){
   int w=max(0,d+u-min(12,k-1-v));if(w<=2*HMAX)C[v].push_back({r,u,d,w,0});break;}
  for(int j=max(0,k-7);j<=k/2;j++){
   int RM=4*37,UM=2*37,WM=2*HMAX,amax=RM,B=UM+1,T=WM+1,S=(RM+1)*B*T,inf=255;
   vector<unsigned char> D(S,inf),E(S,inf);vector<int>curr{0},next;D[0]=0;
   for(int q=0;q<k;q++){int v=q<k-2*j?0:1;next.clear();for(int loc:curr){int R=loc/(B*T),U=loc/T%B,W=loc%T,b=D[loc];for(Col f:C[v]){
     if(R+f.r>RM||U+f.u>UM||W+f.w>WM)continue;int zz=loc+f.r*B*T+f.u*T+f.w;int val=b+f.d;if(val<E[zz]){if(E[zz]==inf)next.push_back(zz);E[zz]=val;}
    }}for(int loc:curr)D[loc]=inf;D.swap(E);curr.swap(next);}
   int row=168-(14-k)*(13-k)+2*(7-k+j);for(int n=0;n<=NMAX;n++)for(int h=0;h<=min(n,HMAX);h++){
    int best=0;for(int m=1;m<=37;m++){int t=((4*m)*B+2*m)*T;for(int w=0;w<=2*h;w++)if(D[t+w]!=inf&&4*m+D[t+w]<=row+2*n)best=max(best,m);}
    printf("%d %d %d %d %d\n",k,j,n,h,best);
   }fflush(stdout);
  }
 }
}
