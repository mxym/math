#include <set>
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std; using U=unsigned;
int pa[10][2]={{0,1},{0,2},{0,2},{0,3},{0,3},{1,2},{1,2},{1,3},{1,3},{2,3}};
array<U,29> gr;int ar[8], ord[8],dummy;U cloud[8];vector<U> opts[8];bool verbose;
unsigned long long nodes=0,tot=0,leaf=0,lim=0;int BA,BB;
void edge(array<U,29>&g,int i,int j){g[i]|=1u<<j;g[j]|=1u<<i;}
bool ok(const array<U,29>&g){
 for(int i=1;i<29;i++)for(int j=0;j<i;j++)if(popcount(g[i]&g[j])>2-((g[i]>>j)&1))return false;
 return true;}
struct Perm {array<int,8> tp;array<int,10> sp;};
vector<Perm> perms;
void initperms(int a,int b){perms.clear();int f[]={0,1,2,3,4,5};
 do {
  if(f[0]/2!=f[1]/2||f[2]/2!=f[3]/2||f[0]>=4||f[2]>=4||f[4]<4||f[5]<4)continue;
  if(f[a]!=(f[4]==4?a:b)||f[b]!=(f[5]==5?b:a))continue;
  int pf[]={f[0]/2,f[2]/2,2+(f[4]-4),2+(f[5]-4)};
  for(int sw=0;sw<2;sw++){Perm g;for(int j=0;j<6;j++)g.tp[j]=f[j];g.tp[6]=6+sw;g.tp[7]=7-sw;
   bool used[10]={};for(int j=0;j<10;j++){int p=pf[pa[j][0]],q=pf[pa[j][1]];if(p>q)swap(p,q);
    for(int k=0;k<10;k++)if(!used[k]&&pa[k][0]==p&&pa[k][1]==q){g.sp[j]=k;used[k]=true;break;}}
   perms.push_back(g);
  }
 }while(next_permutation(f,f+6));
}
array<int,10> evalperm(array<int,10> ms,const Perm&g){
 array<int,10> res={};for(int i=0;i<10;i++){int a=ms[i];while(a){int k=__builtin_ctz(a);a&=a-1;res[g.sp[i]]|=1<<g.tp[k];}}
 for(int i:{1,3,5,7})if(res[i]>res[i+1])swap(res[i],res[i+1]);return res;
}
bool canon(){
 array<int,10> v={};for(int i=0;i<8;i++){U vv=cloud[i];while(vv){int k=countr_zero(vv);vv&=vv-1;v[k]|=1<<i;}}
 for(int i:{1,3,5,7})if(v[i]>v[i+1])swap(v[i],v[i+1]);
 for(const Perm&g:perms) if(evalperm(v,g)<v)return false; return true;
}

