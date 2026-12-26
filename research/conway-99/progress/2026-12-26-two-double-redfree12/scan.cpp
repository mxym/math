#include <bits/stdc++.h>
#include <bit>
using namespace std;using ll=long long;using I=__int128_t;using U=uint64_t;using Z=array<U,33>;
using Sig=array<int8_t,18>;using M18=array<array<ll,18>,18>;constexpr ll sc=64,ss=8192;
extern "C" void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
int8_t qv[33]={2,-2,0,-1,-1,-1,1,1,1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,1};
U mask(int start,int n){return ((U(1)<<n)-1)<<start;}
int pc(U x){return popcount(x);}int lo(U x){return countr_zero(x);}
int minWin(int why){return why;}
ll flo(I a,I den){return a>=0?(ll)(a/den):-(ll)((-a+den-1)/den);}
bool lower(const Z&A,const M18&L,M18&H){int n=18;ll G[18][18],M[18][18],GM[18][18];double B[324],ev[18],wk[2500];int lw=2500,info;char j='V',u='U';
 for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i+18*k]=G[i][k]=L[i][k]-16*int(A[3+i]>>(3+k)&1);
 dsyev_(&j,&u,&n,B,&n,ev,wk,&lw,&info);if(info){H={};return true;}
 if(ev[0]<-1e-5){
  ll z[18];for(int i=0;i<n;i++)z[i]=llround(10000*B[i]);ll neg=0;for(int i=0;i<n;i++)for(int k=0;k<n;k++)neg+=z[i]*z[k]*G[i][k];if(neg<0)return false;
 }
 for(int i=0;i<n;i++)for(int k=0;k<n;k++){
  double x=0;for(int t=0;t<n;t++)if(ev[t]>1e-6)x+=B[i+t*18]*B[k+t*18]/ev[t];
  M[i][k]=llround(max(-32768.,min(32768.,sc*112.*x)));
 }
 for(int i=0;i<n;i++)for(int k=0;k<n;k++){ll x=0;for(int t=0;t<n;t++)x+=G[i][t]*M[t][k];GM[i][k]=x;}
 for(int i=0;i<n;i++)for(int k=i;k<n;k++){I a=112*sc*(M[i][k]+M[k][i]);for(int t=0;t<n;t++)a-=I(M[t][i])*GM[t][k];H[i][k]=H[k][i]=flo(a*ss,112*sc*sc)-(i==k?17:0);}
 return true;
}
using B6=array<int,6>;vector<B6> bs[3];
void words(){for(int i=0;i<64;i++){B6 v;for(int k=0;k<6;k++)v[k]=2*((i>>k)&1)-1;
 if((i&1)&&pc(i&7)==pc((i>>3)&7))bs[0].push_back(v);
 if(pc(i)==3){bs[1].push_back(v);bs[2].push_back(v);}}assert(bs[0].size()==10);}
