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
#include <memory>
#include <cmath>
#include <cstdio>
#include <unordered_map>
#include <sstream>
#include <cstdlib>
namespace sl {using U=unsigned long long;using A=std::vector<U>;int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}U bit(int i){return U(1)<<i;}}
namespace gr {using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;
struct Spec {
 const A &B;int n;int J,C,D;int np=0;bool neg=false,uncertain=false;int P[60]{};double H[60][60]{},L[60][60]{},piv[60]{},K[60][60]{},iv[60][60]{},sh[60][60]{};
 using Tabs=std::array<std::array<double,64>,10>; std::array<Tabs,60> vtab{},ytab{};double vbase[60]{},ybase[60]{};
 bool exactOK=false;long long DD=0,num[61][61]{},nrs[61]{},extra[61][61]{},esum[61]{};__int128 alls=0;
 void exact_setup(){
  if(J!=1||C!=-9||D!=27||neg||uncertain||np==0)return;
  long double pot=9;for(int k=0;k<np;k++)pot*=static_cast<long double>(piv[k])/9;
  if(!std::isfinite(pot)||pot<.51||pot>2e14)return;long long base=std::llround(pot);
  for(int correction:{0,-1,1,-2,2}){
   long long u=9*(base+correction);if(u<=0)continue;bool pass=true;int nmax=0;
   for(int j=0;j<np&&pass;j++)for(int k=0;k<np;k++){int i=P[j],h=P[k];double val=iv[i][h]*u;
    if(!std::isfinite(val)||std::abs(val)>1e14){pass=false;break;}num[i][h]=std::llround(val);}
   if(!pass)continue;
   for(int j=0;j<np;j++){int i=P[j];long long s=0;for(int k=0;k<np;k++)s+=num[i][P[k]];nrs[i]=s;}
   for(int j=0;j<np&&pass;j++)for(int k=0;k<np;k++){int i=P[j],h=P[k];
    if(num[i][h]!=num[h][i]){pass=false;break;}__int128 v=(__int128)27*num[i][h]+nrs[h];for(U a=B[i];a;a&=a-1)v-=(__int128)9*num[low(a)][h];
    if(v!=(i==h?u:0)){pass=false;break;}}
   if(!pass)continue;
   for(int k=np;k<n&&pass;k++){int i=P[k];esum[i]=0;
    for(int j=0;j<np;j++){int h=P[j];__int128 v=nrs[h];for(U a=B[i];a;a&=a-1)v-=(__int128)9*num[low(a)][h];
     if(v< -(__int128)1e17||v>(__int128)1e17){pass=false;break;}extra[i][h]=(long long)v;esum[i]+=extra[i][h];}
    if(!pass)break;
    for(int j=0;j<n;j++){__int128 expected=(__int128)u*(long long)K[i][j],value=esum[i];for(U a=B[j];a;a&=a-1)value-=(__int128)9*extra[i][low(a)];
     // Only test the old null-block rows; in pivot columns the 27*I term also enters.
     if(j==P[k]){}bool isP=false;for(int t=0;t<np;t++)if(P[t]==j)isP=true;if(isP)continue;
     if(value!=expected){pass=false;break;}}}
   if(!pass)continue;alls=0;for(int k=0;k<np;k++)alls+=nrs[P[k]];DD=u;exactOK=true;return;
  }
 }
 bool exact_allowed(U w)const{
  __int128 z=alls;for(U a=w;a;a&=a-1){int i=low(a);z-=(__int128)18*nrs[i];z+=(__int128)81*num[i][i];for(U d=a&(a-1);d;d&=d-1)z+=(__int128)162*num[i][low(d)];}
  if(z>(__int128)28*DD)return false;
  for(int k=np;k<n;k++){int i=P[k];__int128 v=esum[i];for(U a=w;a;a&=a-1)v-=(__int128)9*extra[i][low(a)];if(v!=(__int128)DD*(1-9*int(w>>i&1)))return false;}
  return true;
 }