// Exact integral witness for 2t; floating point is only used to propose an integer test matrix.
#include <cmath>
#include <climits>
using I64=long long; using I128=__int128;
constexpr int NN=29, NS=22, NC=12, NP=10;
constexpr I64 WIT=64,SCALE=8192,Gden=1638,Qden=Gden*WIT*WIT;
static I64 LL[NS][NS], gm[NN][NN],me[NN][NS],mm[NN][NS];
static int qword[NN]={2,0,0,0,0,0,0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,1,1,1,1,1};
static int stword[NN]={4,1,1,1,1,1,1,1,1,1,1,1,1,1,1};
static vector<array<int,NC>> negv;
static vector<int> posby[11]; static int ncap=11;
static unsigned long long result[23]={},numBad=0;
static int firstCap=0,maxMultiplicity=0,maxCan=0;
static I64 divlo(I128 n,I64 den){return n>=0?I64(n/den):-I64((-n+den-1)/den);}
void buildwords(int a,int b){
 negv.clear();for(auto &x:posby)x.clear();
 for(int v=0;v<4096;v++)if(v&1){
  array<int,NC>s;for(int i=0;i<NC;i++)s[i]=((v>>i)&1)*2-1;
  if(popcount(unsigned(v&255))!=4 || s[6]+s[7]||s[8]+s[9]||s[a]+s[10]||s[b]+s[11])continue;
  negv.push_back(s);
 }
 for(int m=0;m<1024;m++)posby[popcount(unsigned(m))].push_back(m);
 if(negv.size()!=40)abort();
}
void lower(const array<U,29>& board){
 // P=(27 I+J-9 A)/63; project off q by qq^t/26, Gram denominator 1638.
 static double c[NN][2*NN];
 for(int i=0;i<NN;i++)for(int j=0;j<NN;j++){
  gm[i][j]=26*(27*(i==j)+1-9*int((board[i]>>j)&1))-63*qword[i]*qword[j];
  // The two known kernel vectors are orthogonal on the board; add a small ridge for finding a useful test.
  c[i][j]=gm[i][j]/double(Gden)+qword[i]*qword[j]/26.+stword[i]*stword[j]/30.+0.0003*(i==j);c[i][NN+j]=(i==j);
 }
 for(int i=0;i<NN;i++){
  int k=i;for(int j=i+1;j<NN;j++)if(fabs(c[j][i])>fabs(c[k][i]))k=j;
  if(fabs(c[k][i])<1e-14){for(auto& row:me)fill(begin(row),end(row),0);goto prepared;}
  if(k!=i)for(int j=0;j<2*NN;j++)swap(c[i][j],c[k][j]);
  double d=1./c[i][i];for(int j=i;j<2*NN;j++)c[i][j]*=d;
  for(int k2=0;k2<NN;k2++)if(k2!=i){double d2=c[k2][i];for(int j=i;j<2*NN;j++)c[k2][j]-=d2*c[i][j];}
 }
 for(int i=0;i<NN;i++)for(int j=0;j<NS;j++){double z=WIT*c[i][NN+7+j];me[i][j]=isfinite(z)?llround(max(-32768.,min(32768.,z))):0;}
 prepared:
 for(int i=0;i<NN;i++){
  fill(begin(mm[i]),end(mm[i]),0);
  for(int k=0;k<NN;k++){I64 t=gm[i][k];for(int j=0;j<NS;j++)mm[i][j]+=t*me[k][j];}
 }
 for(int i=0;i<NS;i++)for(int j=i;j<NS;j++){
  I64 num=(me[7+i][j]+me[7+j][i])*(WIT*Gden);
  for(int k=0;k<NN;k++)num-=me[k][i]*mm[k][j];
  I64 val=divlo(I128(num)*SCALE,Qden)-(i==j?NS-1:0);
  LL[i][j]=LL[j][i]=val;
 }
}
struct NodeW{int n,mask,wt; I64 val;array<I64,NS>col;};
static unsigned int rankBits;
static unsigned long long epoch=0,skipN=0;
#include <numeric>
using U64=uint64_t;
extern "C" void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
using ll=long long;using S33=array<array<ll,29>,29>;
static S33 h33[2];static ll c0S[2],linS[2][33],prodS[2][33][33];
bool project33(const array<U,29>&A,int g){
 constexpr int n=29;int G[n][n],dim=n,lw=3500,info;double B[n*n],E[n],wk[3500];char j='V',u='U';int den=g?77:63,e=g?11:-9,o=g?-2:1,add=g?44:27;
 for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i+n*k]=G[i][k]=add*(i==k)+o+e*int(A[i]>>k&1);
 dsyev_(&j,&u,&dim,B,&dim,E,wk,&lw,&info);if(info){h33[g]={};}
 else{
  if(E[0]<-1e-6){ll x[n],t=0;for(int i=0;i<n;i++)x[i]=llround(B[i]*12000);for(int i=0;i<n;i++)for(int k=0;k<n;k++)t+=x[i]*x[k]*G[i][k];if(t<0)return false;}
  ll M[n][n],GM[n][n];
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){double z=0;for(int t=0;t<n;t++)z+=B[i+n*t]*B[k+n*t]/(E[t]>1e-5?E[t]:0.1);M[i][k]=llround(max(-32768.,min(32768.,WIT*den*z)));}
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){ll t=0;for(int v=0;v<n;v++)t+=G[i][v]*M[v][k];GM[i][k]=t;}
  for(int i=0;i<n;i++)for(int k=i;k<n;k++){I128 x=den*WIT*(M[i][k]+M[k][i]);for(int t=0;t<n;t++)x-=I128(M[t][i])*GM[t][k];h33[g][i][k]=h33[g][k][i]=divlo(x*SCALE,den*WIT*WIT)-(i==k?n-1:0);}
 }
 c0S[g]=0;for(int i=0;i<n;i++){ll sum=accumulate(h33[g][i].begin(),h33[g][i].end(),0LL);c0S[g]+=o*o*sum;linS[g][i]=2LL*o*e*sum+ll(e)*e*h33[g][i][i];for(int z=i+1;z<n;z++)prodS[g][i][z]=2LL*e*e*h33[g][i][z];}
 return true;
}
ll norm33(U w,int g){
 ll a=c0S[g];for(U x=w;x;x&=x-1){int i=countr_zero(x);a+=linS[g][i];for(U y=x&(x-1);y;y&=y-1)a+=prodS[g][i][countr_zero(y)];}
 return a;
}

static bool specReady,validOld;
bool sub35(const uint64_t G[35]){
 constexpr int n=35;int dim=n,lw=4200,info;double B[n*n],ev[n],wk[4200];char j='V',u='U';
 for(int side=0;side<2;side++){int add=side?44:27,e=side?11:-9,o=side?-2:1;
  for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i+k*n]=add*(i==k)+o+e*int(G[i]>>k&1);
  dsyev_(&j,&u,&dim,B,&dim,ev,wk,&lw,&info);if(info||ev[0]>=-1e-7)continue;
  ll h[n],sq=0,sm=0,ee=0;for(int i=0;i<n;i++){h[i]=llround(20000*B[i]);sq+=h[i]*h[i];sm+=h[i];}
  for(int i=0;i<n;i++)for(uint64_t v=G[i];v;v&=v-1)ee+=h[i]*h[countr_zero(v)];
  if(add*sq+o*sm*sm+e*ee<0)return false;
 }return true;
}

