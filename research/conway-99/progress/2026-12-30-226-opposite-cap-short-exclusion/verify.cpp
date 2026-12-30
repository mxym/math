#include <cstdio>
#include <cstring>
#include <map>
#include <tuple>
#include <cmath>
#include <cstdint>
#include <cassert>
#include <vector>
#include <array>
#include <algorithm>
#include <sstream>
#include <string>
#include <iostream>
#include <set>
using namespace std;
using M=uint16_t;
int bc(M m){return __builtin_popcount(m);}
struct Deck{M x,y,hx,hy;};
struct Mat{int p[12];};
// Five blind-X pairs; the four incidences to the zero cap leave one vertex omitted.
struct FC{uint64_t e;int omit;};
int bitid(int a,int b){if(b<a)swap(a,b);assert(2<=a&&a<b&&b<12);return (b-2)*(b-3)/2+a-2;}
struct Link{
 M g[12];
 vector<Mat> mats;
 void rec(int used,Mat& a){
  if(used==4095){mats.push_back(a);return;}
  int i=__builtin_ctz(4095^used);
  for(int j=i+1;j<12;j++) if(!(used>>j&1) && !(g[i]&g[j])){
   a.p[i]=j;a.p[j]=i;rec(used|(1<<i)|(1<<j),a);}
 }
 void init(){Mat a{};a.p[0]=a.p[1]=-1;rec(3,a);}
 bool ok(M mine,M other,int z,M &dead){
  if(bc(g[z]&other)!=1||bc(g[1-z]&other)!=0)return false;
  dead=0;
  for(int i=2;i<12;i++)if(mine>>i&1){
   int k=bc(g[i]&other);
   if(k==0)dead|=1<<i;
   else if(k!=1)return false;
  }
  return bc(dead)==0||bc(dead)==2;
 }
 vector<FC> iso(M n,M oth,const Mat& mat)const{
  int Z[5],z=0;for(int a=2;a<12;a++)if(!(n>>a&1))Z[z++]=a;assert(z==5);
  vector<pair<int,int>> edges;
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
   int a=Z[i],b=Z[j];if(mat.p[a]!=b && !(g[a]&g[b]))edges.push_back({i,j});}
  vector<FC>ans;int e=edges.size();if(e<5)return ans;
  int tar[5];for(int i=0;i<5;i++)tar[i]=5-(n>>mat.p[Z[i]]&1)-bc(g[Z[i]]&oth);
  for(int a=0;a<e;a++)for(int b=a+1;b<e;b++)for(int c=b+1;c<e;c++)
   for(int d=c+1;d<e;d++)for(int f=d+1;f<e;f++){
    int v[5]={},zero=0,miss=-1;uint64_t m=0;for(int h:{a,b,c,d,f}){
      auto [i,j]=edges[h];v[i]++;v[j]++;m|=1ULL<<bitid(Z[i],Z[j]);}
    for(int i=0;i<5;i++){int w=tar[i]-v[i];if(w==0){zero++;miss=Z[i];}else if(w!=1){zero=99;break;}}
    if(zero==1)ans.push_back({m,miss});}
  return ans;
 }
 bool matok(int i,M n,M dead){
  for(int j=2;j<12;j++)if(n>>j&1)
    if(bool(n>>mats[i].p[j]&1)!=bool(dead>>j&1))return false;
  return true;
 }
};
#include <fstream>
#include <map>
// Contains actual permutations of the 24 labeled near tips. Cap exchange interchanges mother labels.
struct AM{int t,z,pt[2][12];M mask[2][4096];vector<int> mi[2];};
struct Orb{
 vector<AM>A;
 Orb(int shape,const Link&X,const Link&Y){
  std::ifstream f("autos");int id,n;while(f>>id>>n){for(int k=0;k<n;k++){int t,z,p[2][12];f>>t>>z;for(int i=0;i<24;i++)f>>p[i/12][i%12];if(shape!=id)continue;
   A.emplace_back();auto&g=A.back();g.t=t;g.z=z;
   for(int side=0;side<2;side++){
    for(int i=0;i<12;i++)g.pt[side][i]=p[side][i];g.mask[side][0]=0;
    for(int i=1;i<4096;i++)g.mask[side][i]=g.mask[side][i&(i-1)]|1<<p[side][__builtin_ctz(i)];
    auto &l=(side==0?X:Y).mats,&to=((side^t)==0?X:Y).mats;
    auto key=[](const Mat&m){uint64_t h=0;for(int i=2;i<12;i++)h=h*16+m.p[i];return h;};
    std::map<uint64_t,int> m;for(int i=0;i<(int)to.size();i++)m[key(to[i])]=i;
    for(const Mat&b:l){Mat c;for(int i=2;i<12;i++)c.p[p[side][i]]=p[side][b.p[i]];g.mi[side].push_back(m.at(key(c)));}
   }
  }if(shape==id)break;}assert(!A.empty());
 }
 bool repr(Deck b,Deck d,int i,int j){
  const int base[]={b.x,b.y,d.x,d.y,i,j};
  for(const auto&g:A){
   int a[6];const Deck e[2]={b,d};
   for(int k=0;k<2;k++){a[2*(g.z^k)+g.t]=g.mask[0][e[k].x];a[2*(g.z^k)+(g.t^1)]=g.mask[1][e[k].y];}
   a[4+g.t]=g.mi[0][i];a[4+(g.t^1)]=g.mi[1][j];
   if(lexicographical_compare(a,a+6,base,base+6))return false;
  }return true;
 }
};

using U=uint32_t;
int pc(U m){return __builtin_popcount(m);}
int take(U&m){int i=__builtin_ctz(m);m&=m-1;return i;}
const int H=24,K=25,P=26,Q=27;
U B(int i){return 1u<<i;}
struct Core{
 U n[28]{};
 U high[3], low[3];int nv[3]; // external 10,10,51 h/k label sets built separately
 vector<U> left[3],right[3];vector<vector<U>> opt[3]; 
 Core(const Link &X,const Link&Y,const Mat&xm,const Mat&ym){
  auto edge=[&](int i,int j){n[i]|=B(j);n[j]|=B(i);};
  for(int i=0;i<12;i++){edge(H,i);edge(K,12+i);
   if(i<2){edge(i,P+i);edge(i+12,P+i);}
   else{if(i<xm.p[i])edge(i,xm.p[i]);if(i<ym.p[i])edge(12+i,12+ym.p[i]);}
   for(int j=0;j<12;j++)if(X.g[i]>>j&1)edge(i,12+j);}
  for(int x:{H,K})for(int p:{P,Q})edge(x,p);
 }
};
#include <unordered_map>