 bool witness(const double x[],U adj,bool extra)const{
  int N=n+extra;double ma=0;for(int i=0;i<N;i++){if(!std::isfinite(x[i]))return false;ma=std::max(ma,std::abs(x[i]));}if(!(ma>0&&std::isfinite(ma)))return false;
  for(int scale:{1000,100000,10000000}){long long w[61],sum=0;__int128 Q=0;for(int i=0;i<N;i++){double val=x[i]/ma*scale;if(!std::isfinite(val)||std::abs(val)>scale)return false;w[i]=std::llround(val);if(w[i]<-scale||w[i]>scale)return false;sum+=w[i];Q+=(__int128)D*w[i]*w[i];}
   Q+=(__int128)J*sum*sum;for(int i=0;i<n;i++)for(U a=B[i]&((U(1)<<i)-1);a;a&=a-1)Q+=(__int128)2*C*w[i]*w[low(a)];
   if(extra)for(U a=adj;a;a&=a-1)Q+=(__int128)2*C*w[n]*w[low(a)];if(Q<0)return true;}
  return false;
 }
 Spec(const A &b,int j=1,int c=-9,int d=27):B(b),n(b.size()),J(j),C(c),D(d){
  assert(n<=58);for(int i=0;i<n;i++){P[i]=i;for(int k=0;k<n;k++)H[i][k]=K[i][k]=J+D*(i==k)+C*int(B[i]>>k&1);}
  for(int t=0;t<n;t++){int pick=t;for(int a=t;a<n;a++)if(H[P[a]][P[a]]>H[P[pick]][P[pick]])pick=a;
   int bad=-1;for(int a=t;a<n;a++)if(H[P[a]][P[a]]< -1e-7){bad=a;break;}
   if(bad!=-1||H[P[pick]][P[pick]]<1e-7){
    double x[61]={};bool has=false;if(bad!=-1){x[P[bad]]=1;has=true;}else{
     int u=-1,v=-1;double ma=0;for(int a=t;a<n;a++)for(int b=t;b<a;b++)if(std::abs(H[P[a]][P[b]])>ma){u=P[a];v=P[b];ma=std::abs(H[u][v]);}
     if(ma>1e-7){x[u]=1;x[v]=H[u][v]>0?-1:1;has=true;}}
    if(has){for(int a=t-1;a>=0;a--){int v=P[a];for(int b=a+1;b<n;b++)x[v]-=L[P[b]][a]*x[P[b]];}neg=witness(x,0,false);if(!neg)uncertain=true;}
    break;}
   std::swap(P[t],P[pick]);int i=P[t];double tau=piv[t]=H[i][i];for(int a=t+1;a<n;a++)L[P[a]][t]=H[P[a]][i]/tau;
   for(int a=t+1;a<n;a++)for(int b=t+1;b<=a;b++){int u=P[a],v=P[b];H[u][v]=H[v][u]=H[u][v]-L[u][t]*L[v][t]*tau;}np++;
  }
  if(neg||uncertain)return;
  for(int k=0;k<np;k++){double a[60]={};a[P[k]]=1;
   for(int i=0;i<np;i++){int u=P[i];for(int t=0;t<i;t++)a[u]-=L[u][t]*a[P[t]];}
   for(int i=0;i<np;i++)a[P[i]]/=piv[i];
   for(int i=np-1;i>=0;i--){int u=P[i];for(int t=i+1;t<np;t++)a[u]-=L[P[t]][i]*a[P[t]];}
   for(int i=0;i<np;i++)iv[P[i]][P[k]]=a[P[i]];
  }
  auto table=[&](const double coef[60],Tabs&tab,double&base){base=0;for(int i=0;i<n;i++)base+=J*coef[i];
   for(int a=0;a<(n+5)/6;a++){tab[a][0]=0;for(int x=1;x<64;x++)tab[a][x]=tab[a][x&(x-1)]+(6*a+low(x)<n?C*coef[6*a+low(x)]:0.);}};
  for(int i=0;i<np;i++){int u=P[i];table(iv[u],vtab[u],vbase[u]);}
  for(int i=np;i<n;i++){int u=P[i];double co[61]{};co[u]=1;
   for(int j=0;j<np;j++){int v=P[j];for(int k=0;k<np;k++)sh[u][v]+=iv[v][P[k]]*K[P[k]][u];co[v]=-sh[u][v];}
   table(co,ytab[u],ybase[u]);}exact_setup();
 }
 bool allowed(U w)const{
  if(neg)return false;if(uncertain)return true;if(exactOK)return exact_allowed(w);int t[10];for(int i=0;i<(n+5)/6;i++)t[i]=(w>>(6*i))&63;double u[61]={};double h=J+D;
  for(int i=0;i<np;i++){int j=P[i];double x=vbase[j];for(int b=0;b<(n+5)/6;b++)x+=vtab[j][b][t[b]];u[j]=-x;h-=(J+C*int(w>>j&1))*x;}u[n]=1;
  if(h< -1e-7&&witness(u,w,true))return false;
  for(int i=np;i<n;i++){int j=P[i];double y=ybase[j];for(int b=0;b<(n+5)/6;b++)y+=ytab[j][b][t[b]];
   if(std::abs(y)>1e-6){double x[61];for(int k=0;k<=n;k++)x[k]=u[k];double a=-(std::max(0.,h)+2)/(2*y);x[j]=a;
    for(int k=0;k<np;k++)x[P[k]]-=a*sh[j][P[k]];if(witness(x,w,true))return false;}}
  return true;
 }
};}

