#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
#include <functional>
#include <map>
#include <set>
#include <tuple>
#include <cstdint>
#include <cmath>
#include <cstdio>
#include <unordered_map>
#include <sstream>
#include <cstdlib>
namespace bn {
using namespace std;using U=unsigned long long;constexpr U S=(1ULL<<30)-1,CP=9,FP=255,FM=255<<8,GP=9|(63<<16),GM=255<<22;
int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}U bit(int i){return 1ULL<<i;}
using B42=array<U,42>;
vector<U> cells(const B42&B,U P,U M){vector<U> p,m,v={0};for(U pp=P;pp;pp&=pp-1)for(U mm=M;mm;mm&=mm-1)v.push_back((pp&-pp)|(mm&-mm));
 for(U a=P;a;a&=a-1)for(U b=a&(a-1);b;b&=b-1)if(pc(B[low(a)]&B[low(b)]&M)==1)p.push_back((a&-a)|(b&-b));
 for(U a=M;a;a&=a-1)for(U b=a&(a-1);b;b&=b-1)if(pc(B[low(a)]&B[low(b)]&P)==1)m.push_back((a&-a)|(b&-b));
 for(auto a:p)for(auto b:m)v.push_back(a|b);assert(v.size()==129);return v;}
vector<U> cross(const B42&B,bool &possible,int&miss){vector<U>ms;array<U,42>needed={},seen={};U ban[42]={};
 for(int i=0;i<42;i++)for(int j=0;j<42;j++){int v=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);assert(v>=0);if(v>0)needed[i]|=bit(j);else ban[i]|=bit(j);}
 auto ff=cells(B,FP,FM),gg=cells(B,GP,GM);
 vector<U>d6[3];for(U m=0;m<64;m++)if(pc(m)<3)d6[pc(m)].push_back(m);
 for(U f:ff)if(!(f&CP))for(U g:gg)if(!(g&CP)){
  U z=f|g,block=0;bool ok=true;for(U m=z;m;m&=m-1)block|=ban[low(m)];if(block&z)continue;
  int a=2-pc(z&B[0]),b=2-pc(z&B[3]);if(a<0||b<0)continue;
  for(int i=0;i<42;i++){int v=pc(z&B[i]);if(v>2-int(z>>i&1)){ok=false;break;}if(v==2)block|=bit(i);}
  if(!ok)continue;
  for(U x:d6[a])if(!((x<<30)&block))for(U y:d6[b])if(!((y<<36)&block)){
   U ext=x<<30|y<<36,w=z|ext;bool good=true;
   for(U m=ext;m;m&=m-1)if(ban[low(m)]&w){good=false;break;}if(!good)continue;
   for(int i=0;i<42;i++)if(pc(w&B[i])>2-int(w>>i&1)){good=false;break;}if(!good)continue;
   ms.push_back(w);for(U m=w;m;m&=m-1)seen[low(m)]|=w;
  }
 }
 possible=true;miss=0;for(int i=0;i<42;i++)if(needed[i]&~seen[i]){miss+=pc(needed[i]&~seen[i]);possible=false;}
 return ms;}

}
namespace sl {using namespace std;using U=unsigned long long;using A=vector<U>;int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}U bit(int i){return U(1)<<i;}}
namespace gr {using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;
struct Spec {
 const A &B;int n;int J,C,D;int np=0;bool neg=false,uncertain=false;int P[45]{};double H[45][45]{},L[45][45]{},piv[45]{},K[45][45]{},iv[45][45]{},sh[45][45]{};
 using Tabs=std::array<std::array<double,64>,8>; std::array<Tabs,45> vtab{},ytab{};double vbase[45]{},ybase[45]{};
 bool witness(const double x[],U adj,bool extra)const{
  int N=n+extra;double ma=0;for(int i=0;i<N;i++){if(!std::isfinite(x[i]))return false;ma=std::max(ma,std::abs(x[i]));}if(!(ma>0&&std::isfinite(ma)))return false;
  for(int scale:{1000,100000,10000000}){long long w[46],sum=0;__int128 Q=0;for(int i=0;i<N;i++){double val=x[i]/ma*scale;if(!std::isfinite(val)||std::abs(val)>scale)return false;w[i]=std::llround(val);if(w[i]<-scale||w[i]>scale)return false;sum+=w[i];Q+=(__int128)D*w[i]*w[i];}
   Q+=(__int128)J*sum*sum;for(int i=0;i<n;i++)for(U a=B[i]&((U(1)<<i)-1);a;a&=a-1)Q+=(__int128)2*C*w[i]*w[low(a)];
   if(extra)for(U a=adj;a;a&=a-1)Q+=(__int128)2*C*w[n]*w[low(a)];if(Q<0)return true;}
  return false;
 }
 Spec(const A &b,int j=1,int c=-9,int d=27):B(b),n(b.size()),J(j),C(c),D(d){
  assert(n<=44);for(int i=0;i<n;i++){P[i]=i;for(int k=0;k<n;k++)H[i][k]=K[i][k]=J+D*(i==k)+C*int(B[i]>>k&1);}
  for(int t=0;t<n;t++){int pick=t;for(int a=t;a<n;a++)if(H[P[a]][P[a]]>H[P[pick]][P[pick]])pick=a;
   int bad=-1;for(int a=t;a<n;a++)if(H[P[a]][P[a]]< -1e-7){bad=a;break;}
   if(bad!=-1||H[P[pick]][P[pick]]<1e-7){
    double x[46]={};bool has=false;if(bad!=-1){x[P[bad]]=1;has=true;}else{
     int u=-1,v=-1;double ma=0;for(int a=t;a<n;a++)for(int b=t;b<a;b++)if(std::abs(H[P[a]][P[b]])>ma){u=P[a];v=P[b];ma=std::abs(H[u][v]);}
     if(ma>1e-7){x[u]=1;x[v]=H[u][v]>0?-1:1;has=true;}}
    if(has){for(int a=t-1;a>=0;a--){int v=P[a];for(int b=a+1;b<n;b++)x[v]-=L[P[b]][a]*x[P[b]];}neg=witness(x,0,false);if(!neg)uncertain=true;}
    break;}
   std::swap(P[t],P[pick]);int i=P[t];double tau=piv[t]=H[i][i];for(int a=t+1;a<n;a++)L[P[a]][t]=H[P[a]][i]/tau;
   for(int a=t+1;a<n;a++)for(int b=t+1;b<=a;b++){int u=P[a],v=P[b];H[u][v]=H[v][u]=H[u][v]-L[u][t]*L[v][t]*tau;}np++;
  }
  if(neg||uncertain)return;
  for(int k=0;k<np;k++){double a[45]={};a[P[k]]=1;
   for(int i=0;i<np;i++){int u=P[i];for(int t=0;t<i;t++)a[u]-=L[u][t]*a[P[t]];}
   for(int i=0;i<np;i++)a[P[i]]/=piv[i];
   for(int i=np-1;i>=0;i--){int u=P[i];for(int t=i+1;t<np;t++)a[u]-=L[P[t]][i]*a[P[t]];}
   for(int i=0;i<np;i++)iv[P[i]][P[k]]=a[P[i]];
  }
  auto table=[&](const double coef[45],Tabs&tab,double&base){base=0;for(int i=0;i<n;i++)base+=J*coef[i];
   for(int a=0;a<(n+5)/6;a++){tab[a][0]=0;for(int x=1;x<64;x++)tab[a][x]=tab[a][x&(x-1)]+(6*a+low(x)<n?C*coef[6*a+low(x)]:0.);}};
  for(int i=0;i<np;i++){int u=P[i];table(iv[u],vtab[u],vbase[u]);}
  for(int i=np;i<n;i++){int u=P[i];double co[48]{};co[u]=1;
   for(int j=0;j<np;j++){int v=P[j];for(int k=0;k<np;k++)sh[u][v]+=iv[v][P[k]]*K[P[k]][u];co[v]=-sh[u][v];}
   table(co,ytab[u],ybase[u]);}
 }
 bool allowed(U w)const{
  if(neg)return false;if(uncertain)return true;int t[8];for(int i=0;i<(n+5)/6;i++)t[i]=(w>>(6*i))&63;double u[46]={};double h=J+D;
  for(int i=0;i<np;i++){int j=P[i];double x=vbase[j];for(int b=0;b<(n+5)/6;b++)x+=vtab[j][b][t[b]];u[j]=-x;h-=(J+C*int(w>>j&1))*x;}u[n]=1;
  if(h< -1e-7&&witness(u,w,true))return false;
  for(int i=np;i<n;i++){int j=P[i];double y=ybase[j];for(int b=0;b<(n+5)/6;b++)y+=ytab[j][b][t[b]];
   if(std::abs(y)>1e-6){double x[46];for(int k=0;k<=n;k++)x[k]=u[k];double a=-(std::max(0.,h)+2)/(2*y);x[j]=a;
    for(int k=0;k<np;k++)x[P[k]]-=a*sh[j][P[k]];if(witness(x,w,true))return false;}}
  return true;
 }
};}