struct ExactSix {
 vector<array<U,6>> *out=nullptr;set<array<U,6>> unique;
 const array<U,29>&A;array<int,29>s{};array<array<int8_t,29>,2> targ{};U T[2]{},very[2]{},avail[2]{};vector<U>cand[2]; vector<U>sel;int cnt[2]{},node=0;array<int,7> del{};unsigned maxnode;
 uint64_t known[35]{};int8_t cap[29][29]{};int8_t occ[29][29]{};U Y=126,near=((1u<<15)-2);bool timed=false;
 ExactSix(const array<U,29>&g,int n,int m,unsigned lim):A(g),maxnode(lim){
  int ss=0;for(int i=0;i<12;i++)ss+=s[7+i]=negv[n][i];for(int i=0;i<10;i++)ss+=s[19+i]=2*((m>>i)&1)-1;
  cnt[0]=(12-ss)/4;cnt[1]=6-cnt[0];
  for(int i=0;i<29;i++){known[i]=g[i];for(int j=0;j<29;j++)cap[i][j]=2-int(g[i]>>j&1)-popcount(g[i]&g[j]);}
  for(int i=7;i<29;i++){int q=0;for(U w=A[i];w;w&=w-1)q+=s[countr_zero(w)];targ[s[i]>0][i]=(4+s[i]*q)/2; // bit 0 is positive add,1 negative add
   T[s[i]>0]|=1u<<i;
  }
  for(int i=1;i<=6;i++){int q=0;for(U w=A[i];w;w&=w-1)q+=s[countr_zero(w)];del[i]=-q/2;if(q%2)abort();targ[0][i]=max(0,del[i]);targ[1][i]=max(0,-del[i]);}
 }
 ll sCross[29]{},sBase=0,sRes=0;
 void setupCov(){for(int i=0;i<29;i++)for(int j=0;j<29;j++)sCross[i]+=s[j]*h33[0][i][j];ll sq=0;
 for(int i=0;i<29;i++){sBase+=sCross[i];sq+=s[i]*sCross[i];}sRes=46*SCALE-sq;}
 bool perword(U w,int sign){
 ll b=1764*SCALE-norm33(w,0);if(b<0||sRes<0)return false;ll ip=sBase;for(U p=w;p;p&=p-1)ip-=9*sCross[countr_zero(p)];
 ll x=sign*126*SCALE-ip;if(I128(x)*x>I128(sRes)*b||norm33(w,1)>3234*SCALE)return false;

  for(U x=w;x;x&=x-1){int i=countr_zero(x);for(U y=x&(x-1);y;y&=y-1)if(cap[i][countr_zero(y)]<1)return false;}
  for(int i=0;i<29;i++)if(popcount(w&A[i])+int(w>>i&1)>2)return false;
  return true;
 }
 bool finalOK(){
  if(++node>maxnode){timed=true;return true;}
  for(int i=0;i<35;i++)known[i]=(i<29?U64(A[i]):0);
  int dg[6];for(int u=0;u<6;u++){U w=sel[u];known[29+u]=w;for(U a=w;a;a&=a-1)known[countr_zero(a)]|=U64(1)<<(29+u);dg[u]=4-popcount(w&~Y)/2;}
  int P=cnt[0],N=cnt[1];int fm=1<<(P*N);for(int mask=0;mask<fm;mask++){
   bool ok=true;int d[6]{};for(int i=0;i<P;i++)for(int j=0;j<N;j++)if((mask>>(i*N+j))&1){d[i]++;d[P+j]++;}
   for(int i=0;i<6;i++)if(d[i]!=dg[i])ok=false;if(!ok)continue;
   for(int i=0;i<6;i++)known[29+i]=sel[i];
   for(int i=0;i<P;i++)for(int j=0;j<N;j++)if((mask>>(i*N+j))&1){known[29+i]|=U64(1)<<(29+P+j);known[29+P+j]|=U64(1)<<(29+i);}
   for(int i=0;i<35 && ok;i++)for(int j=0;j<i;j++)if(popcount(known[i]&known[j])+int(known[i]>>j&1)>2){ok=false;break;}
   if(!ok)continue;
   // Both proposed 018 fields have their entire support among these 35.
   for(int a:{-1,1}){
    U64 pos=0,neg=0;for(int i=0;i<35;i++){int u=i<29?s[i]:(i<29+P?2:-2),q=i<29?qword[i]:0,v=q+a*u;if(v==2)pos|=U64(1)<<i;if(v==-2)neg|=U64(1)<<i;}
    if(popcount(pos)!=9||popcount(neg)!=9)abort();
    for(int i=0;i<35;i++){int ty=((pos>>i)&1)-int((neg>>i)&1),np=popcount(known[i]&pos),nn=popcount(known[i]&neg);
     if(np-nn!=-4*ty || (ty==0&&np>3) || (ty>0&&np!=0) ||(ty<0&&nn!=0)){ok=false;break;}}
    if(!ok)break;
   }
   if(ok&&sub35(known)){if(!out)return true;array<U,6> ext;copy(sel.begin(),sel.end(),ext.begin());sort(ext.begin(),ext.begin()+P);sort(ext.begin()+P,ext.end());if(unique.insert(ext).second)out->push_back(ext);if(out->size()>200){timed=true;return true;}return false;}
  }return false;
 }
 bool match(int g,vector<int>const&pool,int rem){
  if(++node>maxnode){timed=true;return true;}
  if(rem==0){for(int k=0;k<29;k++)if(targ[g][k])return false;
   if(g==1)return finalOK();vector<int>list(cand[1].size());iota(list.begin(),list.end(),0);return match(1,list,cnt[1]);}
  U blocked=0;for(int j=0;j<29;j++){int d=targ[g][j];if(d>rem||d<0)return false;if(!d)blocked|=1u<<j;}
  vector<int> legal;array<int,29>count{};for(int ix:pool){U w=cand[g][ix];if(w&blocked)continue;bool ok=true;
   for(U x=w;x && ok;x&=x-1){int i=countr_zero(x);for(U y=x&(x-1);y;y&=y-1){int j=countr_zero(y);if(occ[i][j]>=cap[i][j]){ok=false;break;}}}
   if(!ok)continue;for(U a:sel)if(popcount(a&w)>2){ok=false;break;}if(!ok)continue;legal.push_back(ix);for(U x=w;x;x&=x-1)count[countr_zero(x)]++;
  }
  int j=-1;for(int i=1;i<29;i++)if(targ[g][i]){if(count[i]<targ[g][i])return false;if(j<0||count[i]-targ[g][i]<count[j]-targ[g][j])j=i;}
  if(j<0)return false;vector<char>omit(cand[g].size());for(int ix:legal){U w=cand[g][ix];if(!((w>>j)&1))continue;omit[ix]=1;
   for(U x=w;x;x&=x-1){int i=countr_zero(x);targ[g][i]--;for(U y=x&(x-1);y;y&=y-1)occ[i][countr_zero(y)]++;}
   sel.push_back(w);vector<int>next;for(int ix2:legal)if(!omit[ix2])next.push_back(ix2);
   if(match(g,next,rem-1))return true;
   sel.pop_back();for(U x=w;x;x&=x-1){int i=countr_zero(x);targ[g][i]++;for(U y=x&(x-1);y;y&=y-1)occ[i][countr_zero(y)]--;}
  }return false;
 }
 bool patterns(int i,int extras){
  if(i>=7){if(extras)return false;vector<int>list(cand[0].size());iota(list.begin(),list.end(),0);return match(0,list,cnt[0]);}
  int ma=min({extras,cnt[0]-targ[0][i],cnt[1]-targ[1][i]});for(int k=0;k<=ma;k++){
   targ[0][i]+=k;targ[1][i]+=k;if(patterns(i+1,extras-k))return true;targ[0][i]-=k;targ[1][i]-=k;
  }return false;
 }
 bool run(){
  if(!specReady){validOld=project33(A,0)&&project33(A,1);specReady=true;}if(!validOld)return false;setupCov();
  int ex[2];for(int g=0;g<2;g++){
   int d=0;for(int i=1;i<15;i++)d+=targ[g][i];ex[g]=2*cnt[g]-d;
   if(ex[g]<0)return false;
   U far=T[g]&~((1u<<15)-1);for(int i=1;i<15;i++)for(int j=i+1;j<15;j++){
    U pa=(1u<<i)|(1u<<j);if((pa&~(Y|T[g]))||!cap[i][j])continue; // excludes mate and named far positions
    for(U sub=far;;sub=(sub-1)&far){
     U w=pa|sub;int deg=0,qs=0;for(U x=w&~Y;x;x&=x-1){deg++;qs+=qword[countr_zero(x)];}
     if(qs==0&&!(deg%2)&&deg<=8&&4-deg/2<=cnt[1-g]&&perword(w,g?-1:1))cand[g].push_back(w);
     if(!sub)break;
    }
   }
  }
  if(ex[0]!=ex[1])return false;return patterns(1,ex[0]);
 }
};

 static array<U,29> XBOARD;static vector<int> feasibleCache;static vector<vector<I64>> midIP;
