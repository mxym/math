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
namespace lpgrid {
using sl::U;using sl::A;using sl::pc;using sl::bit;using sl::low;using namespace std;
bool screen(vector<U>& out,const A&g,const U*P,const U*N,const U*test,int r){
 int nv=g.size(),nc=99-nv;map<U,int>idx;
 for(U a=g[r];a;a&=a-1)for(U b=a&(a-1);b;b&=b-1){int i=low(a),j=low(b);int t=2-int(g[i]>>j&1)-pc(g[i]&g[j]);if(t){assert(t==1);U m=bit(i)|bit(j);int c=idx.size();idx[m]=c;}}
 assert(idx.size()==nc);
 ad::Board B(g);gr::Spec Q(g,-2,11,44);if(B.sp.neg||Q.neg){out.clear();return false;}
 vector<vector<U>>d(nc);for(U w:out)if(B.sp.allowed(w)&&Q.allowed(w)){assert(idx.count(w&g[r]));d[idx[w&g[r]]].push_back(w);}
 struct Row{U a,f;int val;};vector<Row>rows;for(int i=0;i<nv;i++){
  rows.push_back({bit(i),0,14-pc(g[i])});
  for(int j=0;j<i;j++)rows.push_back({bit(i)|bit(j),0,2-int(g[i]>>j&1)-pc(g[i]&g[j])});
  for(int s=0;s<4;s++){int v=int(P[s]>>i&1)-int(N[s]>>i&1);int tar=(s<2?4:2)+4*v+pc(g[i]&P[s])-pc(g[i]&N[s]);if(test[s])rows.push_back({bit(i),test[s],tar});else if(tar){out.clear();return false;}}
 }
 bool change=true;while(change){
  change=false;
  for(Row R:rows){int L=0,H=0;vector<int>opt;
   auto pays=[&](U h){return (h&R.a)==R.a&&(!R.f||(h&R.f));};
   for(int c=0;c<nc;c++){bool a=0,b=0;for(U w:d[c]){if(pays(w))a=true;else b=true;if(a&&b)break;}if(!a&&!b){out.clear();return false;}if(a){H++;if(!b)L++;else opt.push_back(c);}}
   if(L>R.val||H<R.val){out.clear();return false;}if(L==H|| (L<R.val&&H>R.val))continue;
   bool want=R.val==H;for(int c:opt){auto&m=d[c];size_t prev=m.size();m.erase(remove_if(m.begin(),m.end(),[&](U w){return pays(w)!=want;}),m.end());if(prev!=m.size())change=true;}
  }
 }
 out.clear();for(auto& cell:d)out.insert(out.end(),cell.begin(),cell.end());return true;
}
}

#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;using U=unsigned long long;
int pc(U m){return __builtin_popcountll(m);}int low(U m){return __builtin_ctzll(m);}U bit(int i){return U(1)<<i;}
int main(){string tag;vector<U>basis;vector<U>ss[3];for(int q=0;q<128;q++)if(pc(q)<=2)ss[pc(q)].push_back(q);
while(cin>>tag){if(tag=="m"){int n;cin>>n;basis.resize(n);for(auto&h:basis)cin>>h;continue;}
 int u,v;U P[4],N[4],test[4],G[33],ban[33]={};
 cin>>u>>v;for(int i=0;i<4;i++)cin>>P[i]>>N[i]>>test[i];for(U &x:G)cin>>x;
 for(int i=0;i<33;i++)for(int j=0;j<33;j++){int cap=i==j?14-pc(G[i]):2-int(G[i]>>j&1)-pc(G[i]&G[j]);if(cap<0)abort();if(cap==0)ban[i]|=bit(j);}
 vector<U>out;
 for(U h:basis){U block=0;bool ok=true;for(U t=h;t;t&=t-1){int j=low(t);if(ban[j]&h){ok=false;break;}block|=ban[j];}if(!ok)continue;
 int d=2-pc(h&G[u]);if(d<0||d>2)continue;
 for(U q:ss[d]){U zz=q<<26,w=zz|h;if(zz&block)continue;bool good=true;for(U t=zz;t;t&=t-1)if(ban[low(t)]&zz){good=false;break;}if(!good)continue;
  for(int i=0;i<33;i++)if(pc(w&G[i])>2-int(w>>i&1)){good=false;break;}if(!good)continue;
  for(int i=0;i<4;i++){int s=i<2?4:2;int val=(w&test[i])?-1:0;int pos=pc(w&P[i]),neg=pc(w&N[i]);if(neg>s+4*val+pos||(test[i]==0&&neg!=s+pos)){good=false;break;}
   if(i<2&&val<0)for(U t=w&N[i];t;t&=t-1)if(G[low(t)]&w&N[i]){good=false;break;}
  }if(good)out.push_back(w);
 }
 }
 lpgrid::screen(out,sl::A(G,G+33),P,N,test,u); cout<<out.size();for(U w:out)cout<<" "<<w;cout<<"\n"<<flush;
}}

