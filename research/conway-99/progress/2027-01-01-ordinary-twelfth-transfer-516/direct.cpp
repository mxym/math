#include <bits/stdc++.h>
using namespace std;
using ll=long long;
int C(int n){return n*(n-1)/2;}
const int M[]={0,0,0,0,1,0,3,6,8,11,15,19,23,23,23};
const ll INF=1000000000000000;
using Costs=array<ll,24>;
Costs prices(int empty,int g,ll a,ll beta,ll c,ll t){
  Costs best;best.fill(INF);best[0]=0;
  for(int m=1;m<=23;m++)for(int k=4;k<=14;k++)if(m<=M[k]&&(m>1||k==4))
  for(int j=0;j<=k/2;j++)if(7-k+j>=0&&(m>1||j==0)&&!(k==12&&j==6&&m>20))
  for(int s=max(5,m);s<=5*m;s++){
    int B=C(14-k)-(7-k+j),U=84-s-2*m,R=U-B;
    if(R<0||s+m>C(k)-j)continue;
    int P=(k==12&&m==23?125:0);
    for(int i=0;i<=5;i++)P=max(P,5*m*i-C(i+1)*s);
    for(int d=0;d<=14-k;d++){
       int b=14-k-d;if(!empty&&b)continue;
       int high=((k==13||k==12&&j==6)&&m>=12)?min(d,(m+R)/12):0;
       int w=min(d/2,7-k+j),v=C(d)-w;
       for(int z=0;2*z<=U+m;z++){
         int I=min({12*d,4*z,z*d,z+g*v+12*w,2*z+min(B,C(d))});
         for(int pi=0;pi<=(empty?min(R,m):0);pi++){
            int O=max(m==1?2:0,s+2*m-C(k)+j+pi);
            if(O>2*m||O>m+R||O-I>m-2*z+R||O+z>m+R+(g-1)*v+12*w)continue;
            int e=min(b*k,O);
            ll q=100LL*(19012*k+292*P-13133*m)+a*(O-I)+(c-a)*e+beta*(2*z-m+pi)-2*c*pi+t*(max(0,I-11*d)-high);
            best[m]=min(q,best[m]);
         }
       }
    }
  }
  return best;
}
using SA=array<ll,100>;
SA dp(Costs x,int empty){
  ll d[100][17][24]={};
  for(int i=0;i<100;i++)for(int j=0;j<17;j++)for(int r=0;r<24;r++)d[i][j][r]=INF;
  d[0][0][0]=0;SA ans;ans.fill(INF);
  for(int i=0;i<100-empty;i++){
    int n=99-empty-i;
    for(int e=9-empty;e<=16;e++)ans[n]=min(ans[n],d[i][e][(-n+1600)%16]+n*x[1]);
    if(i+n+empty!=99)abort();
    if(!n)continue;
    for(int e=0;e<=16;e++)for(int l=0;l<16;l++)if(d[i][e][l]<INF)
    for(int m=empty?0:2;m<=23;m++)if(m!=1){
      ll& u=d[i+1][min(16,e+int(!(m%2)))][(l+m)%16];
      u=min(u,d[i][e][l]+x[m]);
    }
  }
  return ans;
}
int main(){
 for(int g:{3,4}){
   SA M;M.fill(-INF);bool v=g==3;
   for(int s:{-16000,0,16000,20000}){
     int a=(v?105118:107435)+s,be=(v?35039:36776)+3*s/4,t=(v?70080:70659)+s/4;
     auto m=dp(prices(0,g,a,be,a,t),0);
     for(int n=0;n<100;n++)M[n]=max(M[n],m[n]);
   }
   auto e=dp(v?prices(1,g,102978,33434,81982,69545):prices(1,g,105459,35294,77415,70165),1);
   cout<<g<<" "<<*min_element(M.begin(),M.end())<<" "<<*min_element(e.begin(),e.end())<<endl;
 }
}