bool psdR(I64 R[12][12],int n){
 if(n<4)return true;const int off=max(n-6,0);n-=off;I128 top=1;I64 mc=1;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)mc=max(mc,(I64)llabs(R[i+off][j+off]));
 for(int i=1;i<=n;i++){I128 z=I128(mc)*i;if(top>((I128(1)<<121)/z))return true;top*=z;}
 I128 d[64]{};d[0]=1;
 for(unsigned m=1;m<(1u<<n);m++){int i=popcount(m)-1;for(unsigned p=m;p;p&=p-1){
  int j=countr_zero(p);auto c=I128(R[off+i][off+j])*d[m^(1u<<j)];if(popcount(m>>(j+1))&1)d[m]-=c;else d[m]+=c;}}
 return d[(1<<n)-1]>=0;
}
struct ExtSet{bool tested=false,complete=false;vector<array<U,6>> rows;};
static vector<ExtSet> Xsets;
bool graphJoin(const U uniq[],int n,const int X[],const int Y[],const NodeW&A,const NodeW&B,bool rank38){
 int sx[29]={},sy[29]={};for(int i=0;i<12;i++){sx[i+7]=negv[A.n][i];sy[i+7]=negv[B.n][i];}for(int i=0;i<10;i++){sx[i+19]=2*(A.mask>>i&1)-1;sy[i+19]=2*(B.mask>>i&1)-1;}
 U must[12]{},no[12]{},full=(1u<<n)-1,shared=0;vector<U>ds[12];for(int i=0;i<n;i++)if(X[i]&&Y[i])shared|=1u<<i;
 for(int a=0;a<n;a++){
  int nx=-4*X[a],ny=-4*Y[a];
  for(U k=uniq[a];k;k&=k-1){int i=countr_zero(k);nx-=sx[i];ny-=sy[i];}
  if((nx%2)||(ny%2))return false;nx/=2;ny/=2;
  U forbid=1u<<a;
  for(int b=0;b<n;b++)if(X[a]*X[b]>0||Y[a]*Y[b]>0||popcount(uniq[a]&uniq[b])>=2)forbid|=1u<<b;
  U avail=full&~forbid;
  for(U m=avail;;m=(m-1)&avail){
   int dx=0,dy=0;for(U t=m;t;t&=t-1){int b=countr_zero(t);dx+=X[b]/2;dy+=Y[b]/2;}
   if(dx==nx&&dy==ny&&(!(shared>>a&1)||popcount(shared)<2||(m&(shared^(1u<<a)))!=0)){bool ok=true;for(int i=0;i<29&&ok;i++){int h=popcount(uniq[a]&XBOARD[i])+int(uniq[a]>>i&1);for(U t=m;t;t&=t-1)h+=(uniq[countr_zero(t)]>>i)&1;if(h>2)ok=false;}if(ok)ds[a].push_back(m);}
   if(!m)break;
  }if(ds[a].empty())return false;
 }
 int count=0;U rows[12]{};
 auto solve=[&](auto&self,U take)->bool{
  if(++count>15000)return true;
  if(take==full){
   uint64_t G[41]{};int NN=29+n;for(int i=0;i<29;i++)G[i]=XBOARD[i];
   for(int i=0;i<n;i++){G[29+i]=uniq[i]|(uint64_t(rows[i])<<29);for(U t=uniq[i];t;t&=t-1)G[countr_zero(t)]|=uint64_t(1)<<(29+i);}
   int dim=NN,lw=6000,info;double M[41*41],ev[41],wk[6000];char j='V',u='U';
   for(int g=0;g<2;g++){int d=g?44:27,f=g?11:-9,o=g?-2:1;for(int i=0;i<NN;i++)for(int z=0;z<NN;z++)M[i+NN*z]=d*(i==z)+o+f*int(G[i]>>z&1);dsyev_(&j,&u,&dim,M,&dim,ev,wk,&lw,&info);
    if(!info&&ev[0]<-1e-6){ll h[41]{},sq=0,s=0,b=0;for(int i=0;i<NN;i++){h[i]=llround(20000*M[i]);sq+=h[i]*h[i];s+=h[i];}for(int i=0;i<NN;i++)for(uint64_t z=G[i];z;z&=z-1)b+=h[i]*h[countr_zero(z)];if(d*sq+o*s*s+f*b<0)return false;}
   }
   if(rank38&&NN>=38){int P[41][41];for(int i=0;i<NN;i++)for(int z=0;z<NN;z++)P[i][z]=(3*(i==z)+4-int(G[i]>>z&1))%7;int rk=0,det=1;
    for(int k=0;k<NN;k++){int t=k;while(t<NN&&!P[t][t])t++;if(t==NN){int a=-1,b=-1;for(int i=k;i<NN&&a<0;i++)for(int z=i+1;z<NN;z++)if(P[i][z]){a=i;b=z;break;}if(a<0)break;
      for(int i=k;i<NN;i++)P[a][i]=(P[a][i]+P[b][i])%7;for(int i=k;i<NN;i++)P[i][a]=(P[i][a]+P[i][b])%7;t=a;}
     if(t!=k){for(int i=k;i<NN;i++)swap(P[k][i],P[t][i]);for(int i=k;i<NN;i++)swap(P[i][k],P[i][t]);}
     int p=P[k][k],inv=1;while((inv*p)%7!=1)inv++;det=det*p%7;rk++;
     for(int i=k+1;i<NN;i++)for(int z=i;z<NN;z++)P[z][i]=P[i][z]=(P[i][z]+7-(P[i][k]*inv*P[k][z])%7)%7;
    }
    if(rk>38||(rk==38&&det!=1&&det!=2&&det!=4))return false;
   }return true;
  }
  int p=-1,c=INT_MAX;vector<U>best;
  for(U t=full^take;t;t&=t-1){int a=countr_zero(t);vector<U>v;
   for(U w:ds[a]){bool ok=true;for(U z=take;z;z&=z-1){int b=countr_zero(z);
     if(((rows[b]>>a)&1)!=((w>>b)&1)||popcount(uniq[a]&uniq[b])+popcount(w&rows[b])+int(w>>b&1)>2){ok=false;break;}}
    if(ok)v.push_back(w);}
   if(v.empty())return false;if((int)v.size()<c){best=v;c=v.size();p=a;}
  }
  for(U w:best){rows[p]=w;if(self(self,take|(1u<<p)))return true;}return false;
 };return solve(solve,0);
}