struct Node{Sig s;array<ll,18> col;ll val;int wt;int pass=-1;};
struct Test {
 const Z&A;vector<Node>S;int maxwt=0,maxnodes=0,open=0,cap=3;int budget;bool useRed;
 vector<vector<uint64_t>> E;
 Test(const Z&z,const M18&H,int cp,int lim,bool red):A(z),cap(cp),budget(lim),useRed(red){
  ll cov[3][20][18]={},di[3][20]={},pair[3][3][20][20]={};
  for(int g=0;g<3;g++)for(int i=0;i<int(bs[g].size());i++){
   for(int j=0;j<18;j++)for(int k=0;k<6;k++)cov[g][i][j]+=bs[g][i][k]*H[6*g+k][j];
   for(int k=0;k<6;k++)di[g][i]+=cov[g][i][6*g+k]*bs[g][i][k];
   for(int h=g+1;h<3;h++)for(int j=0;j<int(bs[h].size());j++)for(int k=0;k<6;k++)pair[g][h][i][j]+=cov[g][i][h*6+k]*bs[h][j][k];
  }
  for(int d=0;d<10;d++)for(int m=0;m<20;m++)for(int p=0;p<20;p++){
   ll n=di[0][d]+di[1][m]+di[2][p]+2*(pair[0][1][d][m]+pair[0][2][d][p]+pair[1][2][m][p]);if(n>46*ss)continue;
   Node x;int id[]={d,m,p};for(int i=0;i<18;i++){x.s[i]=bs[i/6][id[i/6]][i%6];x.col[i]=cov[0][d][i]+cov[1][m][i]+cov[2][p][i];}
   x.val=n;int C=red?14:6;x.wt=n<=C*ss?cap+1:min<ll>(cap+1,(46-C)*ss/(n-C*ss));x.wt=1;assert(x.wt>=1);maxwt=max(maxwt,x.wt);S.push_back(x);
  }
 }
 bool search(vector<uint64_t>P,int n) {
  const int bl=E.empty()?0:E[0].size();vector<int>ord,bd;auto todo=P;int sum=0;
  for(;;){
   bool any=false;for(U x:todo)if(x){any=true;break;}if(!any)break;auto next=todo;int wt=0;
   for(int i=0;i<bl;i++)while(next[i]){int k=i*64+lo(next[i]);U z=U(1)<<(k%64);next[i]&=~z;todo[i]&=~z;wt=max(wt,S[k].wt);ord.push_back(k);bd.push_back(sum+wt);for(int j=i;j<bl;j++)next[j]&=~E[k][j];}sum+=wt;
  }
  for(int i=ord.size()-1;i>=0;i--){if(n+bd[i]<=cap)return false;int k=ord[i];
   if(true){if(n+S[k].wt>cap)return true;vector<uint64_t>N(bl);bool any=false;for(int j=0;j<bl;j++){N[j]=P[j]&E[k][j];any|=N[j]!=0;}if(any&&search(N,n+S[k].wt))return true;}
   P[k/64]&=~(U(1)<<(k%64));
  }return false;
 }
 bool bad(){
  int n=S.size(),bl=(n+63)/64;if(!n)return false;E.assign(n,vector<uint64_t>(bl));
  for(int i=0;i<n;i++)for(int j=0;j<i;j++){
   ll raw=0;for(int k=0;k<18;k++)raw+=S[i].s[k]*S[j].s[k];if(abs(raw)>(useRed?14:6))continue;ll ip=0;for(int k=0;k<18;k++)ip+=S[i].s[k]*S[j].col[k];
   ll d=llabs(ip-raw*ss);if(abs(raw)==2)d=min(d,llabs(llabs(ip)-6*ss));if(abs(raw)>6)d=LLONG_MAX;if(useRed)d=min(d,llabs(llabs(ip)-14*ss));
   if(I(d)*d<=I(46*ss-S[i].val)*(46*ss-S[j].val)){E[i][j/64]|=U(1)<<(j%64);E[j][i/64]|=U(1)<<(i%64);}
  }
  vector<U>P(bl,~U(0));if(n%64)P.back()=(U(1)<<(n%64))-1;return search(P,0);
 }
};

int main(int argc,char**argv){
 if(argc!=4)return 2;ifstream data(argv[1]);M18 L,H;int v;for(int i=0;i<9;i++)data>>v;for(auto&r:L)for(auto&c:r)data>>c;assert(data.good());
 words();long long n=0,neg=0,hard=0;int x[4];Z A;
 while(cin>>x[0]>>x[1]>>x[2]>>x[3]){
  for(auto&w:A)cin>>w;if(!cin)return 2;++n;
  if(!lower(A,L,H)){++neg;continue;}Test t(A,H,stoi(argv[2]),0,stoi(argv[3]));
  if(t.bad()){hard++;cout<<"HARD";for(int k:x)cout<<" "<<k;for(U w:A)cout<<" "<<w;cout<<"\n";}
 }
 cout<<"FINAL "<<n<<" "<<neg<<" "<<hard<<"\n";
}