struct RT{
 using UU=uint32_t;UU G[30],A,Bb,R,Ppos,L,BL,m;
 int heights[30],deg[30]; static long long tot,p0,k0,b0,fin;
 bool run(Core&C,Deck aa,Deck dd,U l,U y,U ll,U yy){
  tot++;for(int i=0;i<28;i++)G[i]=C.n[i];G[28]=l|(y<<12);G[29]=ll|(yy<<12);
  for(int i:{28,29})for(U w=G[i];w;)G[take(w)]|=B(i);
  for(int i=0;i<30;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])+bool(G[i]&B(j))>2)return false;p0++;
  U n=B(Q)|aa.x|(U(aa.y)<<12)|B(28)|B(29),n1=B(P)|dd.x|(U(dd.y)<<12)|B(28)|B(29);
  A=n&~n1;Bb=n1&~n;R=n&n1;L=3u|(3u<<12);Ppos=B(H)|B(K);
  auto c=[](int x){return x*(x-1)/2;};m=0;BL=0;
  for(U z=R;z;){int i=take(z);int a=pc(G[i]&A),b=pc(G[i]&Bb);if(a!=b||a>1)return false;if(a==0)BL|=B(i);else if(!(B(i)&L))m|=B(i);}
  if(pc(BL)!=8||pc(m)!=1)return false;int hdef=0,bdef=0;
  for(int i=0;i<30;i++){U v=B(i);int a=pc(G[i]&A),bb=pc(G[i]&Bb);int u=pc(G[i]&R),p=pc(G[i]&Ppos);int k;
   if(v&A){if(a!=0||bb>4)return false;k=0;}else if(v&Bb){if(a>4||bb)return false;k=4;}
   else if(v&Ppos){if(a!=bb)return false;k=a;hdef+=c(k-2);}
   else if(v&R){if(a!=bb)return false;k=a;hdef+=c(k);}
   else{k=4+p-u;if(k<0||k<a||k<bb)return false;hdef+=c(k-1);bdef+=c(pc(G[i]&BL)-1);}
   heights[i]=k;deg[i]=pc(G[i]&BL);
  }
  if(hdef>2)return false;k0++;if(bdef>9)return false;b0++;fin++;return true;
 }
};long long RT::tot=0,RT::p0=0,RT::k0=0,RT::b0=0,RT::fin=0;

// Real Gram of trial projected far vectors. Every exclusion is an integer negative square, not a floating pivot decision.
struct AllReal{
 using I=int64_t;using T=uint64_t;static constexpr int n=28,sc=512;static inline AllReal*active=nullptr;
 static inline uint64_t solo=0,joint=0,rows=0,leaves=0,live=0,partial=0;
 int ix[30],labs[n],G[n][n];I J[n][n]{},Q[n][n]{},rs[n]{},base=0,L[14][14]{};
 bool row[7][128]{},col[7][128]{};std::unordered_map<T,I> cache;
 AllReal(RT&s){int t=0;for(int i=0;i<30;i++)if(i!=24&&i!=25){ix[i]=t;labs[t++]=i;}
  double Z[n][2*n]{};
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){G[i][j]=27*(i==j)+1-9*int(s.G[labs[i]]>>labs[j]&1);Z[i][j]=G[i][j]+(i==j?.02:0);Z[i][n+j]=i==j;}
  bool ok=true;for(int i=0;i<n;i++){double m=Z[i][i];if(m<0.001||!std::isfinite(m)){ok=false;break;}for(int j=i;j<2*n;j++)Z[i][j]/=m;
    for(int k=0;k<n;k++)if(i!=k){double c=Z[k][i];for(int j=i+1;j<2*n;j++)Z[k][j]-=c*Z[i][j];}}
  if(ok)for(int i=0;i<n;i++)for(int j=0;j<=i;j++){double x=(Z[i][n+j]+Z[j][n+i])*sc/2;if(!std::isfinite(x)||abs(x)>50000)x=0;J[i][j]=J[j][i]=llround(x);}
  I E[n][n]{};for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++)E[i][j]+=J[i][k]*G[k][j];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){I &u=Q[i][j];u=2*sc*J[i][j];for(int k=0;k<n;k++)u-=E[i][k]*J[k][j];rs[i]+=u;base+=u;}
 }
 I coeff(U a,U b){T key=T(min(a,b))<<32|max(a,b);auto it=cache.find(key);if(it!=cache.end())return it->second;
  I v=base;for(U u=a;u;){int i=ix[take(u)];v-=9*rs[i];for(U w=b;w;)v+=81*Q[i][ix[take(w)]];}for(U u=b;u;)v-=9*rs[ix[take(u)]];
  return cache[key]=sc*I(sc)*(a==b?28:1)-v; // in applications distinct sites have distinct footprints (both root labels would coincide otherwise)
 }
 static bool neg(const I t[14][14],const int*list,int k){
  double m[14][14]{},d[14]{};
  for(int i=0;i<k;i++){for(int j=0;j<i;j++){double a=t[list[i]][list[j]];for(int c=0;c<j;c++)a-=m[i][c]*m[j][c]*d[c];m[i][j]=a/d[j];}
   double a=t[list[i]][list[i]];for(int c=0;c<i;c++)a-=m[i][c]*m[i][c]*d[c];m[i][i]=1;d[i]=a;
   if(a<.00001){if(a>=-.00001||!std::isfinite(a))return false;
    double x[14]{};x[i]=1;double ma=1;for(int j=i-1;j>=0;j--){for(int q=j+1;q<=i;q++)x[j]-=x[q]*m[q][j];ma=max(ma,abs(x[j]));}if(!std::isfinite(ma))return false;
    I y[14];for(int j=0;j<=i;j++){if(!std::isfinite(x[j]))return false;y[j]=llround(50000*(x[j]/ma));}__int128 v=0;for(int j=0;j<=i;j++)for(int h=0;h<=i;h++)v+=(__int128)y[j]*t[list[j]][list[h]]*y[h];return v<0;
   }
  }return false;
 }
 bool single(const array<U,7>&f){for(int i=0;i<7;i++)for(int j=0;j<=i;j++)L[i][j]=L[j][i]=coeff(f[i],f[j]);int ix[]={0,1,2,3,4,5,6};if(neg(L,ix,7)){solo++;return false;}return true;}
 bool setup(const array<U,7>&a,const array<U,7>&b,const int*na,const int*nb){
  U f[14];copy(a.begin(),a.end(),f);copy(b.begin(),b.end(),f+7);for(int i=0;i<14;i++)for(int j=0;j<=i;j++)L[i][j]=L[j][i]=coeff(f[i],f[j]);
  for(int h=0;h<2;h++){int ix[8];for(int j=0;j<7;j++)ix[j]=7*(1-h)+j;
   for(int i=0;i<7;i++){ix[7]=7*h+i;auto arr=h?col[i]:row[i];int need=h?nb[i]:na[i];bool any=false;for(int m=0;m<128;m++){
     if(__builtin_popcount(m)!=need){arr[m]=false;continue;}
     for(int j=0;j<7;j++)if(m>>j&1){L[ix[j]][ix[7]]-=9*sc*sc;L[ix[7]][ix[j]]-=9*sc*sc;}
     arr[m]=!neg(L,ix,8);any|=arr[m];for(int j=0;j<7;j++)if(m>>j&1){L[ix[j]][ix[7]]+=9*sc*sc;L[ix[7]][ix[j]]+=9*sc*sc;}
   }if(!any){joint++;return false;}}}return true;
 }
 bool evaluate(const T*g,T active,bool leaf){
  I M[14][14];memcpy(M,L,sizeof M);int ix[14],n=0;
  for(int i=0;i<7;i++)if(!(active>>(30+i)&1)){int v=(g[30+i]>>37)&127;if(!row[i][v]){rows++;return false;}ix[n++]=i;}
  for(int j=0;j<7;j++){if(leaf&&!col[j][(g[37+j]>>30)&127]){rows++;return false;}ix[n++]=7+j;}
  for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(g[30+i]>>(37+j)&1){M[i][7+j]-=9*sc*sc;M[7+j][i]-=9*sc*sc;}
  if(neg(M,ix,n)){if(leaf)leaves++;else partial++;return false;}if(leaf)live++;return true;
 }
};