bool joinSets(const array<U,6>&x,int a,const array<U,6>&y,int b,int ip,int red,const NodeW&A,const NodeW&B){
 const U parents=(1u<<15)-2;
 int common=0,prod=0;int X[12]={},Y[12]={};for(int i=0;i<6;i++)X[i]=i<a?2:-2;U uniq[12];copy(x.begin(),x.end(),uniq);int n=6;
 for(int j=0;j<6;j++){
  int same=-1;for(int i=0;i<6;i++)if((x[i]&parents)==(y[j]&parents)){same=i;break;}
  if(same>=0){if(x[same]!=y[j])return false;Y[same]=j<b?2:-2;common++;prod+=(same<a)==(j<b)?1:-1;}
  else {Y[n]=j<b?2:-2;uniq[n++]=y[j];}
 }
 int h=abs(ip+4*prod);if((h==2&&common)||(h==6&&(common!=abs(prod)||common>2||common<1)))return false;if(common==2){int sr=0;for(int i=0;i<n;i++)if(X[i]&&Y[i])sr+=X[i];if(sr)return false;}if(h!=2&&h!=6&&(!red||h!=14))return false;
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(popcount(uniq[i]&uniq[j])>2)return false;
 int8_t seen[29][29]{};for(int k=0;k<n;k++){U w=uniq[k];for(U p=w;p;p&=p-1){int i=countr_zero(p);for(U q=p&(p-1);q;q&=q-1){int j=countr_zero(q);if(++seen[i][j]+popcount(XBOARD[i]&XBOARD[j])+int(XBOARD[i]>>j&1)>2)return false;}}}
 return graphJoin(uniq,n,X,Y,A,B,false);
}
bool mergeChoice(const vector<int>&vs,const vector<NodeW>&ds,bool red){
 vector<int>order;vector<int> cnt(ds.size());for(int v:vs){
  if(!Xsets[v].tested){Xsets[v].tested=true;ExactSix t(XBOARD,ds[v].n,ds[v].mask,180000);t.out=&Xsets[v].rows;
   t.run();Xsets[v].complete=!t.timed;}
  if(Xsets[v].complete){if(Xsets[v].rows.empty())return false;order.push_back(v);}
  int ss=0;for(int q:negv[ds[v].n])ss+=q;ss+=2*popcount(unsigned(ds[v].mask))-10;cnt[v]=(12-ss)/4;
 }
 sort(order.begin(),order.end(),[&](int a,int b){return Xsets[a].rows.size()<Xsets[b].rows.size();});
 vector<const array<U,6>*> chosen;int count=0;
 auto f=[&](auto&self,int n)->bool{if(n==int(order.size()))return true;
  int a=order[n];for(const auto&x:Xsets[a].rows){if(++count>100000)return true;bool ok=true;
   for(int i=0;i<n&&ok;i++){int b=order[i];int ip=10-2*popcount(unsigned(ds[a].mask^ds[b].mask));
    for(int k=0;k<NC;k++)ip+=negv[ds[a].n][k]*negv[ds[b].n][k];ok=joinSets(x,cnt[a],*chosen[i],cnt[b],ip,red,ds[a],ds[b]);}
   if(ok){chosen.push_back(&x);if(self(self,n+1))return true;chosen.pop_back();}
  }return false;
 };return f(f,0);
}

