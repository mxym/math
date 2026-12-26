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
using S33=array<array<ll,33>,33>;
static S33 h33[2];static ll c0S[2],linS[2][33],prodS[2][33][33];
bool project33(const Z&A,int g){
 constexpr int n=33;int G[n][n],dim=n,lw=3500,info;double B[n*n],E[n],wk[3500];char j='V',u='U';int den=g?77:63,e=g?11:-9,o=g?-2:1,add=g?44:27;
 for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i+n*k]=G[i][k]=add*(i==k)+o+e*int(A[i]>>k&1);
 dsyev_(&j,&u,&dim,B,&dim,E,wk,&lw,&info);if(info){h33[g]={};}
 else{
  if(E[0]<-1e-6){ll x[n],t=0;for(int i=0;i<n;i++)x[i]=llround(B[i]*12000);for(int i=0;i<n;i++)for(int k=0;k<n;k++)t+=x[i]*x[k]*G[i][k];if(t<0)return false;}
  ll M[n][n],GM[n][n];
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){double z=0;for(int t=0;t<n;t++)z+=B[i+n*t]*B[k+n*t]/(E[t]>1e-5?E[t]:0.1);M[i][k]=llround(max(-32768.,min(32768.,sc*den*z)));}
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){ll t=0;for(int v=0;v<n;v++)t+=G[i][v]*M[v][k];GM[i][k]=t;}
  for(int i=0;i<n;i++)for(int k=i;k<n;k++){I x=den*sc*(M[i][k]+M[k][i]);for(int t=0;t<n;t++)x-=I(M[t][i])*GM[t][k];h33[g][i][k]=h33[g][k][i]=flo(x*ss,den*sc*sc)-(i==k?n-1:0);}
 }
 c0S[g]=0;for(int i=0;i<n;i++){ll sum=accumulate(h33[g][i].begin(),h33[g][i].end(),0LL);c0S[g]+=o*o*sum;linS[g][i]=2LL*o*e*sum+ll(e)*e*h33[g][i][i];for(int z=i+1;z<n;z++)prodS[g][i][z]=2LL*e*e*h33[g][i][z];}
 return true;
}
ll norm33(U w,int g){
 ll a=c0S[g];for(U x=w;x;x&=x-1){int i=lo(x);a+=linS[g][i];for(U y=x&(x-1);y;y&=y-1)a+=prodS[g][i][lo(y)];}
 return a;
}