struct Met{
 using T=uint64_t;using I=int64_t;static constexpr int n=42,sc=1024;
 int ix[44],jref[n],G[n][n];I Q[n][n]{},sums[n]{},base=0;
 bool dead=false,qgood=false;
 Met(const T*g){
  int k=0;for(int i=0;i<44;i++)if(i!=24&&i!=25){jref[k]=i;ix[i]=k++;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=27*(i==j)+1-9*int(g[jref[i]]>>jref[j]&1);
  double L[n][n]{},d[n]{};
  for(int i=0;i<n;i++){
   for(int j=0;j<i;j++){double v=G[i][j];for(int t=0;t<j;t++)v-=L[i][t]*L[j][t]*d[t];L[i][j]=v/d[j];}
   double v=G[i][i];for(int t=0;t<i;t++)v-=L[i][t]*L[i][t]*d[t];d[i]=v;L[i][i]=1;
   if(v<1e-8){
    if(v>=-1e-8)return;double x[n]{};x[i]=1;double hi=1;for(int j=i-1;j>=0;j--){for(int t=j+1;t<=i;t++)x[j]-=L[t][j]*x[t];hi=max(hi,abs(x[j]));}
    if(!std::isfinite(hi))return;
    I y[n],wt=0;for(int j=0;j<n;j++){if(!std::isfinite(x[j]))return;y[j]=llround(100000*(x[j]/hi));}
    for(int j=0;j<n;j++)for(int t=0;t<n;t++)wt+=y[j]*G[j][t]*y[t];
    if(wt<0)dead=true;return;
   }
  }
  double R[n][n]{}; // inverse unit lower, invert diagonal after
  for(int j=0;j<n;j++){R[j][j]=1;for(int i=j+1;i<n;i++){for(int t=j;t<i;t++)R[i][j]-=L[i][t]*R[t][j];}}
  I J[n][n],E[n][n];for(int i=0;i<n;i++)for(int j=0;j<=i;j++){double v=0;for(int t=i;t<n;t++)v+=R[t][i]*R[t][j]/d[t];
   if(!std::isfinite(v)||abs(sc*v)>10000)return;J[i][j]=J[j][i]=llround(sc*v);}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){I v=0;for(int t=0;t<n;t++)v+=J[i][t]*G[t][j];E[i][j]=v;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){I v=2*sc*J[i][j];for(int t=0;t<n;t++)v-=E[i][t]*J[t][j];Q[i][j]=v;sums[i]+=v;base+=v;}
  qgood=true;
 }
 bool col(T m)const{
  if(!qgood)return true;I v=base;
  while(m){int i=ix[__builtin_ctzll(m)];m&=m-1;v+=81*Q[i][i]-18*sums[i];
   for(T t=m;t;t&=t-1)v+=162*Q[i][ix[__builtin_ctzll(t)]];}
  return v<=28*sc*I(sc);
 }
};