using U=sl::U;using V=sl::A;
int panel(int r,const V&C,const V&base,V&left,int n0){
 using sl::pc;using sl::bit;using sl::low;int n=C.size(),ds=99-n;assert(n0>=28&&n0<=n&&n<48);int G[48][48]{};U ban[48]{};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){int g=i==j?14-pc(C[i]):2-int(C[i]>>j&1)-pc(C[i]&C[j]);assert(g>=0);G[i][j]=g;if(!g)ban[i]|=bit(j);}assert(pc(C[r])==14);
 std::map<U,int>cell;for(U a=C[r];a;a&=a-1)for(U b=a&(a-1);b;b&=b-1)if(G[low(a)][low(b)]){assert(G[low(a)][low(b)]==1);int k=cell.size();cell[(a&-a)|(b&-b)]=k;}
 assert(cell.size()==ds);std::vector<V> opts(ds),sub(3);for(U u=0;u<bit(n-n0);u++)if(pc(u)<=2)sub[pc(u)].push_back(u<<n0);
 gr::Spec k(C);if(k.neg)return 1;gr::Spec plus(C,-2,11,44);if(plus.neg)return 1;
 for(U s:base){if(s>>r&1)continue;U fixed=s&C[r];int q=2-pc(fixed);if(q<0)continue;for(U v:sub[q]){U u=s|v;bool ok=true;
  for(U a=u;a;a&=a-1)if(ban[low(a)]&u){ok=false;break;}if(!ok)continue;
  for(int i=0;i<n;i++)if(pc(C[i]&u)>2-int(u>>i&1)){ok=false;break;}if(!ok||!k.allowed(u)||!plus.allowed(u))continue;
  auto it=cell.find(fixed|v);assert(it!=cell.end());opts[it->second].push_back(u);}}
 using Z=unsigned __int128;auto pop=[](Z u){return __builtin_popcountll((U)u)+__builtin_popcountll((U)(u>>64));};
 for(;;){Z hi[48][48]{},lo[48][48]{};int begin=0;for(int c=0;c<ds;c++){auto&q=opts[c];if(q.empty())return 2;U common=bit(n)-1;begin+=q.size();for(U u:q){common&=u;for(U f=u;f;f&=f-1){int i=low(f);for(U h=f;h;h&=h-1)hi[i][low(h)]|=Z(1)<<c;}}for(U f=common;f;f&=f-1){int i=low(f);for(U h=f;h;h&=h-1)lo[i][low(h)]|=Z(1)<<c;}}
  std::vector<std::pair<int,U>> must[72],avoid[72];
  for(int i=0;i<n;i++)for(int j=i;j<n;j++){Z can=hi[i][j],yes=lo[i][j];int u=pop(can),l=pop(yes),g=G[i][j];if(g>u||g<l)return 3;if(u==l||g!=u&&g!=l)continue;for(int c=0;c<ds;c++)if((can^yes)>>c&1){if(g==u)must[c].emplace_back(i,bit(i)|bit(j));if(g==l)avoid[c].emplace_back(i,bit(i)|bit(j));}}
  int after=0;for(int c=0;c<ds;c++){auto&q=opts[c];int j=0;for(U u:q){bool ok=true;for(auto [i,t]:must[c])if((u&t)!=t){ok=false;break;}if(!ok)continue;for(auto [i,t]:avoid[c])if((u&t)==t){ok=false;break;}if(ok)q[j++]=u;}q.resize(j);if(!j)return 3;after+=j;}
  if(after==begin)break;}
 for(auto&s:opts)left.insert(left.end(),s.begin(),s.end());return 0;
}
namespace ad {
using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;using DS=vector<A>;
struct Board{
 int n;const A&B;U ban[60]{};int req[60][60]{};gr::Spec sp;
 Board(const A&b):n(b.size()),B(b),sp(b){assert(n<58);for(int i=0;i<n;i++)for(int j=0;j<n;j++){int v=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);assert(v>=0);req[i][j]=v;if(!v)ban[i]|=bit(j);}}
 bool allowed(U w){for(U a=w;a;a&=a-1)if(ban[low(a)]&w)return false;for(int i=0;i<n;i++)if(pc(B[i]&w)>2-int(w>>i&1))return false;return sp.allowed(w);}
 bool moments(DS&dom){for(;;){
 using Z=unsigned __int128;auto cells=[](Z z){return __builtin_popcountll((U)z)+__builtin_popcountll((U)(z>>64));};auto clow=[](Z z){return (U)z?low((U)z):64+low((U)(z>>64));};Z lo[60][60]{},hi[60][60]{};int o=0;
 for(int c=0;c<dom.size();c++){if(dom[c].empty())return false;U v=bit(n)-1;o+=dom[c].size();for(U w:dom[c]){
  v&=w;for(U a=w;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)hi[i][low(z)]|=Z(1)<<c;}}
  for(U a=v;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)lo[i][low(z)]|=Z(1)<<c;}}
 U must[100]{},other[100][60]{};for(int i=0;i<n;i++)for(int j=i;j<n;j++){
  Z a=hi[i][j],b=lo[i][j];int u=cells(a),l=cells(b),g=req[i][j];if(l>g||u<g)return false;if(l==u)continue;
  if(g==u)for(Z z=a^b;z;z&=z-1)must[clow(z)]|=bit(i)|bit(j);
  if(g==l)for(Z z=a^b;z;z&=z-1)other[clow(z)][i]|=bit(j);}
 int now=0;
 for(int c=0;c<dom.size();c++){auto&d=dom[c];int m=0;for(U w:d){
  if((must[c]&w)!=must[c])continue;bool ok=true;for(U a=w;a;a&=a-1)if(other[c][low(a)]&w){ok=false;break;}
  if(ok)d[m++]=w;}d.resize(m);if(!m)return false;now+=m;}
 if(now==o)return true;}}
};
int dp=2,lim=500,used=0;bool dump=false,lost=false;long long visits[9]{},leaves[9]{},whole[9]{},menus[9]{},mom[9]{};vector<U> path;
void rec(const A&b,const DS&ds,int depth){
 if(lost)return;visits[depth]++;int n=b.size();if(depth==dp||n>=57){lost=true;leaves[depth]++;
  if(dump){cout<<"L "<<depth;for(auto w:path)cout<<" "<<w;cout<<" "<<n;for(auto w:b)cout<<" "<<w;int nm=0;for(auto&c:ds)nm+=c.size();cout<<" "<<nm;for(auto&c:ds)for(auto w:c)cout<<" "<<w;cout<<"\n";}return;}
 int idx=0;for(int i=1;i<ds.size();i++)if(ds[i].size()<ds[idx].size())idx=i;
 for(U z:ds[idx]){if(lost)return;if(++used>lim){lost=true;return;}A c=b;for(U a=z;a;a&=a-1)c[low(a)]|=bit(n);c.push_back(z);auto heap=std::make_unique<Board>(c);Board &B=*heap;
  if(B.sp.neg){whole[depth]++;continue;}DS d;
  bool possible=true;for(int j=0;j<ds.size();j++)if(j!=idx){A arr;
   for(U w:ds[j])for(U nw:{w,w|bit(n)})if(B.allowed(nw))arr.push_back(nw);
   if(arr.empty()){possible=false;break;}d.push_back(std::move(arr));}
  if(!possible){menus[depth]++;continue;}if(!B.moments(d)){mom[depth]++;continue;}
  path.push_back(z);rec(c,d,depth+1);path.pop_back();}
}
}

int main(int argc,char**argv){using namespace std;ad::dp=argc>1?atoi(argv[1]):5;ad::lim=argc>2?atoi(argv[2]):180;assert(ad::dp>=1&&ad::dp<=8);int r,n,m,n0;
 while(cin>>r>>n0>>n){V C(n);for(auto&v:C)cin>>v;cin>>m;V W(m);for(auto&v:W)cin>>v;V left;int st=panel(r,C,W,left,n0);
  if(st){cout<<st<<" 0\n"<<flush;continue;}map<U,V> bins;
  for(U w:left){U k=w&C[r];assert(sl::pc(k)==2);bins[k].push_back(w);}
  assert(bins.size()==99-n);ad::DS ds;for(auto &c:bins)ds.push_back(c.second);
  ad::lost=false;ad::used=0;ad::path.clear();ad::rec(C,ds,0);cout<<(ad::lost?0:4)<<" "<<ad::used<<"\n"<<flush;
 }}