bool genuineGram(vector<int> K,const vector<NodeW>&D){
 int n=K.size();if(n>11)return true;
 for(int v:K){if(feasibleCache[v]<0){ExactSix test(XBOARD,D[v].n,D[v].mask,24000);feasibleCache[v]=test.run();}if(!feasibleCache[v])return false;}
 for(int v:K)if(D[v].wt>1)return true;
 I64 R0[12][12]={};
 vector<I64> V[12][12];
 for(int i=0;i<n;i++){R0[i][i]=46*SCALE-D[K[i]].val;for(int j=0;j<i;j++){auto&r=V[i][j];for(int h:{-6,-2,2,6}){I64 u=h*SCALE-midIP[K[i]][K[j]];if(I128(u)*u<=I128(R0[i][i])*R0[j][j])r.push_back(u);}if(r.empty())return false;}}
 int steps=0;
 auto search=[&](auto& self,int i,int j)->bool{
   if(i==n)return true;if(++steps>18000)return true; // a cutoff admits the family
   if(i==j)return psdR(R0,i+1)&&self(self,i+1,0);
   for(auto v:V[i][j]){
    R0[i][j]=R0[j][i]=v;
    bool ok=true;
    for(int k=0;k<j;k++){
     I64 a=R0[i][i],b=R0[j][j],c=R0[k][k],x=R0[i][j],y=R0[i][k],z=R0[j][k];if(max({a,b,c})>1000000000000LL)continue;
     if(I128(a)*b*c+I128(2)*x*y*z-I128(a)*z*z-I128(b)*y*y-I128(c)*x*x<0){ok=false;break;}
    }
    if(ok&&self(self,i,j+1))return true;
   }return false;
 };return search(search,1,0)&&mergeChoice(K,D,false);
}