// Exact required nonmate labels and both private tangencies at each of the 55 remaining zero sites.
struct Ext44{
 using T=uint64_t;
 struct O{U b;int k,r;};vector<O> opt[69];U lp[69];U A,B;static inline Ext44*cur=nullptr;
 static inline uint64_t boards=0,notPSD=0,nocol=0,nomat=0,passed=0,ntry=0;
 Ext44(U a,U b):A(a),B(b){};static int pc(T v){return __builtin_popcountll(v);}
 struct Col{T m;uint8_t l,r;};static inline uint64_t late=0,available=0,propzero=0,open=0,branch=0,large=0;
 struct Mod44{static constexpr int n=42;int p,mp[44],N[n];int iv[127]{},inv[n][n],rw[n]{};bool valid=false;using V=std::array<uint8_t,42>;
  Mod44(int prime,const T*g):p(prime){iv[1]=1;for(int i=2;i<p;i++)iv[i]=p-(p/i)*iv[p%i]%p;
   int q=0;for(int i=0;i<44;i++)if(i!=24&&i!=25){mp[i]=q;N[q++]=i;}int a[n][2*n]{};
   for(int i=0;i<n;i++)for(int j=0;j<n;j++){a[i][j]=(27*(i==j)+1-9*int(g[N[i]]>>N[j]&1)+p)%p;a[i][n+j]=i==j;}
   for(int j=0;j<n;j++){int k=j;while(k<n&&!a[k][j])k++;if(k==n)return;if(k!=j)for(int t=j;t<2*n;t++)swap(a[k][t],a[j][t]);
    int d=iv[a[j][j]];for(int t=j;t<2*n;t++)a[j][t]=a[j][t]*d%p;
    for(int i=0;i<n;i++)if(i!=j&&a[i][j]){int c=p-a[i][j];for(int t=j;t<2*n;t++)a[i][t]=(a[i][t]+c*a[j][t])%p;}
   }for(int i=0;i<n;i++)for(int j=0;j<n;j++){inv[i][j]=a[i][n+j];rw[i]+=inv[i][j];}valid=true;
  }
  int mod(int x)const{return (x%p+p)%p;}
  V coord(T s,int&sum)const{V v;sum=0;for(int i=0;i<n;i++){int k=rw[i];for(T t=s;t;t&=t-1)k-=9*inv[i][mp[__builtin_ctzll(t)]];sum+=v[i]=mod(k);}return v;}
  int dot(const V&v,int sum,T t)const{for(;t;t&=t-1)sum-=9*v[mp[__builtin_ctzll(t)]];return mod(sum);}
 };
 static inline uint64_t ftrip=0,tfail=0;
 bool triMod(const T*g,const vector<Col>&X,const vector<vector<int>>&vals,const vector<char>&s,const vector<int>&act){
  // Absent a full-rank 42 principal Gram chart leave the configuration open. All computations below are finite-field equalities, not probabilities.
  Mod44 C(101,g);if(!C.valid)return true;ftrip++;
  struct Opt{int id;Mod44::V v;int sum,a;};vector<Opt>F;vector<vector<int>>dom(69);
  for(int i:act)for(int j:vals[i])if(s[j]){int sum=0;auto v=C.coord(X[j].m,sum);int a=C.mod(28-C.dot(v,sum,X[j].m));dom[i].push_back(F.size());F.push_back({j,v,sum,a});}
  vector<int>order=act;sort(order.begin(),order.end(),[&](int i,int j){return dom[i].size()<dom[j].size();});
  T two[44]{};for(int i=0;i<44;i++)for(int j=0;j<44;j++)if(i!=j&&(g[i]>>j&1||pc(g[i]&g[j])))two[i]|=1ULL<<j;
  auto touch=[&](const Opt&a,const Opt&b){
   auto x=X[a.id],y=X[b.id];if(x.r==y.r)return 0;T t=x.m&y.m;
   int k=pc(t);if(k>2)return 0;if(k==2&&(two[__builtin_ctzll(t)]&(t&(t-1))))return 0;
   if(k==2)return 1;for(T u=x.m;u;u&=u-1){int i=__builtin_ctzll(u);if(pc(g[i]&y.m)+int(y.m>>i&1)>=2)return 1;}
   for(T u=y.m;u;u&=u-1){int i=__builtin_ctzll(u);if(pc(g[i]&x.m)+int(x.m>>i&1)>=2)return 1;}
   return 3;
  };
  // If no choices for two reference ports extend by even one choice at every other port, the 45-site minor obstruction suffices.
  for(int ia:dom[order[0]])for(int ib:dom[order[1]]){const auto&a=F[ia],&b=F[ib];int v=touch(a,b);if(!v)continue;
   int x0=C.mod(1-C.dot(a.v,a.sum,X[b.id].m));for(int e=0;e<2;e++)if(v>>e&1){int x=C.mod(x0-9*e),d=C.mod(a.a*b.a-x*x);bool pass=true;
    for(int t=2;t<55&&pass;t++){bool yes=false;for(int ic:dom[order[t]]){const auto&c=F[ic];int za=touch(a,c),yb=touch(b,c);if(!za||!yb)continue;
      int z0=C.mod(1-C.dot(a.v,a.sum,X[c.id].m)),y0=C.mod(1-C.dot(b.v,b.sum,X[c.id].m));
      for(int h=0;h<2&&!yes;h++)if(za>>h&1)for(int k=0;k<2;k++)if(yb>>k&1){int z=z0-9*h,y=y0-9*k;
       if(!C.mod(c.a*d+2*x*y*z-a.a*y*y-b.a*z*z)){yes=true;break;}}
      if(yes)break;}if(!yes)pass=false;}if(pass)return true;
   }}
  tfail++;return false;
 }

 bool cover(const T*g,const vector<Col>&X){
  late++;available+=X.size();
  vector<vector<int>> vals(69);for(int j=0;j<X.size();j++)vals[X[j].l].push_back(j);
  vector<int> act,remaining;for(int i=0;i<69;i++)if(!vals[i].empty())act.push_back(i);if(act.size()!=55)return false;
  vector<int> target;vector<T> mask;vector<int>key(69,-1);
  for(int i=0;i<44;i++){mask.push_back(T(1)<<i);target.push_back(14-pc(g[i]));for(int j=0;j<i;j++){
    int t=2-int(g[i]>>j&1)-pc(g[i]&g[j]);if(t>0){mask.push_back((T(1)<<i)|(T(1)<<j));target.push_back(t);}
  }}
  int m=target.size();for(auto c:X)if(key[c.r]<0){key[c.r]=target.size();target.push_back(1);}
  if(target.size()!=m+55)return false;
  vector<vector<int>>support(X.size());vector<vector<int>>rows(target.size());
  int pairs[44][44];for(int t=0;t<m;t++){T s=mask[t];int i=__builtin_ctzll(s);s&=s-1;int j=s?__builtin_ctzll(s):i;pairs[i][j]=t;}
  for(int j=0;j<X.size();j++){
   T s=X[j].m;auto&L=support[j];L.push_back(key[X[j].r]);for(T u=s;u;u&=u-1){int i=__builtin_ctzll(u);L.push_back(pairs[i][i]);for(T v=u&(u-1);v;v&=v-1)L.push_back(pairs[i][__builtin_ctzll(v)]);}
   for(int t:L)rows[t].push_back(j);
  }
  // Each live column choice is binary, and exactly one must be chosen in each of the 55 available h slots.
  using State=vector<char>;int nc=X.size(),nr=target.size(),budget=1500;
  auto propagate=[&](State&s)->bool{
    vector<int>sz(69);for(int i:act){for(int q:vals[i])sz[i]+=s[q]!=0;if(!sz[i])return false;}
    while(true){bool changed=false;
     for(int t=0;t<nr;t++){int a[69]{},lo=0,hi=0;for(int q:rows[t])if(s[q])a[X[q].l]++;
      for(int i:act){lo+=a[i]==sz[i];hi+=a[i]>0;}if(lo>target[t]||hi<target[t])return false;
      if(lo==target[t]){for(int q:rows[t])if(s[q]&&a[X[q].l]!=sz[X[q].l]){int i=X[q].l; // decrement both; the number of nonmembers of the row does not change
        s[q]=0;sz[i]--;a[i]--;changed=true;}}
      else if(hi==target[t]){ // all represented ports must choose a member
       for(int i:act)if(a[i]&&a[i]!=sz[i])for(int q:vals[i])if(s[q]&&find(support[q].begin(),support[q].end(),t)==support[q].end()){s[q]=0;sz[i]--;changed=true;}
      }
     }if(!changed)return true;
    }
  };
  State s(nc,1);if(!propagate(s)){propzero++;return false;}
  if(!triMod(g,X,vals,s,act))return false;
  auto dfs=[&](auto&&f,State&st)->bool{if(--budget<0){large++;return true;}branch++;int best=-1,size=1000000000;
   for(int i:act){int n=0;for(int j:vals[i])n+=st[j];if(n>1&&n<size){size=n;best=i;}}if(best<0)return true;
   for(int j:vals[best])if(st[j]){State u=st;for(int e:vals[best])u[e]=e==j;if(propagate(u)&&f(f,u))return true;}return false;};
  if(dfs(dfs,s)){open++;return true;}return false;
 }

