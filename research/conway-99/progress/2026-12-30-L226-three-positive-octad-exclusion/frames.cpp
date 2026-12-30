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
  int counts[30][3]{};vector<signed char>cache(X.mats.size()*Y.mats.size(),-1);uint64_t matrices=0,rnodes=0,real=0;uint64_t tries=0,nodes=0,joined=0,flows=0,proven=0;long rad[30]{};long nin=0,nor=0;int tested=0,yes=0; int faces=0;long long nn=0,cnt[3]={};for(auto&a:O[0])for(auto&b:O[1]){
    int f=bc(a.d.x&b.d.x)-2,g=bc(a.d.y&b.d.y)-2;
    vector<int> R;for(int r=0;r<=2;r++){
      int s=20-f-g-r;if(s!=14&&s!=15&&s!=16&&s!=17)continue;
      if(2*r>f*(f-1)||2*r>g*(g-1))continue;R.push_back(r);}
    if(R.empty())continue;
    vector<int> px,py;set_intersection(a.xs.begin(),a.xs.end(),b.xs.begin(),b.xs.end(),back_inserter(px));if(px.empty())continue;
    set_intersection(a.ys.begin(),a.ys.end(),b.ys.begin(),b.ys.end(),back_inserter(py));if(py.empty())continue;
    auto bits=[](auto& l,auto&r){int m=0;for(auto V:l)for(auto W:r)m|=1<<__builtin_popcountll(V.e&W.e);return m;};
    int M=0;for(int r:R)M|=1<<r;long nx[8]={},ny[8]={};for(int i:px)nx[bits(a.xf[i],b.xf[i])&M]++;for(int i:py)ny[bits(a.yf[i],b.yf[i])&M]++;
    int rr=0;long long nd=0;
    for(int i:px){int ex=bits(a.xf[i],b.xf[i])&M;if(!ex)continue;
    for(int j:py){int v=bits(a.yf[j],b.yf[j])&ex;if(!v)continue;nin++;if(!orb.repr(a.d,b.d,i,j))continue;nor++;if(false)fprintf(stderr,"at %ld %ld nodes %llu pass %llu\n",nin,nor,(unsigned long long)nodes,(unsigned long long)real);int off=i*Y.mats.size()+j;
    Core C(X,Y,X.mats[i],Y.mats[j]);bool good=true;for(int q=0;q<28;q++)for(int z=0;z<q;z++)if(pc(C.n[q]&C.n[z])+(C.n[q]>>z&1)>2)good=false;if(!good)continue;
        int z0=B(Q)|a.d.x|(U(a.d.y)<<12),z1=B(P)|b.d.x|(U(b.d.y)<<12);
        U f0=z0&~z1,f1=z1&~z0;int E0=0,E1=0,w=0;for(int k=0;k<28;k++){int c=0;if(f0>>k&1){c=pc(C.n[k]&f0);E0+=c;}if(f1>>k&1){c=pc(C.n[k]&f1);E1+=c;}w+=c*(c-1)/2;}if(E0!=E1)continue;
        for(int r=0;r<=2;r++)if(v>>r&1){int s=20-f-g-r;if(7*E0/2+w>(s-9)*(s-9)-2)continue;counts[s][r]++;printf("%d %d %d %d %d ",id,i,j,s,r);for(U u:C.n)printf("%u ",u);printf("%d %d\n",z0,z1);}rr|=v;nd++;
    }}
    if(!rr)continue;faces++;nn+=nd;for(int r:R)if(rr>>r&1)cnt[r]++;
  }
  for(int s:{14,15,16,17})for(int r=0;r<2;r++)fprintf(stderr,"%d %d %d %d\n",id,s,r,counts[s][r]);
 }
}