bool weightedClique(vector<vector<uint64_t>>&nb,const vector<NodeW>&ds,int threshold){
 const int n=ds.size(),bl=(n+63)/64;
 vector<uint64_t>P(bl,~0ULL);if(n%64)P.back()=(1ULL<<(n%64))-1;
 // Greedy independent coloring of the current graph. An upper bound on clique weight is the sum of the per-color maximum weights.
 vector<int> chosen;
 std::function<bool(vector<uint64_t>,int)> rec=[&](vector<uint64_t> cand,int used)->bool {
  if(used>=threshold)return genuineGram(chosen,ds);
  vector<int> order,bound;int sum=0;auto todo=cand;
  for(;;){
   bool any=false;for(auto w:todo)if(w){any=true;break;}if(!any)break;
   auto next=todo;int wt=0;
   for(int ib=0;ib<bl;ib++)while(next[ib]){
    int v=ib*64+countr_zero(next[ib]);uint64_t m=1ULL<<(v%64);
    next[ib]&=~m;todo[ib]&=~m;order.push_back(v);
    wt=max(wt,ds[v].wt);bound.push_back(sum+wt);
    for(int h=ib;h<bl;h++)next[h]&=~nb[v][h];
   }
   sum+=wt;
  }
  for(int q=int(order.size())-1;q>=0;q--){
   if(used+bound[q]<threshold)return false;
   int v=order[q];chosen.push_back(v);if(used+ds[v].wt>=threshold){bool ok=genuineGram(chosen,ds);chosen.pop_back();if(ok)return true;cand[v/64]&=~(1ULL<<(v%64));continue;}
   vector<uint64_t> more(bl);bool any=false;
   for(int h=0;h<bl;h++){more[h]=cand[h]&nb[v][h];any|=more[h]!=0;}
   if(any&&rec(std::move(more),used+ds[v].wt))return true;chosen.pop_back();
   cand[v/64]&=~(1ULL<<(v%64));
  }
  return false;
 };
 return rec(P,0);
}
// Necessary discrete support outside the 29 fixed vertices. Unknown timeout is kept.
bool sideOK(const array<U,29>&A, const array<int,29>&s,int target,int extCount,int* req){
 vector<int> js;for(int i=7;i<29;i++)if(s[i]==-target)js.push_back(i);
 int cap[29][29]{};
 for(auto i:js){if(req[i]>extCount||req[i]<0)return false;for(auto j:js)if(i!=j){
  cap[i][j]=2-int(A[i]>>j&1)-popcount(A[i]&A[j]);if(req[i]+req[j]>extCount+cap[i][j])return false;
 }}
 array<int,29> score={};for(auto i:js){score[i]=req[i]*(2*extCount-req[i])*45;for(auto z:js)score[i]-=cap[i][z]*req[z];}
 stable_sort(js.begin(),js.end(),[&](int i,int j){return score[i]>score[j];});
 int remP[30]{},remN[30]{},dval[6]{},ct[6]{},pick[29]{};
 for(int k=int(js.size())-1;k>=0;k--){int j=js[k];remP[k]=remP[k+1]+(qword[j]>0&&req[j]);remN[k]=remN[k+1]+(qword[j]<0&&req[j]);}
 int budget=0;auto dfs=[&](auto&self,int k)->bool{
  if(++budget>2200)return true;
  for(int j=0;j<extCount;j++)if(dval[j]>remN[k]||-dval[j]>remP[k]||ct[j]>8)return false;
  if(k==(int)js.size()){
   for(int j=0;j<extCount;j++)if(dval[j]||ct[j]%2||4-ct[j]/2>6-extCount)return false;
   return true;
  }
  int i=js[k];U opts=1u<<extCount;U equal[6]={};for(int a=0;a<extCount;a++)for(int b=0;b<a;b++){
   bool match=true;for(int h=0;h<k;h++)if(((pick[js[h]]>>a)^(pick[js[h]]>>b))&1){match=false;break;}if(match)equal[a]|=1u<<b;
  }
  for(U v=0;v<opts;v++)if(popcount(v)==req[i]){
   bool ok=true;
   for(U q=v;q;q&=q-1)if(equal[countr_zero(q)]&~v){ok=false;break;}if(!ok)continue;
   for(int h=0;h<k;h++)if(popcount(v&(U)pick[js[h]])>cap[i][js[h]]){ok=false;break;}
   if(!ok)continue;pick[i]=v;
   for(U p=v;p;p&=p-1){int j=countr_zero(p);dval[j]+=qword[i];ct[j]++;}
   if(self(self,k+1))return true;
   for(U p=v;p;p&=p-1){int j=countr_zero(p);dval[j]-=qword[i];ct[j]--;}
  }return false;
 };return dfs(dfs,0);
}
bool sixOK(const array<U,29>&A,int ni,int pm){
 array<int,29>s={};int ss=0;for(int i=0;i<12;i++)ss+=s[7+i]=negv[ni][i];for(int j=0;j<10;j++)ss+=s[19+j]=2*((pm>>j)&1)-1;
 int plus=(12-ss)/4;if((12-ss)%4||plus<0||plus>6)return false;int cd[29]{};
 for(int i=7;i<29;i++){int t=0;for(U m=A[i];m;m&=m-1)t+=s[countr_zero(m)];int a=4+s[i]*t;if(a<0||a%2)return false;cd[i]=a/2;}
 return sideOK(A,s,1,plus,cd)&&sideOK(A,s,-1,6-plus,cd);
}