 bool check(const T*g){
  boards++;Met met(g);if(met.dead){notPSD++;return false;}
  T forbid[44]{};for(int i=0;i<44;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])+(g[i]>>j&1)>=2){forbid[i]|=T(1)<<j;forbid[j]|=T(1)<<i;}
  int ord[69],n=0,pr[69]{};bool locked[69]{};vector<int> nbr[69];
  auto selected=[&](U m){for(int j=30;j<44;j++)if((m&g[j])==m)return true;return false;};
  for(int i=0;i<69;i++){if(selected(lp[i])){locked[i]=true;continue;}ord[n++]=i;
   for(auto z:opt[i])if(!selected(z.b&g[25]))pr[i]++;}
  assert(n==55);sort(ord,ord+n,[&](int i,int j){return pr[i]<pr[j];});
  auto checkcap=[&](T s){for(T w=s;w;w&=w-1)if(forbid[__builtin_ctzll(w)]&(w&(w-1)))return false;
   for(int i=0;i<44;i++)if(pc(g[i]&s)+(s>>i&1)>2)return false;return true;};
  bool links[69][69]{};
  vector<Col>X;auto search=[&](bool all)->bool{for(int cc=0;cc<n;cc++){int i=ord[cc];for(auto z:opt[i]){
    if((!all&&links[i][z.r])||selected(z.b&g[25]))continue;T b=z.b,available=((1ULL<<14)-1)<<30;bool ok=true;
    for(T w=b;w;w&=w-1){int v=__builtin_ctzll(w);if(forbid[v]&(w&(w-1)))ok=false;available&=~forbid[v];}if(!ok)continue;
    for(int q=0;q<44;q++){int k=pc(b&g[q])+(b>>q&1);if(k>2){ok=false;break;}if(k==2)available&=~g[q];}
    if(!ok)continue;int a=z.k-pc(b&A),c=z.k-pc(b&B);int va=available>>30&127,vb=available>>37&127;if(a<0||c<0||pc(va)<a||pc(vb)<c)continue;
    for(int x=va;;x=(x-1)&va){if(pc(x)==a){T s=b|(T(x)<<30);
      for(int y=vb;;y=(y-1)&vb){if(pc(y)==c){T t=s|(T(y)<<37);if(met.col(t)&&checkcap(t)){
        if(all){X.push_back({t,(uint8_t)i,(uint8_t)z.r});}else{links[i][z.r]=true;nbr[i].push_back(z.r);break;}}}if(!y)break;}
     }if((!all&&links[i][z.r])||!x)break;}
   }if(nbr[i].empty()){nocol++;return false;}}
  return true;};if(!search(false))return false;
  int mate[69];fill(mate,mate+69,-1);for(int j=0;j<55;j++){bool vis[69]{};auto go=[&](auto&&f,int i)->bool{
    for(int k:nbr[i])if(!vis[k]){vis[k]=true;if(mate[k]<0||f(f,mate[k])){mate[k]=i;return true;}}return false;};
   if(!go(go,ord[j])){nomat++;return false;}}
  passed++;if(!search(true))return false;return cover(g,X);
 }
};

// Finish an assigned union of F,D F' via the actual opposite-set graph.
struct FFgraph{
 using U64=uint64_t; int n,r;U64 G[48],unfilled;int tdeg[48]{};uint64_t recnodes=0,full=0,pass=0; bool useRank=true;
 static int pc64(U64 t){return __builtin_popcountll(t);}
 static U64 v(int i){return 1ULL<<i;}
 static int pop(U64&m){int i=__builtin_ctzll(m);m&=m-1;return i;}
 FFgraph(const Core&c,int rows,U*F,int*flags,int*deg):n(28+rows),r(rows),unfilled(0){
  for(int i=0;i<28;i++)G[i]=c.n[i];
  for(int j=0;j<rows;j++){G[28+j]=F[j];for(U w=F[j];w;)G[take(w)]|=v(28+j);
    tdeg[28+j]=deg[j];if(flags[j]==1&&deg[j])unfilled|=v(28+j);}
 }
 int rank()const{
  static const unsigned char iv[]={0,1,4,5,2,3,6};unsigned char a[48][48];int t=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=(i==j?0:(G[i]&v(j)?6:1)); // K diagonal 28=0 and edge 1-9=-8=6.
  for(int j=0;j<n;j++){int p=t;while(p<n&&!a[p][j])++p;if(p==n)continue;
   if(p!=t)for(int c=j;c<n;c++)swap(a[t][c],a[p][c]);int inv=iv[a[t][j]];
   for(int i=t+1;i<n;i++)if(a[i][j]){int v=(7-a[i][j])*inv%7;for(int c=j;c<n;c++)a[i][c]=(a[i][c]+v*a[t][c])%7;}
   if(++t>38)return t;
  }return t;
 }
 bool ok(int i,int j)const{
  if(pc64(G[i]&G[j])>1)return false;
  U64 a=G[i],b=G[j];
  while(a){int k=pop(a);if(pc64(G[k]&G[j])+bool(G[k]&v(j))>=2)return 0;}
  while(b){int k=pop(b);if(pc64(G[k]&G[i])+bool(G[k]&v(i))>=2)return 0;}
  return true;
 }
 bool run(U64 active,U64 supply){
  recnodes++;if(!AllReal::active->evaluate(G,active,!active))return false;
  if(!active){
   for(U64 x=supply;x;)if(tdeg[pop(x)])return false;
   full++;if(!Ext44::cur->check(G))return false;pass++;return true;
  }
  int best=-1,m=10000;U64 opts=0;
  for(U64 x=active;x;){int i=pop(x),s=tdeg[i];U64 opt=0;for(U64 y=supply;y;){int j=pop(y);if(tdeg[j]&&ok(i,j))opt|=v(j);}
   int k=pc64(opt);if(k<s)return false;
   // choose cheapest row.
   int z=1;for(int j=1;j<=s;j++)z=z*(k-j+1)/j;
   if(z<m){m=z;best=i;opts=opt;}}
  return choose(best,opts,tdeg[best],active^v(best),supply);
 }
 bool choose(int i,U64 opts,int s,U64 active,U64 sup){
  if(!s)return run(active,sup);
  while(pc64(opts)>=s){int j=pop(opts);if(!ok(i,j))continue;G[i]|=v(j);G[j]|=v(i);tdeg[j]--;
   bool yes=choose(i,opts,s-1,active,sup);G[i]^=v(j);G[j]^=v(i);tdeg[j]++;if(yes)return true;}
  return false;
 }
};

