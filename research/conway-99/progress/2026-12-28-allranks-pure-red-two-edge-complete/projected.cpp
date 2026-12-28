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
}
namespace sl {
using namespace std;
using U=unsigned long long;int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}U bit(int i){return U(1)<<i;}
using A=vector<U>;struct Sleeve{A z;array<U,6> links;};
bool valid(const A&B){int n=B.size();for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(B[i]&B[j])>2-int(B[i]>>j&1))return false;return true;}
vector<Sleeve> sleeves(const A&B,vector<U> cols,int r){
 vector<U> cand;for(U z:cols)if(z>>r&1)cand.push_back(z);int n=cand.size();
 int left[30][30];for(int i=0;i<30;i++)for(int j=0;j<30;j++)left[i][j]=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);
 vector<int> coreuse[1000];assert(n<1000);for(int k=0;k<n;k++)for(U a=cand[k];a;a&=a-1){int i=low(a);for(U d=cand[k]&((bit(i+1))-1);d;d&=d-1)coreuse[k].push_back(i*30+low(d));}
 A chosen;vector<Sleeve> out;array<U,6> links{};array<int,30> last{};last.fill(-1);for(int k=0;k<n;k++)for(U a=cand[k];a;a&=a-1)last[low(a)]=k;
 auto matching=[&](auto&&me,U todo)->void{
  if(!todo){
   A V=B;for(int i=0;i<6;i++){for(U a=chosen[i];a;a&=a-1)V[low(a)]|=bit(30+i);V.push_back(chosen[i]|links[i]);}
   if(valid(V))out.push_back({chosen,links});return;
  }
  int i=low(todo);U rem=todo^bit(i);for(U b=rem;b;b&=b-1){int j=low(b);if(pc(chosen[i]&chosen[j])>1)continue;links[i]=bit(30+j);links[j]=bit(30+i);me(me,rem^bit(j));links[i]=links[j]=0;}
 };
 vector<int> selected;vector<char>in(n);
 auto can=[&](int h){if(in[h])return false;for(int q:coreuse[h])if(!left[q/30][q%30])return false;for(int x:selected)if(pc(cand[x]&cand[h])>2)return false;return true;};
 auto emit=[&](){vector<int>s=selected;sort(s.begin(),s.end());chosen.clear();for(int k:s)chosen.push_back(cand[k]);U free=0;for(int i=0;i<6;i++)if(!pc(chosen[i]&B[r]))free|=bit(i);matching(matching,free);chosen.clear();};
 auto dfs2=[&](auto&&me)->void{
  if(selected.size()==6){for(int i=0;i<30;i++)if(left[max(i,r)][min(i,r)])return;emit();return;}
  vector<int> opts[30];for(int h=0;h<n;h++)if(can(h))for(U z=cand[h];z;z&=z-1)opts[low(z)].push_back(h);
  int pivot=-1,qty=0;unsigned long long best=~0ULL;
  for(int i=0;i<30;i++){int d=left[max(i,r)][min(i,r)];if(!d)continue;int m=opts[i].size();if(m<d||d>6-(int)selected.size())return;
   unsigned long long c=1;for(int j=1;j<=d;j++)c=c*(m-j+1)/j;
   if(c<best){best=c;pivot=i;qty=d;}}
  if(pivot<0)return;
  auto&choices=opts[pivot];
  auto sub=[&](auto&&next,int start,int d)->void{
   if(d==0){me(me);return;}
   for(int a=start;a+d<=static_cast<int>(choices.size());a++){int h=choices[a];if(!can(h))continue;
    for(int q:coreuse[h])--left[q/30][q%30];in[h]=1;selected.push_back(h);next(next,a+1,d-1);selected.pop_back();in[h]=0;for(int q:coreuse[h])++left[q/30][q%30];}
  };sub(sub,0,qty);
 };dfs2(dfs2);return out;

}
vector<U> core_bank(const A&B){bn::B42 b{};copy(B.begin(),B.end(),b.begin());auto F=bn::cells(b,bn::FP,bn::FM),G=bn::cells(b,bn::GP,bn::GM);
 vector<U> out;U bl[30]={};for(int i=0;i<30;i++)for(int j=0;j<30;j++)if(!(i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j])))bl[i]|=bit(j);
 for(U f:F)if((f&9)!=9)for(U g:G)if(((f^g)&9)==0){U z=f|g;bool ok=true;for(U m=z;m;m&=m-1)if(bl[low(m)]&z){ok=false;break;}
  if(ok)for(int i=0;i<30;i++)if(pc(B[i]&z)>2-int(z>>i&1)){ok=false;break;}
  if(ok)out.push_back(z);}
 return out;
}
}
namespace gr {using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;
struct Spec {
 const A &B;int n;int J,C,D;int np=0;bool neg=false,uncertain=false;int P[45]{};double H[45][45]{},L[45][45]{},piv[45]{},K[45][45]{},iv[45][45]{},sh[45][45]{};
 using Tabs=std::array<std::array<double,64>,8>; std::array<Tabs,45> vtab{},ytab{};double vbase[45]{},ybase[45]{};
 bool exactOK=false;long long DD=0,num[52][52]{},nrs[52]{},extra[52][52]{},esum[52]{};__int128 alls=0;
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
   table(co,ytab[u],ybase[u]);}exact_setup();
 }
 bool allowed(U w)const{
  if(neg)return false;if(uncertain)return true;if(exactOK)return exact_allowed(w);int t[8];for(int i=0;i<(n+5)/6;i++)t[i]=(w>>(6*i))&63;double u[46]={};double h=J+D;
  for(int i=0;i<np;i++){int j=P[i];double x=vbase[j];for(int b=0;b<(n+5)/6;b++)x+=vtab[j][b][t[b]];u[j]=-x;h-=(J+C*int(w>>j&1))*x;}u[n]=1;
  if(h< -1e-7&&witness(u,w,true))return false;
  for(int i=np;i<n;i++){int j=P[i];double y=ybase[j];for(int b=0;b<(n+5)/6;b++)y+=ytab[j][b][t[b]];
   if(std::abs(y)>1e-6){double x[46];for(int k=0;k<=n;k++)x[k]=u[k];double a=-(std::max(0.,h)+2)/(2*y);x[j]=a;
    for(int k=0;k<np;k++)x[P[k]]-=a*sh[j][P[k]];if(witness(x,w,true))return false;}}
  return true;
 }
};}