int restrictboard(const array<U,29>& board){
 ++epoch;if(epoch<=skipN)return -1;
 lower(board);static I64 pv[1024][NS],qp[1024],cross[1024];
 for(int j=0;j<NS;j++){pv[0][j]=0;for(int i=0;i<NP;i++)pv[0][j]-=LL[NC+i][j];}
 qp[0]=0;for(int j=NC;j<NS;j++)qp[0]-=pv[0][j];
 for(int m=1;m<1024;m++){int b=countr_zero((U)m),pr=m&(m-1);
  for(int j=0;j<NS;j++)pv[m][j]=pv[pr][j]+2*LL[NC+b][j];
  qp[m]=qp[pr]+4*(pv[pr][NC+b]+LL[NC+b][NC+b]);
 }
 vector<NodeW> ds;
 for(int n=0;n<(int)negv.size();n++){
  const auto& w=negv[n];I64 v[NS]={};
  int np=0;for(int i=0;i<NC;i++){np+=(w[i]==1);for(int j=0;j<NS;j++)v[j]+=w[i]*LL[i][j];}
  I64 qn=0;for(int i=0;i<NC;i++)qn+=w[i]*v[i];
  cross[0]=0;for(int i=NC;i<NS;i++)cross[0]-=v[i];
  for(int m=1;m<1024;m++)cross[m]=cross[m&(m-1)]+2*v[NC+countr_zero((U)m)];
  for(int m:posby[np-1]){I64 q=qn+qp[m]+2*cross[m];if(q>46*SCALE||!sixOK(board,n,m))continue;
   int wt=(q<=6*SCALE?22:min<I64>(22,(40*SCALE)/(q-6*SCALE)));wt=1;if(wt<1)abort();
   NodeW z{n,m,wt,q,{}};for(int j=0;j<NS;j++)z.col[j]=v[j]+pv[m][j];ds.push_back(z);maxMultiplicity=max(maxMultiplicity,wt);
  }
 }
 maxCan=max(maxCan,int(ds.size()));
 int n=ds.size(),bl=(n+63)/64;midIP.assign(n,vector<I64>(n));XBOARD=board;specReady=false;feasibleCache.assign(n,-1);Xsets.assign(n,{});vector<vector<uint64_t>>nb(n,vector<uint64_t>(bl));
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){
  auto &x=ds[i],&y=ds[j];I64 ip=0;
  for(int t=0;t<NC;t++)ip+=negv[y.n][t]*x.col[t];
  for(int t=0;t<NP;t++)ip+=((y.mask>>t&1)?1:-1)*x.col[NC+t];
  int raw=10-2*popcount(unsigned(x.mask^y.mask));for(int u=0;u<NC;u++)raw+=negv[x.n][u]*negv[y.n][u];if(abs(raw)!=2)continue;midIP[i][j]=midIP[j][i]=ip;I64 aa=llabs(ip);I64 d=min(llabs(ip-raw*SCALE),llabs(aa-6*SCALE));
  if(I128(d)*d<=I128(46*SCALE-x.val)*(46*SCALE-y.val)){nb[i][j/64]|=1ULL<<(j%64);nb[j][i/64]|=1ULL<<(i%64);}
 }
 if(weightedClique(nb,ds,ncap+1)){numBad++;if(numBad<=4){fprintf(stderr,"Unclosed cap=%d root=%d,%d ord=%llu n=%d masks",ncap,BA,BB,epoch,n);for(auto v:cloud)fprintf(stderr," %u",v);fputc('\n',stderr);}return 1;}
 return 0;
}

void walk(int step,U once,U all){
 if(lim&&tot>=lim)return;nodes++;
 if(step==8){
  if(all!=1023)return;leaf++;array<U,29>g=gr;
  for(int i=0;i<8;i++){U m=cloud[i];while(m){int s=countr_zero(m);m&=m-1;edge(g,7+i,19+s);}}
  if(!ok(g)||!canon())return;
  restrictboard(g);tot++;if(verbose){printf("%d %d",BA,BB);for(auto m:cloud)printf(" %u",m);puts("");}
  return;
 }
 int t=ord[step];const int left=8-step;
 for(U v:opts[t]){
  if(v&all)continue;
  bool good=true;
  for(int j=0;j<step;j++){int z=ord[j];if(popcount(cloud[z]&v)>(t>=6&&z>=6?0:1)){good=false;break;}}
  if(!good)continue;
  U used=once|all|v;
  if(((used>>1)&(~used)&((1<<1)|(1<<3)|(1<<5)|(1<<7))))continue;
  U ff=all|(v&once),oo=(once^v)&~ff;
  if(left==2&&(ff|oo)!=1023)continue;
  if(left==1&&ff!=1023)continue;
  cloud[t]=v;walk(step+1,oo,ff);
 }
}
void gen(int a,int b){
 BA=a;BB=b;initperms(a,b);buildwords(a,b);epoch=numBad=0;maxCan=maxMultiplicity=0;gr.fill(0);fill(begin(cloud),end(cloud),0);
 for(int i=1;i<=14;i++)edge(gr,0,i);
 for(int i=0;i<6;i++)edge(gr,1+i,7+i);edge(gr,13,14);edge(gr,15,16);
 int ls[][2]={{1,2},{3,4},{5,7+a},{6,7+b}};
 for(int z=0;z<4;z++)for(int w:ls[z])edge(gr,15+z,w);
 for(int s=0;s<10;s++)for(int v:pa[s])edge(gr,19+s,15+v);
 if(!ok(gr))return;
 for(int t=0;t<8;t++){auto&v=opts[t];v.clear();
  for(U m=0;m<1024;m++)if(popcount(m)==2+(t==a||t==b||t>=6)){
   if(m&(m>>1)&((1u<<1)|(1u<<3)|(1u<<5)|(1u<<7)))continue;
   auto g=gr;for(int i=0;i<10;i++)if(m>>i&1)edge(g,7+t,19+i);
   if(ok(g))v.push_back(m);
  }
 }
 for(int i=0;i<8;i++)ord[i]=i;
 stable_sort(ord,ord+8,[](auto i,auto j){return opts[i].size()<opts[j].size();});
 auto u=std::chrono::steady_clock::now();tot=nodes=leaf=0;walk(0,0,0);
 fprintf(stderr,"cap=%d, unresolved=%llu, maxSignatures=%d, maxMultiplicity=%d\\n",ncap,numBad,maxCan,maxMultiplicity);
 fprintf(stderr,"case %d %d  nodes=%llu leaves=%llu verified=%llu  sec=%.2f\n",a,b,nodes,leaf,tot,chrono::duration<double>(chrono::steady_clock::now()-u).count());
}
int main(int argc,char**argv){int a=atoi(argv[1]),b=atoi(argv[2]);lim=argc>3?strtoull(argv[3],0,10):0;verbose=false;ncap=argc>4?atoi(argv[4]):11;skipN=argc>5?strtoull(argv[5],0,10):0;
 if(a>=0)gen(a,b);else for(int aa=0;aa<6;aa++)for(int bb=0;bb<6;bb++)if(aa!=bb&&aa!=4&&bb!=5)gen(aa,bb);
}