namespace ad {
using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;using DS=vector<A>;
struct Board{
 int n;const A&B;U ban[45]{};int req[45][45]{};gr::Spec sp;
 Board(const A&b):n(b.size()),B(b),sp(b){assert(n<45);for(int i=0;i<n;i++)for(int j=0;j<n;j++){int v=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);assert(v>=0);req[i][j]=v;if(!v)ban[i]|=bit(j);}}
 bool allowed(U w){for(U a=w;a;a&=a-1)if(ban[low(a)]&w)return false;for(int i=0;i<n;i++)if(pc(B[i]&w)>2-int(w>>i&1))return false;return sp.allowed(w);}
 bool moments(DS&dom){for(;;){
 U lo[45][45]{},hi[45][45]{};int o=0;
 for(int c=0;c<dom.size();c++){if(dom[c].empty())return false;U v=bit(n)-1;o+=dom[c].size();for(U w:dom[c]){
  v&=w;for(U a=w;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)hi[i][low(z)]|=bit(c);}}
  for(U a=v;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)lo[i][low(z)]|=bit(c);}}
 U must[63]{},other[63][45]{};for(int i=0;i<n;i++)for(int j=i;j<n;j++){
  U a=hi[i][j],b=lo[i][j];int u=pc(a),l=pc(b),g=req[i][j];if(l>g||u<g)return false;if(l==u)continue;
  if(g==u)for(U z=a^b;z;z&=z-1)must[low(z)]|=bit(i)|bit(j);
  if(g==l)for(U z=a^b;z;z&=z-1)other[low(z)][i]|=bit(j);}
 int now=0;
 for(int c=0;c<dom.size();c++){auto&d=dom[c];int m=0;for(U w:d){
  if((must[c]&w)!=must[c])continue;bool ok=true;for(U a=w;a;a&=a-1)if(other[c][low(a)]&w){ok=false;break;}
  if(ok)d[m++]=w;}d.resize(m);if(!m)return false;now+=m;}
 if(now==o)return true;}}
};
}
namespace rkfree {
using namespace std;using sl::A;using sl::U;using sl::pc;using sl::low;using sl::bit;
bool haltflag=false;
bool match(const vector<U>&edges,int n,vector<U>&good){
 vector<int>mr(n,-1),ml(n,-1);for(int i=0;i<n;i++){U seen=0,vis=0;
  auto aug=[&](auto&&me,int x)->bool{vis|=bit(x);for(U a=edges[x];a;a&=a-1){int j=low(a);if(seen&bit(j))continue;seen|=bit(j);if(mr[j]<0||me(me,mr[j])){mr[j]=x;ml[x]=j;return true;}}return false;};
  if(!aug(aug,i)){U nh=0;for(U a=vis;a;a&=a-1)nh|=edges[low(a)];assert(nh==seen&&pc(nh)<pc(vis));return false;}}
 for(int j=0;j<n;j++)assert(ml[j]>=0&&mr[ml[j]]==j&&(edges[j]&bit(ml[j])));
 vector<U>reach(n);for(int i=0;i<n;i++)for(U a=edges[i];a;a&=a-1)reach[i]|=bit(mr[low(a)]);
 for(int k=0;k<n;k++)for(int i=0;i<n;i++)if(reach[i]&bit(k))reach[i]|=reach[k];
 good.assign(n,0);for(int i=0;i<n;i++)for(U a=edges[i];a;a&=a-1){int j=low(a);if((reach[mr[j]]&bit(i))&&(reach[i]&bit(mr[j])))good[i]|=bit(j);}
 return true;
}
int filter(const A&b,const vector<U>&cols,vector<U>&remain){const int n=b.size(),num=99-n;
 ad::Board M(b);if(M.sp.neg)return 1;map<U,int>idx[2];for(int side=0;side<2;side++){int r=side*3;for(U a=b[r];a;a&=a-1)for(U c=a&(a-1);c;c&=c-1){
  int i=low(a),j=low(c);if(M.req[i][j]){assert(M.req[i][j]==1);U z=bit(i)|bit(j);int id=idx[side].size();idx[side][z]=id;}}assert(idx[side].size()==num);}
 vector<U> ws;for(U z:cols)if(M.sp.allowed(z))ws.push_back(z);
 for(;;){int n0=ws.size();if(n0<num)return 2;vector<U>edge(num),good;vector<array<int,2>> co;for(U w:ws){array<int,2> ab;for(int s=0;s<2;s++){auto it=idx[s].find(w&b[3*s]);assert(it!=idx[s].end());ab[s]=it->second;}co.push_back(ab);edge[ab[0]]|=bit(ab[1]);}
  if(!match(edge,num,good))return 3;vector<U>neww;for(int k=0;k<ws.size();k++)if(good[co[k][0]]&bit(co[k][1]))neww.push_back(ws[k]);ws.swap(neww);
  for(int s=0;s<2;s++){ad::DS dom(num);for(U w:ws)dom[idx[s].at(w&b[3*s])].push_back(w);if(!M.moments(dom))return 4;ws.clear();for(auto&c:dom)ws.insert(ws.end(),c.begin(),c.end());}
  if(ws.size()==n0)break;}
 remain=ws;return 0;
}
}
int main(){using namespace std;string tag;while(cin>>tag){sl::A a(42);bn::B42 b;for(int i=0;i<42;i++){cin>>a[i];b[i]=a[i];}
 bool ok;int miss;auto cols=bn::cross(b,ok,miss);int s=5;vector<sl::U> out;if(ok)s=rkfree::filter(a,cols,out);
 cout<<s<<" "<<cols.size()<<" "<<out.size()<<"\n"<<flush;}}