struct Real30{
 static constexpr int n=30,sc=1024;using I=long long;int lab[30],G[n][n];
 I J[n][n],T[n][n];I BB[n][n]{},H[3][n]{},HH[3]{};
 bool valid=false,dead=false;static long long throws,ok;
 Real30(RT&s){int k=0;for(int i=0;i<30;i++)if(i!=24&&i!=25)lab[i]=k++;
 U ns[2]={s.R|s.A,s.R|s.Bb};
 for(int i=0;i<30;i++)if(i!=24&&i!=25){int x=lab[i];for(int j=0;j<30;j++)if(j!=24&&j!=25){G[x][lab[j]]=27*(i==j)+1-9*bool(s.G[i]&B(j));}
 for(int j=0;j<2;j++)G[x][28+j]=G[28+j][x]=14-63*bool(ns[j]&B(i));}
 G[28][28]=G[29][29]=1330;G[28][29]=G[29][28]=637;
 double R[n][2*n];for(int i=0;i<n;i++)for(int j=0;j<n;j++){R[i][j]=G[i][j];R[i][n+j]=i==j;}
 for(int i=0;i<n;i++){double m=R[i][i];if(m<1e-7)return;for(int j=i;j<2*n;j++)R[i][j]/=m;for(int t=0;t<n;t++)if(i!=t){double x=R[t][i];for(int j=i+1;j<2*n;j++)R[t][j]-=x*R[i][j];}}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){double x=.5*sc*(R[i][n+j]+R[j][n+i]);if(!std::isfinite(x)||abs(x)>=4096.5)return;J[i][j]=llround(x);}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){I u=0;for(int k=0;k<n;k++)u+=J[i][k]*G[k][j];T[i][j]=u;}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){I u=2*sc*J[i][j];for(int k=0;k<n;k++)u-=T[i][k]*J[k][j];BB[i][j]=u;}
 for(int t=0;t<3;t++){int v[n];for(int i=0;i<n;i++)v[i]=i<28?1:14-63*(i==27+t);
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)H[t][i]+=BB[i][j]*v[j];HH[t]+=H[t][i]*v[i];}}
 valid=true;ok++;
 }
 bool accepts(U m,int t){if(!valid)return true;I u=HH[t];while(m){int i=lab[take(m)];u+=81*BB[i][i]-18*H[t][i];for(U w=m;w;){int j=lab[take(w)];u+=162*BB[i][j];}}
 bool p=u<=28LL*sc*sc;if(!p)throws++;return p;}
};long long Real30::throws=0,Real30::ok=0;