namespace p7g {
using namespace std;using sl::A;using sl::U;using sl::bit;using sl::low;using sl::pc;
int red(int v){return (v%7+7)%7;}int iv(int x){static const int l[]={0,1,4,5,2,3,6};return l[x];}
struct Col{U w;int c,sz,sum;array<unsigned char,52>a{};};
bool filter(const A&b,vector<A>&dom){int n=b.size(),nc=dom.size();if(n<38)return true;
 int m[52][52]{},a[52][52]{},P[52]{},r=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=m[i][j]=red(1+27*(i==j)-9*int(b[i]>>j&1));
 for(int j=0;j<n;j++){int t=r;while(t<n&&!a[t][j])t++;if(t==n)continue;for(int h=j;h<n;h++)swap(a[t][h],a[r][h]);int k=iv(a[r][j]);for(int h=j;h<n;h++)a[r][h]=red(a[r][h]*k);
  for(int i=r+1;i<n;i++){int d=a[i][j];if(d)for(int h=j;h<n;h++)a[i][h]=red(a[i][h]-d*a[r][h]);}P[r++]=j;}
 if(r>38)return false;if(r<37)return true;int q[52][104]{},eye[52][52]{},sum[52]{},Null[52][52]{},tot[52]{};bool isP[52]{};
 for(int i=0;i<r;i++){isP[P[i]]=true;for(int j=0;j<r;j++)q[i][j]=m[P[i]][P[j]];q[i][r+i]=1;}
 for(int j=0;j<r;j++){int t=j;while(t<r&&!q[t][j])t++;assert(t<r);for(int h=0;h<2*r;h++)swap(q[t][h],q[j][h]);int x=iv(q[j][j]);for(int h=0;h<2*r;h++)q[j][h]=red(q[j][h]*x);
  for(int i=0;i<r;i++)if(i!=j){int d=q[i][j];if(d)for(int h=0;h<2*r;h++)q[i][h]=red(q[i][h]-d*q[j][h]);}}
 for(int j=0;j<r;j++)for(int k=0;k<r;k++){eye[P[j]][P[k]]=q[j][r+k];sum[P[j]]+=q[j][r+k];}
 for(int i=0;i<n;i++)if(!isP[i])for(int j=0;j<r;j++){int v=0;for(int k=0;k<r;k++)v+=m[i][P[k]]*q[k][r+j];Null[i][P[j]]=red(v);tot[i]+=Null[i][P[j]];}
 vector<Col>cols;vector<vector<int>> ids(nc);int forms=3;
 for(int ci=0;ci<nc;ci++){int ff=0;for(U z:dom[ci]){bool ok=true;for(int i=0;i<n;i++)if(!isP[i]){int v=tot[i];for(U a=z;a;a&=a-1)v-=2*Null[i][low(a)];if(red(v)!=red(1-2*int(z>>i&1))){ok=false;break;}}if(!ok)continue;
   Col c;c.w=z;c.c=ci;c.sum=0;for(int k=0;k<r;k++){int l=P[k],v=sum[l];for(U a=z;a;a&=a-1)v-=2*eye[l][low(a)];c.a[l]=red(v);c.sum+=c.a[l];}
   int v=-c.sum;for(U a=z;a;a&=a-1)v+=2*c.a[low(a)];c.sz=red(v);if(r==38&&c.sz)continue;
   ff|=c.sz==0?3:(c.sz==1||c.sz==2||c.sz==4?1:2);ids[ci].push_back(cols.size());cols.push_back(c);}
  if(ids[ci].empty())return false;forms&=ff;if(!forms)return false;}
 for(auto &q:dom)q.clear();for(auto&z:cols){int f=z.sz==0?3:(z.sz==1||z.sz==2||z.sz==4?1:2);if(!(f&forms))continue;bool ok=true;
  for(int k=0;k<nc;k++)if(k!=z.c){bool can=false;for(int j:ids[k]){const auto&w=cols[j];int nc=pc(w.w&z.w);if(nc>2)continue;int a=z.sum;for(U u=w.w;u;u&=u-1)a-=2*z.a[low(u)];int k=red(z.sz*w.sz),g=red(1-a),h=red(6-a);
    if(red(g*g)==k||(nc<=1&&red(h*h)==k)){can=true;break;}}if(!can){ok=false;break;}}
  if(ok)dom[z.c].push_back(z.w);}
 for(auto&v:dom)if(v.empty())return false;return true;
}}


