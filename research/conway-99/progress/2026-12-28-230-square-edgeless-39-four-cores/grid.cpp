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
int filter(const A&b,const vector<U>&cols,vector<U>&remain,int root0,int root1){const int n=b.size(),num=99-n;
 ad::Board M(b);if(M.sp.neg)return 1;map<U,int>idx[2];for(int side=0;side<2;side++){int r=side==0?root0:root1;for(U a=b[r];a;a&=a-1)for(U c=a&(a-1);c;c&=c-1){
  int i=low(a),j=low(c);if(M.req[i][j]){assert(M.req[i][j]==1);U z=bit(i)|bit(j);int id=idx[side].size();idx[side][z]=id;}}assert(idx[side].size()==num);}
 vector<U> ws;for(U z:cols)if(M.sp.allowed(z))ws.push_back(z);
 for(;;){int n0=ws.size();if(n0<num)return 2;vector<U>edge(num),good;vector<array<int,2>> co;for(U w:ws){array<int,2> ab;for(int s=0;s<2;s++){auto it=idx[s].find(w&b[s==0?root0:root1]);assert(it!=idx[s].end());ab[s]=it->second;}co.push_back(ab);edge[ab[0]]|=bit(ab[1]);}
  if(!match(edge,num,good))return 3;vector<U>neww;for(int k=0;k<ws.size();k++)if(good[co[k][0]]&bit(co[k][1]))neww.push_back(ws[k]);ws.swap(neww);
  for(int s=0;s<2;s++){ad::DS dom(num);for(U w:ws)dom[idx[s].at(w&b[s==0?root0:root1])].push_back(w);if(!M.moments(dom))return 4;ws.clear();for(auto&c:dom)ws.insert(ws.end(),c.begin(),c.end());}
  if(ws.size()==n0)break;}
 remain=ws;return 0;
}
}

int main(){using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;
string tag; A basis;vector<U>sm[3];for(int w=0;w<64;w++)if(pc(w)<=2)sm[pc(w)].push_back(w);
while(cin>>tag){
 if(tag=="m"){int n;cin>>n;basis.resize(n);for(auto&h:basis)cin>>h;continue;}
 int r,v; U ps[2],ns[2];cin>>r>>v>>ps[0]>>ns[0]>>ps[1]>>ns[1];A g(39);for(auto&h:g)cin>>h;
 ad::Board B(g);if(B.sp.neg){cout<<"1 0 0\n"<<flush;continue;}
 A ws; U seen[39]={};for(U h:basis){
  U forbidden=0;bool ok=true;for(U t=h;t;t&=t-1){int i=low(t);if(B.ban[i]&h){ok=false;break;}forbidden|=B.ban[i];}if(!ok)continue;
  for(int j=0;j<39;j++){int d=pc(h&g[j]);int cap=2-int(h>>j&1);if(d>cap){ok=false;break;}if(d==cap)forbidden|=g[j];}if(!ok)continue;
  int L=2-pc(g[r]&h),R=2-pc(g[v]&h);
  for(int z=0;z<2;z++){int l=L-z,rr=R-z;if(l<0||l>2||rr<0||rr>2)continue;U zz=z?bit(26):0;
   if(zz&forbidden)continue;
   for(U x:sm[l]){U X=zz|x<<27;if(X&forbidden)continue;U f1=forbidden;bool good=true;for(U t=X;t;t&=t-1){int i=low(t);if(B.ban[i]&X){good=false;break;}f1|=B.ban[i];}if(!good)continue;
    for(U y:sm[rr]){U Y=y<<33,w=h|X|Y;if(Y&f1)continue;bool kk=true;
     for(U t=Y;t;t&=t-1)if(B.ban[low(t)]&Y){kk=false;break;}if(!kk)continue;
     for(int j=0;j<2;j++)if(pc(w&ns[j])!=2+pc(w&ps[j])){kk=false;break;}if(!kk)continue;
     for(int j=0;j<39;j++)if(pc(w&g[j])>2-int(w>>j&1)){kk=false;break;}if(!kk)continue;
     ws.push_back(w);for(U t=w;t;t&=t-1)seen[low(t)]|=w;
    }
   }
  }
 }
 bool ok=true;for(int i=0;i<39;i++)for(int j=i;j<39;j++)if(B.req[i][j]&&!(seen[i]&bit(j)))ok=false;
 A remain;int s=ok?rkfree::filter(g,ws,remain,r,v):5;cout<<s<<" "<<ws.size()<<" "<<remain.size();for(U w:remain)cout<<" "<<w;cout<<"\n"<<flush;
}}
