#include <bits/stdc++.h>
using namespace std;int pc(int w){return __builtin_popcount(w);}int lo(int w){return __builtin_ctz(w);}
bool adm(int q,int n){q=abs(q);if(n<11*q)return false;if(q==0&&(n>0&&n<14||n==16||n==24||n==26))return false;if(q==1&&n<=21)return false;if(q==2&&(n==24||n==28||n==30))return false;return true;}
int nr,split,B,which[26],qty[100],f[100][14],a[26],D[26],O[26],cS[4096],qS[4096];int tv(int i){return f[i][0]-f[i][1]+f[i][2]-f[i][3]+f[i][4]-f[i][5]+f[i][6]-f[i][7];}
int wv(int i){return f[i][4]+f[i][5]+f[i][6]+f[i][7]-f[i][0]-f[i][1]-f[i][2]-f[i][3];}
struct F{int v[26],q,n;};const int MAXS=95;
vector<F> fam;
int calc(const F&t,const int*m,int X,int q,int n){int r=0,s=0,ss=0,hi=0,bi[26],k=0;
 for(int i=0;i<26;i++){int z=(t.v[i]+2*pc(O[i]&X)-pc(O[i])-3*(i<14?0:2*(X>>(i-14)&1)-1))/2;s+=z;ss+=z*z;bi[i]=z;if(abs(z)>=2)hi|=1<<i;}
 int rest=abs(-11*q-s),h=rest/73;if(ss+73*h*h+(rest%73)*(2*h+1)>n)return 1;
 for(int u=hi;u;u&=u-1){int i=lo(u),x=bi[i]<0?1:-1;int q1=q+x,n1=n+23+2*x*(7*bi[i]+2*q);if(!adm(q1,n1))return 2;
  if(n1>95)continue;
  for(int j=0;j<26;j++)if(j!=i){int b=bi[j]-x*(a[i]>>j&1);if(abs(b)<2)continue;int y=b<0?1:-1;int n2=n1+23+2*y*(7*b+2*q1);if(!adm(q1+y,n2))return 3;
   if(n2-11*abs(q1+y)<=20){int h=0;for(int l=0;l<26;l++){int z=bi[l]+x*(3*(i==l)-(a[i]>>l&1))+y*(3*(j==l)-(a[j]>>l&1));h+=z*z+(q1+y>=0?z:-z);}if(h>n2-11*abs(q1+y))return 4;}
  }
 }return 0;}
int scan(){
 for(int i=0;i<26;i++)O[i]=a[i]>>14;
 for(int x=0;x<4096;x++){int v=0;for(int t=x;t;t&=t-1)v+=pc(O[14+lo(t)]&~x);cS[x]=0;for(int i=0;i<12;i++)cS[x]+=pc(O[14+i]);cS[x]=cS[x]/2-2*v;qS[x]=2*pc(x)-12;}
 for(auto&t:fam){int odds=0;for(int i=0;i<12;i++)odds+=t.v[14+i];int inner[4096]={};for(int x=1;x<4096;x++)inner[x]=inner[x&(x-1)]+t.v[14+lo(x)];
 for(int x=0;x<4096;x++){int s=qS[x],q=(t.q-s)/2;
  int n=(t.n+252+2*s*s-14*cS[x]-14*(2*inner[x]-odds)-4*t.q*s)/4;if(!adm(q,n))return 1;
  if(n-11*abs(q)>37&&n>72)continue;int k=calc(t,0,x,q,n);if(k)return k+1;
 }}return 0;}
int main(int argc,char**argv){ifstream fff(argv[1]);fff>>nr>>split>>B;for(int&x:which)fff>>x;string line;getline(fff,line);for(int i=0;i<nr;i++){getline(fff,line);istringstream ss(line);ss>>qty[i];for(int j=0;j<12;j++)ss>>f[i][j];}
 int num[100]={};for(int u=0;u<split;u++)num[u]+=qty[u];for(int u:which)num[u]++;
 for(int b=-1;b<8;b++)for(int g=-1;g<=1;g+=2)for(int tf=0;tf<2;tf++){if(b<0&&g<0)continue;F t{};t.q=(tf?0:4)+(b<0?0:g*(b<4?2:4));for(int u=0;u<nr;u++){int val=(tf?tv(u):wv(u))+(b<0?0:2*g*f[u][b]);t.n+=num[u]*val*val;for(int i=0;i<26;i++)if(which[i]==u)t.v[i]=val;}if(t.n>170)continue;fam.push_back(t);}
 int count[8]={},loops=0;int leaves[14];while(cin>>a[0]){for(int i=1;i<14;i++)cin>>a[i];for(int i=0;i<14;i++){cin>>leaves[i];a[i]|=leaves[i]<<14;}for(int j=0;j<12;j++){int m;cin>>m;a[14+j]=m<<14;for(int i=0;i<14;i++)a[14+j]|=(leaves[i]>>j&1)<<i;}
 int k=scan();count[k]++;if(!k){for(int i=0;i<14;i++)cout<<(a[i]&16383)<<" ";for(int x:leaves)cout<<x<<" ";for(int i=14;i<26;i++)cout<<(a[i]>>14)<<(i==25?'\n':' ');}if(++loops%250==0){cerr<<loops<<' ';for(auto x:count)cerr<<x<<' ';cerr<<endl;}
 }cerr<<"END "<<loops<<' ';for(auto x:count)cerr<<x<<' ';cerr<<endl;}