using P2=std::pair<FC,FC>; struct FS{static inline const Core*core=nullptr;
 static vector<P2> wing[2];static uint16_t dg[2][2];
 static int allowed(int w,U sel,const P2&h){bool ca=sel&(B(P)|B(Q));int off=12*w;
 if(ca){int z=sel&B(P)?0:1;int ff=__builtin_ctz(sel&~(B(P)|B(Q)))-off;int role=(dg[z][w]>>ff)&1;
 return !role&&ff>=2&&ff!=(z?h.second:h.first).omit?1+z:0;}
 int aa=take(sel)-off,bb=take(sel)-off;if(aa<2||bb<2)return 0;
 uint64_t m=1ULL<<bitid(aa,bb);return (h.first.e&m)?1:((h.second.e&m)?2:0);}
 };vector<P2> FS::wing[2];uint16_t FS::dg[2][2]{};
 struct Thirty{
 RT &s;using V=uint32_t;
 struct Col{V mask;uint8_t k,d,kc,dc,tag,l,r;};
 vector<Col> D;vector<V>w[2];int hk,hd;static long long raw,kept,open;static bool emit;static int limit;
 Thirty(RT& ss):s(ss){}
 static int cb(int x){return x*(x-1)/2;}

 static inline uint64_t triples=0,matchA=0,matchB=0,combos=0,legal=0,gnodes=0,gras=0,fullrank=0;
 bool jF(){
  using V64=uint64_t;static constexpr int Cn=30;int hm[30][30]{};for(int i=0;i<30;i++)for(int j=0;j<30;j++)if(j!=i)hm[i][j]=2-bool(s.G[i]&B(j))-pc(s.G[i]&s.G[j]);
  // A choice of each true exterior private (7 sites per side): all are isolated in their own field.
  // Each witness specifies the two projected root labels, a mandatory pairing, and its full footprint in C30.
  uint32_t opt[3][69][69]{};for(auto a:D)if(a.tag){assert(!(a.mask>>(28)));opt[a.tag][a.l][a.r]=a.mask;}
  struct Sol{array<uint32_t,7>F;int need[7]{};};
  int lab[2][69]{}; using key=std::tuple<uint64_t,int,uint64_t,int>;
  std::map<key,vector<Sol>> Cmemo[2];
  for(auto&x:FS::wing[0])for(auto&y:FS::wing[1]){
   triples++;for(int g=0;g<2;g++)for(int i=0;i<69;i++)lab[g][i]=FS::allowed(g,w[g][i],g?y:x);
   vector<Sol> *sols[2]{};
   for(int z=1;z<=2;z++){
    auto xx=z==1?x.first:x.second,yy=z==1?y.first:y.second;
    key ky(xx.e,xx.omit,yy.e,yy.omit); auto [loc,fresh]=Cmemo[z-1].try_emplace(ky);sols[z-1]=&loc->second;
    if(fresh){array<int,7> a,b;int m=0,n=0;for(int i=0;i<69;i++){if(lab[0][i]==z){assert(m<7);a[m++]=i;}if(lab[1][i]==z){assert(n<7);b[n++]=i;}}assert(m==7&&n==7);
    auto cnt=[&](int i){int c=0;for(int j:b)c+=!!opt[z][i][j];return c;};sort(a.begin(),a.end(),[&](int i,int j){return cnt(i)<cnt(j);});
    Sol ss;int cap[30][30];memcpy(cap,hm,sizeof cap);
    auto dfs=[&](auto&&go,int j,int used)->void{
     if(j==7){if(AllReal::active->single(ss.F))sols[z-1]->push_back(ss);return;}
     for(int q=0;q<7;q++)if(!(used>>q&1)){U f=opt[z][a[j]][b[q]];if(!f)continue;bool ok=true;
     for(int k=0;k<j;k++)if(pc(ss.F[k]&f)>2)ok=false;
     for(U u=f;u&&ok;){int i=take(u);for(U v=u;v;)if(!cap[i][take(v)]){ok=false;break;}}
     if(!ok)continue;for(U u=f;u;){int i=take(u);for(U v=u;v;)cap[i][take(v)]--;}
     ss.F[j]=f;ss.need[j]=4-pc(f&(z==1?s.Bb:s.A));go(go,j+1,used|1<<q);
     for(U u=f;u;){int i=take(u);for(U v=u;v;)cap[i][take(v)]++;}
     }
    };dfs(dfs,0,0);}
    if(!sols[z-1]->size())break;
   }
   if(!sols[0]||!sols[1])continue;matchA+=sols[0]->size();matchB+=sols[1]->size();
   for(auto&a:*sols[0])for(auto&b:*sols[1]){combos++;int cap[30][30];memcpy(cap,hm,sizeof cap);bool good=true;
    for(auto p:{&a,&b})for(int j=0;j<7&&good;j++)for(U u=p->F[j];u&&good;){int i=take(u);for(U v=u;v;)if(--cap[i][take(v)]<0){good=false;break;}}
    if(!good)continue;for(auto u:a.F)for(auto v:b.F)if(pc(u&v)>2)good=false;if(!good)continue;
    // 30 core sites and all 14 outside A/B. Convert to the preceding F-graph representation.
    const Core &c=*FS::core;
    U sites[16];int fl[16]{3,3},deg[16]{};sites[0]=s.G[28];sites[1]=s.G[29];
    for(int i=0;i<7;i++){sites[2+i]=a.F[i];fl[2+i]=1;deg[2+i]=a.need[i];sites[9+i]=b.F[i];fl[9+i]=2;deg[9+i]=b.need[i];}
    if(!AllReal::active->setup(a.F,b.F,a.need,b.need))continue; FFgraph z(c,16,sites,fl,deg);V64 sup=0;for(int j=9;j<16;j++)if(deg[j])sup|=1ULL<<(28+j);
    legal++;bool yes=z.run(z.unfilled,sup);gnodes+=z.recnodes;gras+=z.full;fullrank+=z.pass;if(yes)return true;
   }
  }
  return false;
 }

 bool test(){Real30 re(s);
  U G[30];copy(s.G,s.G+30,G);int ares[30],bres[30],deg[30],cap[30][30],KW[30],DW[30],kcost=0,dcost=0;U forbid[30]={};
  for(int i=0;i<30;i++){
   if(!(B(i)&(s.A|s.Bb|s.R|s.Ppos))){kcost+=cb(s.heights[i]-1);dcost+=cb(s.deg[i]-1);}
   else if(B(i)&s.R)kcost+=cb(s.heights[i]);else if(B(i)&s.Ppos)kcost+=cb(s.heights[i]-2);
   ares[i]=s.heights[i]-pc(G[i]&s.A);
   bres[i]=s.heights[i]+4*(bool(B(i)&s.A)-bool(B(i)&s.Bb))-pc(G[i]&s.Bb);
   deg[i]=14-pc(G[i]);KW[i]=22+12*bool(s.A&B(i))-s.heights[i];DW[i]=16+12*bool(s.BL&B(i))-s.deg[i];
   for(U x=G[i];x;){int j=take(x);KW[i]-=s.heights[j];DW[i]-=s.deg[j];}
   for(int j=0;j<30;j++)if(j!=i){cap[i][j]=2-bool(G[i]&B(j))-pc(G[i]&G[j]);if(!cap[i][j])forbid[i]|=B(j);}
  }
  hk=2-kcost;hd=9-dcost;if(hk<0||hd<0)return false;
  for(int h=0;h<2;h++){int v=h?K:H;for(U a=G[v];a;){int i=take(a);for(U b=a;b;){int j=take(b);if(!(G[i]&B(j))&&cap[i][j]==1)w[h].push_back(B(i)|B(j));}} assert(w[h].size()==69);}
  unsigned al[2][69]{};for(int g=0;g<2;g++)for(int i=0;i<69;i++)for(const auto&f:FS::wing[g])al[g][i]|=1<<FS::allowed(g,w[g][i],f);
  int na[69]{},nb[69]{};int ck[2][69],cd[2][69];for(int i=0;i<2;i++)for(int j=0;j<69;j++)ck[i][j]=cd[i][j]=100;
  for(int i=0;i<69;i++)for(int j=0;j<69;j++){V x=w[0][i],y=w[1][j];if((x^y)&(B(P)|B(Q)))continue;V base=x|y;for(int f=0;f<4;f++){
   V b=base|(V(f)<<28),bb=b;bool ok=true;while(bb&&ok){int v=take(bb);if(forbid[v]&bb)ok=false;}if(!ok)continue;
   for(int k=0;k<30&&ok;k++)if(pc(b&G[k])+bool(b&B(k))>2)ok=false;if(!ok)continue;
   int a=pc(b&s.A),c=pc(b&s.Bb),r=pc(b&s.R),d=pc(b&s.BL);
   for(int tag=0;tag<3;tag++){if(!(al[0][i]&al[1][j]&(1<<tag)))continue;int nk=tag==1?0:tag==2?4:4-r;
   if(tag==0){if(!r||nk<a||nk<c||nk<0)continue;}
   else{if(r||(tag==1?a:c)||(tag==1?c:a)>4)continue;bool bad=false;for(V v=b;v;){int g=take(v);if(!(tag==1?ares[g]:bres[g]))bad=true;}if(bad)continue;}
   int t1=tag?0:cb(nk-1),t2=tag?0:cb(d-1);if(t1>hk||t2>hd)continue;
   if(!re.accepts(b,tag))continue;
   D.push_back({b,(uint8_t)nk,(uint8_t)d,(uint8_t)t1,(uint8_t)t2,(uint8_t)tag,(uint8_t)i,(uint8_t)j});
   ck[0][i]=min(ck[0][i],t1);ck[1][j]=min(ck[1][j],t1);cd[0][i]=min(cd[0][i],t2);cd[1][j]=min(cd[1][j],t2);na[i]++;nb[j]++;
   }}}
  raw++;for(int w=0;w<2;w++){int a=0,b=0;for(int i=0;i<69;i++){a+=ck[w][i];b+=cd[w][i];}if(a>hk||b>hd)return false;}kept++;
  // A positive required incidence cannot simply be absent; stronger than the previous site-level intervals.
  int marg[30][30]{},fe[30][3]{},mx[30][2]{},mi[30][2]{};
  for(auto t:D){U zz=t.mask;while(zz){int i=take(zz);fe[i][t.tag]++;for(U yy=zz;yy;){int j=take(yy);marg[i][j]++;}}}
  for(int i=0;i<30;i++){if(ares[i]&&!fe[i][1]||bres[i]&&!fe[i][2]||deg[i]-ares[i]-bres[i]&&!fe[i][0])return false;for(int j=i+1;j<30;j++)if(cap[i][j]>marg[i][j])return false;}
  Ext44 out(s.A,s.Bb);Ext44::cur=&out;for(int i=0;i<69;i++)out.lp[i]=w[0][i];for(auto z:D)if(!z.tag)out.opt[z.l].push_back({z.mask,z.k,z.r});AllReal A(s);AllReal::active=&A;if(!jF())return false;open++;
 return true;
 }
};long long Thirty::raw=0,Thirty::kept=0,Thirty::open=0;bool Thirty::emit=false;int Thirty::limit=1;

