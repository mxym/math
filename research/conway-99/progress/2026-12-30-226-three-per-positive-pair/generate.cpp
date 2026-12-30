#include <cstdio>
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


// Four one-cap mothers sharing two positives. Literal root labels; each feasible
// bijection must give exactly the remaining degree & codegree of every near vertex.
struct Multi{
 const Core&C;using T=uint32_t;vector<U>L[2]; int need[28][28]{};
 bool valid=true; const U CAPS=B(P)|B(Q);
 Multi(const Core&c):C(c){
  for(int i=0;i<28;i++)for(int j=0;j<i;j++){need[i][j]=need[j][i]=2-bool(C.n[i]&B(j))-pc(C.n[i]&C.n[j]);if(need[i][j]<0)valid=false;}
  if(!valid)return;
  for(int k=0;k<2;k++)for(U x=C.n[k?K:H];x;){int a=take(x);for(U y=x;y;){int b=take(y);if(!(C.n[a]&B(b))&&need[a][b]==1)L[k].push_back(B(a)|B(b));}}
  if(L[0].size()!=71||L[1].size()!=71)valid=false;
 }
 static bool rep4(Orb&orb, const U*v,int i,int j){
  using Key=array<int,6>;auto label=[](U a,U b){return int((a<<12)|b);};
  auto sort2=[](Key &k){if(k[0]>k[1])swap(k[0],k[1]);if(k[2]>k[3])swap(k[2],k[3]);};
  Key k{0,0,0,0,i,j};for(int a=0;a<4;a++)k[a]=label(v[a]&4095,(v[a]>>12)&4095);sort2(k);
  for(auto&g:orb.A){Key f{};for(int a=0;a<4;a++){
    U x=g.mask[0][v[a]&4095],y=g.mask[1][v[a]>>12&4095];f[a^(g.z<<1)]=g.t?label(y,x):label(x,y);}
   f[4+g.t]=g.mi[0][i];f[4+(g.t^1)]=g.mi[1][j];sort2(f);if(f<k)return false;
  }return true;
 }
};

struct Out{Deck d;vector<int>xs,ys;vector<vector<FC>> xf,yf;};
int main(int argc,char**argv){int select=argc>1?atoi(argv[1]):-1; string line;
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

  vector<vector<int>> rows[2];const int DY=Y.mats.size();
  for(int d=0;d<2;d++){rows[d].resize(X.mats.size()*DY);for(int n=0;n<O[d].size();n++)for(int x:O[d][n].xs)for(int y:O[d][n].ys)rows[d][x*DY+y].push_back(n);}
  long long nk=0,nq=0,nd=0,nok=0,np=0,fc=0,nclip=0;bool stop=argc>2;
  using Sig=array<int,21>; // four-point far-overlap histogram 0..15; same-cap near isolate doubles 16,17
  for(int m=0;m<rows[0].size();m++){auto &A=rows[0][m],&D=rows[1][m];if(A.size()<2||D.size()<2)continue;nk++;
   int i=m/DY,j=m%DY;Core C(X,Y,X.mats[i],Y.mats[j]);Multi M(C);if(!M.valid)continue;
   for(int ia=0;ia<A.size();ia++)for(int ib=0;ib<ia;ib++)for(int ic=0;ic<D.size();ic++)for(int ie=0;ie<ic;ie++){
    Out *t[4]={&O[0][A[ia]],&O[0][A[ib]],&O[1][D[ic]],&O[1][D[ie]]};nq++;
    U v[4];for(int h=0;h<4;h++)v[h]=(U(t[h]->d.y)<<12)|t[h]->d.x|B(h<2?Q:P);
    bool ok=true;int bound[4][4]{},base[4][4]{};
    for(int b=0;b<4;b++)for(int a=0;a<b;a++){U lo=v[a]&~v[b],hi=v[b]&~v[a];int E[2]{},wed=0;
     for(int k=0;k<2;k++)for(U x=k?hi:lo;x;){int h=take(x);int g=pc(C.n[h]&(k?hi:lo));E[k]+=g;wed+=g*(g-1)/2;}
     if(E[0]!=E[1])ok=false;
     int loS=14;while((loS-9)*(loS-9)<2+7*E[0]/2+wed)loS++;
     base[a][b]=24-pc(v[a]&v[b]);bound[a][b]=loS;
     if(base[a][b]<loS)ok=false;
    }
    if(!ok||!Multi::rep4(orb,v,i,j))continue;nd++;
    set<Sig> hit;auto signatures=[&](int side,int mat, set<Sig> &out, bool lookup){
     const vector<FC>*L[4]; uint16_t tip[4];for(int h=0;h<4;h++){L[h]=side?&t[h]->yf[mat]:&t[h]->xf[mat];tip[h]=side?t[h]->d.y:t[h]->d.x;}
     const FC*pick[4];uint64_t masks[4]{};int csh[4]{};
     auto dfs=[&](auto&&go,int b)->bool{
      if(b==4){Sig sg{};uint64_t all=0;for(auto u:masks)all|=u;for(;all;all&=all-1){int q=__builtin_ctzll(all),u=0;for(int a=0;a<4;a++)u|=((masks[a]>>q)&1)<<a;sg[u]++;}sg[16]=csh[1];sg[17]=csh[3];if(lookup){if(out.count(sg))hit.insert(sg);return false;}out.insert(sg);return false;}
      for(auto&x:*L[b]){bool valid=true;for(int a=0;a<b;a++){
       int r=__builtin_popcountll(x.e&masks[a]), c=0;if(a/2==b/2){if(r)valid=false;c=bc((~(tip[a]|tip[b]|(1u<<pick[a]->omit)|(1u<<x.omit)))&4092);csh[b]=c;}
       else if(r>1)valid=false;
       int ss=base[a][b]-r-c;if(ss<bound[a][b]||ss>17)valid=false;}
       if(!valid)continue;pick[b]=&x;masks[b]=x.e;if(go(go,b+1))return true;
      }return false;};return dfs(dfs,0);
    };
    set<Sig>S;signatures(0,i,S,false);if(S.empty())continue;np++;signatures(1,j,S,true);if(hit.empty())continue;nok++;for(auto sg:hit){fc++;for(auto t:{id,i,j})printf("%d ",t);for(auto n:C.n)printf("%u ",n);for(auto n:v)printf("%u ",n);for(auto n:sg)printf("%d ",n);printf("\n");}
   }
  }
  END:fprintf(stderr,"shape %d parents %lld four %lld edge %lld H %lld HK %lld joint %lld\n",id,nk,nq,nd,np,nok,fc);fflush(stdout);
 }
}
