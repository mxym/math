#include <iostream>
#include <vector>
#include <array>
#include <numeric>
#include <cassert>
#include <string>
#include <cstdlib>
using namespace std;using I=__int128_t;using Z=long long;
int main(){
 int m,r;Z d;cin>>m>>r>>d;assert(m>0 && m<4000 && r==14 && 0<d && d<1000000000);
 vector<int>b(m),lo(m),hi(m);vector<Z>e(m);vector<array<Z,14>>Y(m),V(m);vector<char> live(m,1);
 for(int i=0;i<m;i++){cin>>b[i]>>lo[i]>>hi[i]>>e[i];assert(0<=b[i]&&b[i]<(1<<17)&&0<=lo[i]&&lo[i]<=hi[i]&&hi[i]<=99&&e[i]>=0&&e[i]<=28*d);for(auto&x:Y[i]){cin>>x;assert(x>=-2&&x<=7);}for(auto&x:V[i]){cin>>x;assert(x>-(1LL<<54)&&x<(1LL<<54));}}
 array<vector<char>,2>A;for(auto&v:A)v.assign(m*m,0);
 const int fun[6][2]={{1,1},{1,-1},{2,1},{2,-1},{1,2},{1,-2}};
 const int sq[4][2]={{1,0},{0,1},{1,1},{1,-1}};
 for(int i=0;i<m;i++)for(int j=0;j<m;j++){
  I s=0;for(int h=0;h<14;h++)s+=I(Y[i][h])*V[j][h];
  I x=28*d-e[i],y=28*d-e[j];for(int a=0;a<2;a++){if(a&&(b[i]&b[j]))continue;I c=(1-9*a)*d-s,det=x*y-c*c;if(det<0)continue;
  if(!det && x && y && (x!=y||(c!=x&&c!=-x)))continue;
  bool sig[4]={};int good=0;
  for(int k=0;k<4;k++){I h=sq[k][0],u=sq[k][1];if(a&&h*u>0)continue;
   if(det){I z=y*h*h+x*u*u-2*c*u*h;sig[k]=2*det>=7*d*z;}
   else sig[k]=(x*u==c*h && y*h==c*u && 2*x>=7*d*h*h && 2*y>=7*d*u*u);
   good+=sig[k];
  }
  if(det>0&&good<2)continue;
  bool ok=true;for(auto&hu:fun){int h=hu[0],u=hu[1],g=0;I s0=h*h*x+u*u*y+2*h*u*c;
   for(int k=0;k<4;k++)if(sig[k])g=gcd(g,abs(h*sq[k][0]+u*sq[k][1]));
   if(s0 && (!g||s0<=9*I(d)*g*g)){ok=false;break;}}
  A[a][i*m+j]=ok;
 }}
 for(int q=0;q<25;q++){auto prev=live;
  for(int i=0;i<m;i++)if(prev[i])for(int a=0;a<=1;a++){
   int all=0;int cc[17]={};for(int j=0;j<m;j++)if(prev[j]&&A[a][i*m+j]){
    int n=hi[j]-(i==j);all+=n;int v=b[j];while(v){cc[__builtin_ctz((unsigned)v)]+=n;v&=v-1;}}
   if(all<(a?14:84)){live[i]=0;break;}for(int k=0;k<17;k++){int f=(b[i]>>k)&1,w=a?4*(1-f):18+3*f;if(cc[k]<w){live[i]=0;break;}}
  }if(prev==live)break;
 }
 for(int i=0;i<m;i++)if(live[i]){cout<<b[i]<<' ';for(int j=0;j<m;j++)if(live[j])cout<<int(A[0][i*m+j]+2*A[1][i*m+j]);cout<<'\n';}
}