struct Ver {
 const Z&A;Sig vec;int s[33]{},D[2][33]{},ct[2]{},delta[33]{},lim[2][33]{},low[2][33]{},cur[2][33]{},stage=0;U sl[2]{},posQ=mask(6,3)|mask(15,6),negQ=mask(3,3)|mask(9,6),sing=mask(3,18),ZMask=mask(21,12)|4;
 int8_t caps[33][33]{},used[33][33]{};vector<U> accepts[2],chosen;bool timed=false;int nodes=0,budget;
 Ver(const Z&b,const Sig&v,int B):A(b),vec(v),budget(B){
  int sum=accumulate(v.begin(),v.end(),0);int f=sum<0?-1:1; // orient plus as smaller side
  for(int i=0;i<18;i++)s[3+i]=f*v[i];sum=abs(sum);ct[0]=(14-sum)/4;ct[1]=7-ct[0];
  assert(ct[0]>=2&&ct[0]<=3);
  for(int i=0;i<33;i++){
   int v=0;for(U w=A[i];w;w&=w-1)v+=s[lo(w)];
   int xx=-(4*s[i]+v);assert(xx%2==0);delta[i]=xx/2;
   for(int j=0;j<33;j++)caps[i][j]=2-int(A[i]>>j&1)-pc(A[i]&A[j]);
   if(s[i]){sl[s[i]>0]|=U(1)<<i;int g=s[i]>0;low[g][i]=lim[g][i]=(4+s[i]*v)/2;}
   else if(i>=2){for(int g=0;g<2;g++){int z=(g?-1:1)*delta[i];low[g][i]=max(0,z);lim[g][i]=min(ct[g],ct[1-g]+z);}}
  }
 }
 U fP[2]{},fN[2]{};int fT[2][33]{},fRem[2][33]{};
 void strong(){
  for(int k=0;k<2;k++){int root=k?1:0;for(int i=0;i<33;i++){
   int f=3*(root==i)-int(A[root]>>i&1)-(k?-1:1)*qv[i];if(f==1)fP[k]|=U(1)<<i;if(f==-1)fN[k]|=U(1)<<i;}
   assert(pc(fP[k])==5&&pc(fN[k])==16);
   for(int i=0;i<33;i++)fT[k][i]=pc(A[i]&fP[k]);
   for(int i=0;i<33;i++){int oth=0;for(U w=A[i]&~fN[k];w;w&=w-1)oth+=fT[k][lo(w)];fRem[k][i]=6-3*fT[k][i]-oth;}
  }
  for(int sign:{-1,1}){
   U pos=0,neg=0;for(int i=0;i<33;i++){int a=qv[i]+sign*s[i];if(a==2)pos|=U(1)<<i;if(a==-2)neg|=U(1)<<i;}
   for(int i=0;i<33;i++){int val=int(pos>>i&1)-int(neg>>i&1),p=pc(A[i]&pos),n=pc(A[i]&neg);
    for(int g=0;g<2;g++){int z=(g?-1:1)*sign;int cap=z>0?(val>0?0:val<0?4:3)-p:(val<0?0:val>0?4:3)-n;lim[g][i]=min(lim[g][i],cap);}
   }
  }
  for(int i=0;i<33;i++) {
   lim[0][i]=min(lim[0][i],delta[i]+lim[1][i]);lim[1][i]=min(lim[1][i],lim[0][i]-delta[i]);
   low[0][i]=max(low[0][i],delta[i]+low[1][i]);low[1][i]=max(low[1][i],low[0][i]-delta[i]);
  }
 }
 ll sCross[33]{},sBase=0,sRes=0;
 void setupCov(){for(int i=0;i<33;i++)for(int j=0;j<33;j++)sCross[i]+=s[j]*h33[0][i][j];
  ll sq=0;for(int i=0;i<33;i++){sBase+=sCross[i];sq+=s[i]*sCross[i];}sRes=46*ss-sq;
 }
 bool wordOK(U w,int sign){
  ll b=1764*ss-norm33(w,0);if(b<0||sRes<0)return false;ll ip=sBase;for(U p=w;p;p&=p-1)ip-=9*sCross[lo(p)];ll x=sign*126*ss-ip;if(I(x)*x>I(sRes)*b)return false;
  if(norm33(w,1)>3234*ss)return false;

  for(int k=0;k<2;k++){
   int t=pc(w&fP[k]);if(t>2||pc(w&fN[k])!=t+2)return false;
   int oth=0;for(U v=w&~fN[k];v;v&=v-1){int j=lo(v);oth+=fT[k][j];if(!(fP[k]>>j&1)&&t>fRem[k][j])return false;}if(oth>6-3*t)return false;
  }

  for(U a=w;a;a&=a-1){int i=lo(a);for(U b=a&(a-1);b;b&=b-1)if(!caps[i][lo(b)])return false;}
  for(int i=0;i<33;i++)if(pc(A[i]&w)+int(w>>i&1)>2)return false;
  return true;
 }
 vector<U> parents(int root,int sign){vector<U> ret;U use=A[root]&~U(3)&(sl[sign]|ZMask);for(U a=use;a;a&=a-1){int i=lo(a);for(U b=a&(a-1);b;b&=b-1){int j=lo(b);if(caps[i][j])ret.push_back(U(1)<<i|U(1)<<j);}}return ret;}
 bool init(){
  for(int g=0;g<2;g++){
   for(int i=0;i<33;i++)if(low[g][i]>lim[g][i]||lim[g][i]<0||low[g][i]>ct[g])return false;
   auto u=parents(0,g),v=parents(1,g);U dark=mask(3,6)&sl[g],cannot=0;for(int i=0;i<33;i++)if(lim[g][i]==0)cannot|=U(1)<<i;
   for(U p:u)for(U q:v){if((p^q)&4)continue;U par=p|q;if(par&cannot)continue;
    for(U d=dark;;d=(d-1)&dark){U w=par|d;int a=pc(w&posQ),b=pc(w&negQ);
     if(!(w&cannot)&&a==b&&4-a>=0&&4-a<=ct[1-g]&&wordOK(w,g?-1:1))accepts[g].push_back(w);
     if(!d)break;
    }
   }
  }
  return true;
 }
 bool done(){
  U G[40]={};copy(A.begin(),A.end(),G);int deg[7],P=ct[0],N=ct[1];
  for(int i=0;i<7;i++){G[i+33]=chosen[i];deg[i]=4-pc(chosen[i]&sing)/2;for(U t=chosen[i];t;t&=t-1)G[lo(t)]|=U(1)<<(i+33);}
  int m=1<<(P*N);
  for(int h=0;h<m;h++){
   int z[7]={};for(int i=0;i<P;i++)for(int j=0;j<N;j++)if(h>>(N*i+j)&1){z[i]++;z[P+j]++;}
   if(!equal(z,z+7,deg))continue;
   for(int i=0;i<7;i++)G[33+i]=chosen[i];
   for(int i=0;i<P;i++)for(int j=0;j<N;j++)if(h>>(N*i+j)&1){G[33+i]|=U(1)<<(33+P+j);G[33+P+j]|=U(1)<<(33+i);}
   bool ok=true;for(int i=0;i<40&&ok;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])+int(G[i]>>j&1)>2){ok=false;break;}if(!ok)continue;
   for(int a:{-1,1}){
    U pos=0,neg=0;for(int i=0;i<40;i++){int tv=(i<33?qv[i]:0)+a*(i<33?s[i]:(i<33+P?2:-2));if(tv==2)pos|=U(1)<<i;else if(tv==-2)neg|=U(1)<<i;}
    assert(pc(pos)==9&&pc(neg)==9);
    for(int i=0;i<40;i++){int h=int(pos>>i&1)-int(neg>>i&1),p=pc(pos&G[i]),n=pc(neg&G[i]);if(p-n!=-4*h||(h==0&&p>3)||(h>0&&p)||(h<0&&n)){ok=false;break;}}
    if(!ok)break;
   }if(ok)return true;
  }return false;
 }
 bool dfs(int g,const vector<int>&pool,int rem){
  if(++nodes>budget){timed=true;return true;}
  if(!rem){for(int i=0;i<33;i++)if(cur[g][i]<low[g][i]||cur[g][i]>lim[g][i])return false;
   if(g)return done();
   int oldlo[33],oldhi[33];copy(low[1],low[1]+33,oldlo);copy(lim[1],lim[1]+33,oldhi);bool ok=true;
   for(int i=0;i<33;i++)if(!s[i]){int v=cur[0][i]-delta[i];if(v<low[1][i]||v>lim[1][i])ok=false;else low[1][i]=lim[1][i]=v;}
   if(ok){vector<int>list(accepts[1].size());iota(list.begin(),list.end(),0);if(dfs(1,list,ct[1]))return true;}
   copy(oldlo,oldlo+33,low[1]);copy(oldhi,oldhi+33,lim[1]);return false;
  }
  U blocked=0;for(int j=0;j<33;j++){if(cur[g][j]>=lim[g][j])blocked|=U(1)<<j;if(cur[g][j]+rem<low[g][j])return false;}
  vector<int> legal;int ct0[33]{};for(int ix:pool){U w=accepts[g][ix];if(w&blocked)continue;bool ok=true;
   for(U x=w;x&&ok;x&=x-1){int i=lo(x);for(U y=x&(x-1);y;y&=y-1)if(used[i][lo(y)]>=caps[i][lo(y)]){ok=false;break;}}
   if(!ok)continue;for(U x:chosen)if(pc(x&w)>2){ok=false;break;}if(!ok)continue;legal.push_back(ix);
   for(U x=w;x;x&=x-1)ct0[lo(x)]++;
  }
  int j=-1,kd=INT_MAX;for(int i=0;i<33;i++)if(cur[g][i]<low[g][i]){
   int rem0=low[g][i]-cur[g][i];if(ct0[i]<rem0)return false;int d=ct0[i]-rem0;if(d<kd){j=i;kd=d;}
  }
  vector<char>omit(accepts[g].size());for(int ix:legal){U w=accepts[g][ix];if(j>=0&&!(w>>j&1))continue;omit[ix]=1;for(U x=w;x;x&=x-1){int i=lo(x);cur[g][i]++;for(U y=x&(x-1);y;y&=y-1)used[i][lo(y)]++;}
   chosen.push_back(w);vector<int>next;for(int k:legal)if(!omit[k])next.push_back(k);if(dfs(g,next,rem-1))return true;chosen.pop_back();
   for(U x=w;x;x&=x-1){int i=lo(x);cur[g][i]--;for(U y=x&(x-1);y;y&=y-1)used[i][lo(y)]--;}
  }return false;
 }
 bool pat(int k,int p,int q){
  if(++nodes>budget){timed=true;return true;}if(p<0||q<0)return false;
  if(k==13){
   if(p||q)return false;vector<int>idx(accepts[0].size());iota(idx.begin(),idx.end(),0);return dfs(0,idx,ct[0]);}
  int j=k==0?2:k+20,mp=k<=6,mq=k==0||k>=7;
  int old[4]={low[0][j],lim[0][j],low[1][j],lim[1][j]};
  for(int z=old[0];z<=old[1];z++){
   int jump=z-old[0];low[0][j]=lim[0][j]=z;low[1][j]=lim[1][j]=z-delta[j];
   if(pat(k+1,p-mp*jump,q-mq*jump))return true;
  }
  low[0][j]=old[0];lim[0][j]=old[1];low[1][j]=old[2];lim[1][j]=old[3];return false;
 }
 bool test(){setupCov();if(sRes<0)return false;strong();if(!init())return false;int p=2*ct[0],q=2*ct[0];for(U v=A[0];v;v&=v-1)p-=low[0][lo(v)];for(U v=A[1];v;v&=v-1)q-=low[0][lo(v)];return pat(0,p,q);}

};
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
 bool physical(int i){
  auto&x=S[i];if(x.pass<0){Ver v(A,x.s,budget);x.pass=v.test();maxnodes=max(maxnodes,v.nodes);open+=v.timed;}
  return x.pass;
 }
 bool search(vector<uint64_t>P,int n) {
  const int bl=E.empty()?0:E[0].size();vector<int>ord,bd;auto todo=P;int sum=0;
  for(;;){
   bool any=false;for(U x:todo)if(x){any=true;break;}if(!any)break;auto next=todo;int wt=0;
   for(int i=0;i<bl;i++)while(next[i]){int k=i*64+lo(next[i]);U z=U(1)<<(k%64);next[i]&=~z;todo[i]&=~z;wt=max(wt,S[k].wt);ord.push_back(k);bd.push_back(sum+wt);for(int j=i;j<bl;j++)next[j]&=~E[k][j];}sum+=wt;
  }
  for(int i=ord.size()-1;i>=0;i--){if(n+bd[i]<=cap)return false;int k=ord[i];
   if(!budget||physical(k)){if(n+S[k].wt>cap)return true;vector<uint64_t>N(bl);bool any=false;for(int j=0;j<bl;j++){N[j]=P[j]&E[k][j];any|=N[j]!=0;}if(any&&search(N,n+S[k].wt))return true;}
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
 if(argc<5)return 3;ifstream data(argv[1]);M18 L,H;int v;for(int i=0;i<9;i++)data>>v;for(auto&r:L)for(auto&c:r)data>>c;assert(data.good());
 int cap=stoi(argv[2]),lim=stoi(argv[3]),cutoff=stoi(argv[4]);bool red=argc>5&&stoi(argv[5]);words();long long tot=0,fail=0,cut=0,timed=0;int maxwt=0,maxn=0,k[4];Z A;
 while(cin>>k[0]>>k[1]>>k[2]>>k[3]){for(auto&w:A)cin>>w;assert(cin.good());tot++;
  if(!project33(A,0)||!project33(A,1)||!lower(A,L,H)){cut++;continue;}Test t(A,H,cap,cutoff,red);if(t.bad()){fail++;if(fail<=10)cerr<<"not closed "<<tot<<" ids "<<k[0]<<","<<k[1]<<","<<k[2]<<","<<k[3]<<" candidates "<<t.S.size()<<" visited "<<t.maxnodes<<endl;}
  maxwt=max(maxwt,t.maxwt);maxn=max(maxn,(int)t.S.size());timed+=t.open;
  if(tot%2000==0)cerr<<"processed "<<tot<<" failures "<<fail<<" cut "<<cut<<" timeouts "<<timed<<endl;
  if(lim&&tot>=lim)break;
 }cerr<<"FINAL "<<tot<<" fails "<<fail<<" initialneg "<<cut<<" maxwt "<<maxwt<<" maxn "<<maxn<<" timeouts "<<timed<<endl;
 return fail?1:0;
}