int cntfull=0; struct Out{Deck d;vector<int>xs,ys;vector<vector<FC>> xf,yf;};
int main(int argc,char**argv){if(argc!=2)return 2;int select=atoi(argv[1]); Thirty::emit=argc>2;Thirty::limit=argc>2?atoi(argv[2]):1;string line;
 while(getline(cin,line)){
  istringstream l(line);int id,t,k,b,c,tmp;l>>id>>t>>k>>b>>c;if(select>=0&&select!=id)continue;for(int j=0;j<c;j++)l>>tmp;char ch;l>>ch;assert(ch==';');
  Link X{},Y{};for(int j=0;j<12;j++){l>>tmp;X.g[j]=tmp;for(int i=0;i<12;i++)if(tmp>>i&1)Y.g[i]|=1<<j;}
  X.init();Y.init();Orb orb(id,X,Y);vector<Out> O[2];
  for(int z=0;z<2;z++) for(int x=3;x<4096;x+=4)if(bc(x)==7)for(int y=3;y<4096;y+=4)if(bc(y)==7){
   M u,v;if(!X.ok(x,y,z,u)||!Y.ok(y,x,z,v))continue;assert(bc(u)==bc(v));
   Out a{{(M)x,(M)y,u,v},{},{}};
   a.xf.resize(X.mats.size());for(int i=0;i<X.mats.size();i++)if(X.matok(i,x,u)){a.xf[i]=X.iso(x,y,X.mats[i]);if(a.xf[i].size())a.xs.push_back(i);}
   a.yf.resize(Y.mats.size());for(int i=0;i<Y.mats.size();i++)if(Y.matok(i,y,v)){a.yf[i]=Y.iso(y,x,Y.mats[i]);if(a.yf[i].size())a.ys.push_back(i);}
   if(a.xs.size()&&a.ys.size())O[z].push_back(move(a));
  }
  long nin=0,nor=0;int faces=0;long long rad[30]{},nn=0,cnt[3]{};for(auto&a:O[0])for(auto&b:O[1]){
    int f=bc(a.d.x&b.d.x)-2,g=bc(a.d.y&b.d.y)-2;
    vector<int> R;for(int r=0;r<=2;r++){
      int s=20-f-g-r;if(s!=11||r!=2)continue;
      if(2*r>f*(f-1)||2*r>g*(g-1))continue;R.push_back(r);}
    if(R.empty())continue;
    vector<int> px,py;set_intersection(a.xs.begin(),a.xs.end(),b.xs.begin(),b.xs.end(),back_inserter(px));if(px.empty())continue;
    set_intersection(a.ys.begin(),a.ys.end(),b.ys.begin(),b.ys.end(),back_inserter(py));if(py.empty())continue;
    auto bits=[](auto& l,auto&r){int m=0;for(auto V:l)for(auto W:r)m|=1<<__builtin_popcountll(V.e&W.e);return m;};
    int M=0;for(int r:R)M|=1<<r;long nx[8]={},ny[8]={};for(int i:px)nx[bits(a.xf[i],b.xf[i])&M]++;for(int i:py)ny[bits(a.yf[i],b.yf[i])&M]++;
    int rr=0;long long nd=0;
    for(int i:px){int ex=bits(a.xf[i],b.xf[i])&M;if(!ex)continue;
    for(int j:py){int v=bits(a.yf[j],b.yf[j])&ex;if(!v)continue;nin++;if(!orb.repr(a.d,b.d,i,j))continue;nor++;
    if(true){Core C(X,Y,X.mats[i],Y.mats[j]);FS::core=&C;int xz=4095 &~(a.d.x|b.d.x),yz=4095&~(a.d.y|b.d.y);vector<U> xm,ym;
for(int x=2;x<12;x++)for(int y=x+1;y<12;y++){
U k=B(x)|B(y);if((xz&k)==k&&X.mats[i].p[x]!=y&&!(X.g[x]&X.g[y]))xm.push_back(k);
if((yz&k)==k&&Y.mats[j].p[x]!=y&&!(Y.g[x]&Y.g[y]))ym.push_back(k);}
bool any=false;for(int fi=0;fi<xm.size();fi++)for(int se=0;se<fi;se++)for(U l:ym)for(U r:ym)if(l!=r){
 auto fmask=[&](U m){int i=take(m), j=take(m);return 1ULL<<bitid(i,j);};
 auto dmask=[&](int w,const auto &aa,const auto&bb,uint64_t tar){auto &v=FS::wing[w];v.clear();for(auto &a:aa)for(auto &b:bb)if((a.e&b.e)==tar)v.emplace_back(a,b);return !v.empty();};
 if(!dmask(0,a.xf[i],b.xf[i],fmask(xm[fi])|fmask(xm[se]))||!dmask(1,a.yf[j],b.yf[j],fmask(l)|fmask(r)))continue;cntfull++;
 FS::dg[0][0]=a.d.x;FS::dg[0][1]=a.d.y;FS::dg[1][0]=b.d.x;FS::dg[1][1]=b.d.y;
 RT test;if(test.run(C,a.d,b.d,xm[fi],l,xm[se],r)){Thirty bin(test);if(bin.test())any=true;}}
if(any){rr|=v;nd++;rad[11]++;}
    }}}
    if(!rr)continue;faces++;nn+=nd;for(int r:R)if(rr>>r&1)cnt[r]++;
  }
  cout<<id<<" "<<nin<<" "<<nor<<" "<<cntfull<<" "<<RT::p0<<" "<<RT::fin<<" "<<Thirty::raw<<" "<<Thirty::kept<<" "<<Thirty::open<<" "<<AllReal::solo<<" "<<AllReal::joint<<" "<<AllReal::rows<<" "<<AllReal::partial<<" "<<AllReal::leaves<<" "<<Ext44::boards<<" "<<Ext44::notPSD<<" "<<Ext44::nocol<<" "<<Ext44::nomat<<" "<<Ext44::passed<<" "<<Ext44::available<<" "<<Ext44::propzero<<" "<<Ext44::branch<<" "<<Ext44::large<<" "<<Ext44::open<<" "<<Ext44::ftrip<<" "<<Ext44::tfail<<endl;
  if(Thirty::open)return 1;
 }
}