namespace arc {
using namespace std;using sl::A;using sl::U;using sl::bit;using sl::pc;using sl::low;
bool use7=true;using I=__int128;
struct V{U z,ban,need1,need2; array<long long,46> yma{};I sy=0,rem=0;};
bool test(const A&b,vector<A>&dom,const gr::Spec&sp){int n=b.size(),c=dom.size();assert(c==99-n&&c<=63);
 U cannotDouble[52]{},under2=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){int g=i==j?14-pc(b[i]):2-int(b[i]>>j&1)-pc(b[i]&b[j]);if(g<2)cannotDouble[i]|=bit(j);if(i==j&&g<2)under2|=bit(i);}
 vector<V>vs;vector<vector<int>>idx(c);bool ex=sp.exactOK;
 for(int j=0;j<c;j++)for(U z:dom[j]){V a{};a.z=z;
  for(int i=0;i<n;i++){int need=2-int(z>>i&1)-pc(z&b[i]);if(!need)a.ban|=bit(i);else if(need==1)a.need1|=bit(i);else{assert(need==2);a.need2|=bit(i);}}
  if(ex){
   for(int i=0;i<n;i++){I q=sp.nrs[i];for(U h=z;h;h&=h-1)q-=(I)9*sp.num[i][low(h)];
    assert(q>=-I(100000000000000000LL)&&q<=I(100000000000000000LL));a.yma[i]=(long long)q;a.sy+=q;}
   I v=a.sy;for(U h=z;h;h&=h-1)v-=(I)9*a.yma[low(h)];if(v>I(28)*sp.DD)continue;
   // If the projected norm is negative, then the old pivot was not PSD, impossible in any realization.
   if(v<0)return false;a.rem=I(28)*sp.DD-v;
  }idx[j].push_back(vs.size());vs.push_back(a);
 }
 int nv=vs.size();if(nv>9000)return true; // no pruning if proposed pair table is too large
 for(auto&q:idx)if(q.empty())return false;
 vector<unsigned char>pair((size_t)nv*nv);
 for(int j=0;j<c;j++)for(int k=j+1;k<c;k++)for(int li:idx[j])for(int ri:idx[k]){
  auto&v=vs[li];auto&w=vs[ri];U s=v.z&w.z;int t=pc(s);if(t>2||(s&under2))continue;if(t==2&&((cannotDouble[low(s)]&s)!=0))continue;
  int p=1;if(t<2&&!(v.ban&w.z)&&!(w.ban&v.z))p|=2;
  if(ex){I bil=v.sy;for(U h=w.z;h;h&=h-1)bil-=I(9)*v.yma[low(h)];
   I cap=v.rem*w.rem,lim=I(28)*sp.DD;
   for(int k=0;k<2;k++)if(p&(1<<k)){I z=I(k?-8:1)*sp.DD-bil;if(z>lim||z< -lim||z*z>cap)p^=1<<k;}}
  pair[(size_t)li*nv+ri]=pair[(size_t)ri*nv+li]=(unsigned char)p;
 }
 for(int j=0;j<c;j++){A v;
  for(int li:idx[j]){const V&z=vs[li];int deg=14-pc(z.z);if(deg<0)continue;U yes[52]{},any=0,forced=0,must[64]{};bool ok=true;
   for(int h=0;h<c;h++)if(h!=j){U station=0,intersection=bit(n)-1;unsigned char p=0;
    for(int ri:idx[h]){int val=pair[(size_t)li*nv+ri];p|=val;if(val&2){station|=vs[ri].z;intersection&=vs[ri].z;}}
    if(!p){ok=false;break;}if(p&2)any|=bit(h);if(p==2){forced|=bit(h);must[h]|=intersection;}
    for(U x=station;x;x&=x-1)yes[low(x)]|=bit(h);
   }
   if(!ok||pc(any)<deg)continue;U mustcell=(pc(any)==deg?any:forced);
   for(U s=z.need1|z.need2;s;s&=s-1){int k=low(s),need=(z.need1>>k&1)?1:2;int count=pc(yes[k]);if(count<need){ok=false;break;}
    if(count==need){mustcell|=yes[k];for(U a=yes[k];a;a&=a-1)must[low(a)]|=bit(k);}}
   if(!ok||pc(mustcell)>deg)continue;
   int load[52]{};for(U y=mustcell;y;y&=y-1){int h=low(y);if(!must[h])continue;bool found=false;
    for(int ri:idx[h])if((pair[(size_t)li*nv+ri]&2)&&((vs[ri].z&must[h])==must[h])){found=true;break;}
    if(!found){ok=false;break;}for(U u=must[h];u;u&=u-1){int i=low(u);if(++load[i]>(z.need1>>i&1)+2*int(z.need2>>i&1))ok=false;}}
   if(ok)v.push_back(z.z);
  }if(v.empty())return false;dom[j]=move(v);
 }return true;
}
}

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
int dp=2,lim=500,used=0;bool dump=false,lost=false;long long visits[9]{},leaves[9]{},whole[9]{},menus[9]{},mom[9]{};vector<U> path;
void rec(const A&b,const DS&ds,int depth){
 if(lost)return;visits[depth]++;int n=b.size();if(depth==dp){lost=true;leaves[depth]++;
  if(dump){cout<<"L "<<depth;for(auto w:path)cout<<" "<<w;cout<<" "<<n;for(auto w:b)cout<<" "<<w;int nm=0;for(auto&c:ds)nm+=c.size();cout<<" "<<nm;for(auto&c:ds)for(auto w:c)cout<<" "<<w;cout<<"\n";}return;}
 int idx=0;for(int i=1;i<ds.size();i++)if(ds[i].size()<ds[idx].size())idx=i;
 for(U z:ds[idx]){if(lost)return;if(++used>lim){lost=true;return;}A c=b;for(U a=z;a;a&=a-1)c[low(a)]|=bit(n);c.push_back(z);Board B(c);
  if(B.sp.neg){whole[depth]++;continue;}DS d;
  bool possible=true;for(int j=0;j<ds.size();j++)if(j!=idx){A arr;
   for(U w:ds[j])for(U nw:{w,w|bit(n)})if(B.allowed(nw))arr.push_back(nw);
   if(arr.empty()){possible=false;break;}d.push_back(std::move(arr));}
  if(!possible){menus[depth]++;continue;}if(!B.moments(d)||(arc::use7&&!p7g::filter(c,d))||!arc::test(c,d,B.sp)||!B.moments(d)){mom[depth]++;continue;}
  path.push_back(z);rec(c,d,depth+1);path.pop_back();}
}
}
namespace gr {using namespace std;using sl::A;using sl::U;using sl::low;using sl::pc;using sl::bit;struct Grid{static constexpr int nn=36, cc=63; int r;A B;vector<A>C;int req[nn][nn]{};U ban[nn]{};array<A,cc> cur;map<U,int> idx;
Grid(const A&b,const sl::Sleeve&s,int root,const A&base):r(root),B(b){
 for(int i=0;i<6;i++){U z=s.z[i];for(U a=z;a;a&=a-1)B[low(a)]|=bit(30+i);B.push_back(z|s.links[i]);}
 assert(B.size()==36&&pc(B[r])==14); for(int i=0;i<nn;i++)for(int j=0;j<nn;j++){int a=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);assert(a>=0);req[i][j]=a;if(!a)ban[i]|=bit(j);}
 for(U a=B[r];a;a&=a-1)for(U d=a&(a-1);d;d&=d-1){int i=low(a),j=low(d);int rem=req[i][j];assert(rem<=1);if(rem){U cell=bit(i)|bit(j);int k=idx.size();idx[cell]=k;}}
 assert(idx.size()==63);array<A,3> subsets;for(U v=0;v<64;v++)if(pc(v)<3)subsets[pc(v)].push_back(v<<30);
 for(U z:base)if(!(z>>r&1)){U fixed=z&B[r];int k=2-pc(fixed);if(k<0)continue;
  U bl=0;for(U a=z;a;a&=a-1)bl|=ban[low(a)]; if(bl&z)continue;
  for(U v:subsets[k]){if(bl&v)continue;U w=z|v;bool good=true;
   for(U a=v;a;a&=a-1)if(ban[low(a)]&w){good=false;break;}if(!good)continue;
   for(int i=0;i<nn;i++)if(pc(B[i]&w)>2-int(w>>i&1)){good=false;break;}if(!good)continue;
   U cell=fixed|v;auto it=idx.find(cell);assert(it!=idx.end());cur[it->second].push_back(w);}
 }
}
bool moments(array<A,cc>&dom){
 U lo[nn][nn]{},hi[nn][nn]{};
 for(int c=0;c<cc;c++){if(dom[c].empty())return false; U v=(U(1)<<nn)-1;for(U w:dom[c]){
   v&=w;for(U a=w;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)hi[i][low(z)]|=bit(c);}
  }for(U a=v;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)lo[i][low(z)]|=bit(c);}}
 U must[cc]{},other[cc][nn]{};for(int i=0;i<nn;i++)for(int j=i;j<nn;j++){U a=hi[i][j],b=lo[i][j];int u=pc(a),l=pc(b),g=req[i][j];if(l>g||u<g)return false;
  if(l==u)continue;
  if(g==u)for(U z=a^b;z;z&=z-1)must[low(z)]|=bit(i)|bit(j);
  if(g==l)for(U z=a^b;z;z&=z-1)other[low(z)][i]|=bit(j);}
 for(int c=0;c<cc;c++){auto&d=dom[c];int m=0;for(U w:d){
  if((must[c]&w)!=must[c])continue;bool ok=true;for(U a=w;a;a&=a-1)if(other[c][low(a)]&w){ok=false;break;}
  if(ok)d[m++]=w;}d.resize(m);if(!m)return false;}return true;
}
int count(const array<A,cc>&ds){int n=0;for(auto&d:ds)n+=d.size();return n;}
bool viable(array<A,cc>&ds,bool pair){assert(!pair);for(;;){int a=count(ds);if(!moments(ds))return false;if(count(ds)==a)return true;}}
};}
namespace ag {
using namespace std;using sl::A;using sl::U;
bool test(const A&b,const vector<sl::Sleeve>&ss,int r,const A&cols,int &cost,int &n0){
 cost=n0=0;for(auto &v:ss){
  gr::Grid g(b,v,r,cols);gr::Spec sp(g.B);if(sp.neg)continue;bool failed=false;
  for(auto&cell:g.cur){cell.erase(remove_if(cell.begin(),cell.end(),[&](U w){return !sp.allowed(w);}),cell.end());if(cell.empty()){failed=true;break;}}
  if(failed||!g.viable(g.cur,false))continue;n0++;
  ad::DS ds(g.cur.begin(),g.cur.end());if(!arc::test(g.B,ds,sp))continue;ad::lost=false;ad::used=0;ad::path.clear();ad::rec(g.B,ds,0);cost+=ad::used;if(ad::lost)return false;
 }return true;}
}
int main(int argc,char**argv){using namespace std;ad::dp=argc>1?atoi(argv[1]):6;ad::lim=argc>2?atoi(argv[2]):500;arc::use7=argc>4?atoi(argv[4]):1;int both=argc>3?atoi(argv[3]):1;string tag;
 while(cin>>tag){sl::A b(30);for(auto&v:b)cin>>v;auto cols=sl::core_bank(b);auto f=sl::sleeves(b,cols,0),g=sl::sleeves(b,cols,3);int r=f.size()<=g.size()?0:3,c=0,m=0,ca=0,ma=0;
  bool result=ag::test(b,r?g:f,r,cols,c,m);if(!result&&both){r=3-r;result=ag::test(b,r?g:f,r,cols,ca,ma);}
  cout<<int(result)<<" "<<r<<" "<<f.size()<<" "<<g.size()<<" "<<c<<" "<<m<<" "<<ca<<" "<<ma<<"\n"<<flush;}
}

