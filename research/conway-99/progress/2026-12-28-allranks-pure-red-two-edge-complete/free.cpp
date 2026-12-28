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
 auto dfs=[&](auto&&me,int k)->void{
  if(chosen.size()==6){for(int i=0;i<30;i++)if(left[max(i,r)][min(i,r)])return;U free=0;for(int i=0;i<6;i++)if(!pc(chosen[i]&B[r]))free|=bit(i);matching(matching,free);return;}
  if(int(chosen.size())+n-k<6)return;for(int i=0;i<30;i++)if(last[i]<k&&left[max(i,r)][min(i,r)])return;
  for(int h=k;h<n;h++){
   bool ok=true;for(int slot:coreuse[h])if(left[slot/30][slot%30]==0){ok=false;break;}if(!ok)continue;
   for(U x:chosen)if(pc(x&cand[h])>2){ok=false;break;}if(!ok)continue;
   for(int slot:coreuse[h])left[slot/30][slot%30]--;chosen.push_back(cand[h]);me(me,h+1);chosen.pop_back();for(int slot:coreuse[h])left[slot/30][slot%30]++;
  }
 };dfs(dfs,0);return out;
}
void onboard(const A&C);vector<U> rowsol[6];long long pn,fn;int cap=-1;bool dump=false;
void extend(A &B,const Sleeve&f,const Sleeve&g){
 A C=B;array<int,6> d,e;int L=0,R=0;
 for(int s=0;s<2;s++){auto&t=s?g:f;
  for(int k=0;k<6;k++){U z=t.z[k];int idx=30+6*s+k;
   C.push_back(z|(t.links[k]<<(6*s)));for(U b=z;b;b&=b-1)C[low(b)]|=bit(idx);
   int need=2-pc(B[s?0:3]&z);if(need<0)return;if(!s){d[k]=need;L+=need;}else{e[k]=need;R+=need;}}
 }
 if(L!=R||!valid(C))return;pn++;
 array<vector<U>,6> opts;
 for(int i=0;i<6;i++)for(U mask=0;mask<64;mask++)if(pc(mask)==d[i]){
  bool ok=true;int x=30+i;for(U u=mask;u;u&=u-1){int y=36+low(u);
   if(!e[y-36]||pc(C[x]&C[y])>1){ok=false;break;}
   for(int k=0;k<42;k++){if((C[x]>>k&1)&&pc(C[y]&C[k])>=2-int(C[y]>>k&1)){ok=false;break;}
    if((C[y]>>k&1)&&pc(C[x]&C[k])>=2-int(C[x]>>k&1)){ok=false;break;}}
   if(!ok)break;
  }
  if(ok)opts[i].push_back(mask);
 }
 array<int,6> ord={0,1,2,3,4,5};sort(ord.begin(),ord.end(),[&](int a,int b){return opts[a].size()<opts[b].size();});
 auto rec=[&](auto&&me,int k)->void{
  if(cap>=0&&fn>=cap)return;
  if(k==6){if(!valid(C))return;fn++;onboard(C);if(dump){cout<<"B";for(auto x:C)cout<<" "<<x;cout<<"\n";}return;}
  int i=ord[k];for(U m:opts[i]){
   bool ok=true;for(U u=m;u;u&=u-1)if(!e[low(u)])ok=false;if(!ok)continue;
   for(U u=m;u;u&=u-1){int j=low(u);C[30+i]|=bit(36+j);C[36+j]|=bit(30+i);e[j]--;}
   me(me,k+1);
   for(U u=m;u;u&=u-1){int j=low(u);C[30+i]^=bit(36+j);C[36+j]^=bit(30+i);e[j]++;}
  }
 };rec(rec,0);
}

struct Cache{array<double,30>p{};int id;};struct Head{
 double L[30][30]={},D[30]={};map<U,Cache> known;vector<vector<double>> rhs;bool valid=true;
 void init(const A&B,const vector<U>&cols){known.clear();rhs.clear();valid=true;
  for(int i=0;i<30;i++){for(int j=0;j<=i;j++){double v=1+27*(i==j)-9*int(B[i]>>j&1);
   for(int k=0;k<j;k++)v-=L[i][k]*L[j][k]*D[k];if(i!=j)L[i][j]=v/D[j];else{D[i]=v;L[i][i]=1;if(v<1e-7){valid=false;return;}}}}
  for(U z:cols)if(pc(z&9)==1){array<double,30> v{};for(int i=0;i<30;i++){
    v[i]=1-9*int(z>>i&1);for(int j=0;j<i;j++)v[i]-=L[i][j]*v[j];}
   for(int i=0;i<30;i++)v[i]/=D[i];for(int i=29;i>=0;i--)for(int j=i+1;j<30;j++)v[i]-=L[j][i]*v[j];
   int idx=known.size();known[z]={v,idx};}
  int n=known.size();rhs.assign(n,vector<double>(n));
  for(auto&kv:known)for(auto&lv:known){double v=0;for(int i=0;i<30;i++)v+=(1-9*int(kv.first>>i&1))*lv.second.p[i];rhs[kv.second.id][lv.second.id]=v;}
 }
 bool negative(const A&C){
  if(!valid)return false;double S[12][12]{},ll[12][12]{},dd[12]{};int ord[12];Cache* code[12];
  for(int i=0;i<12;i++){ord[i]=i;code[i]=&known.at(C[30+i]&((U(1)<<30)-1));}
  for(int i=0;i<12;i++)for(int j=0;j<12;j++)S[i][j]=1+27*(i==j)-9*int(C[30+i]>>(30+j)&1)-rhs[code[i]->id][code[j]->id];
  for(int t=0;t<12;t++){
   int pick=t,jalt=-1;double alt=0;
   for(int j=t;j<12;j++)if(S[ord[j]][ord[j]]>S[ord[pick]][ord[pick]])pick=j;
   for(int j=t;j<12;j++)if(S[ord[j]][ord[j]]< -1e-7){pick=j;break;}
   swap(ord[pick],ord[t]);int x=ord[t];double d=S[x][x];
   if(d>1e-7){
    dd[t]=d;for(int j=t+1;j<12;j++)ll[ord[j]][t]=S[ord[j]][x]/d;
    for(int j=t+1;j<12;j++)for(int k=t+1;k<=j;k++){
      int y=ord[j],w=ord[k];S[w][y]=S[y][w]=S[y][w]-ll[y][t]*ll[w][t]*d;}
    continue;
   }
   double vv[42]={},rs[12]={};rs[x]=1;
   if(d>=-1e-7){
    double best=0;int z=-1,w=-1;for(int j=t;j<12;j++)for(int k=t;k<j;k++)if(abs(S[ord[j]][ord[k]])>best){best=abs(S[ord[j]][ord[k]]);z=ord[j];w=ord[k];}
    if(z<0||best<=1e-7)return false;
    for(int j=t;j<12;j++)rs[ord[j]]=0;
    rs[z]=1;rs[w]=S[z][w]>0?-1:1;
   }
   for(int h=t-1;h>=0;h--){int y=ord[h];for(int k=h+1;k<12;k++)rs[y]-=ll[ord[k]][h]*rs[ord[k]];}
   for(int k=0;k<12;k++){vv[30+k]=rs[k];for(int h=0;h<30;h++)vv[h]-=code[k]->p[h]*rs[k];}
   double ma=0;for(double v:vv){if(!isfinite(v))return false;ma=max(ma,abs(v));}if(!(ma>0 && isfinite(ma)))return false;
   for(int sc:{1000,100000,10000000}){long long w[42],su=0;__int128 sq=0;
    for(int k=0;k<42;k++){double val=vv[k]/ma*sc;if(!isfinite(val)||abs(val)>sc)return false;w[k]=llround(val);if(w[k]<-sc||w[k]>sc)return false;su+=w[k];sq+=(__int128)27*w[k]*w[k];}
    sq+=(__int128)su*su;for(int k=0;k<42;k++)for(U m=C[k]&(bit(k)-1);m;m&=m-1)sq-=(__int128)18*w[k]*w[low(m)];
    if(sq<0)return true;}
   return false;
  }return false;
 }
} head;map<pair<int,int>,long long> stat;int bad=0;vector<A> opens;
vector<U> core_bank(const A&B){bn::B42 b{};copy(B.begin(),B.end(),b.begin());auto F=bn::cells(b,bn::FP,bn::FM),G=bn::cells(b,bn::GP,bn::GM);
 vector<U> out;U bl[30]={};for(int i=0;i<30;i++)for(int j=0;j<30;j++)if(!(i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j])))bl[i]|=bit(j);
 for(U f:F)if((f&9)!=9)for(U g:G)if(((f^g)&9)==0){U z=f|g;bool ok=true;for(U m=z;m;m&=m-1)if(bl[low(m)]&z){ok=false;break;}
  if(ok)for(int i=0;i<30;i++)if(pc(B[i]&z)>2-int(z>>i&1)){ok=false;break;}
  if(ok)out.push_back(z);}
 return out;
}
void run(const A&B){auto z=core_bank(B);auto f=sleeves(B,z,0),g=sleeves(B,z,3);
 head.init(B,z);stat.clear();opens.clear();bad=0;pn=fn=0;for(auto &v:f)for(auto&w:g)extend(const_cast<A&>(B),v,w);
 cout<<f.size()<<" "<<g.size()<<" "<<pn<<" "<<fn<<" "<<bad<<" "<<stat.size();for(auto&[key,v]:stat)cout<<" "<<key.first<<" "<<key.second<<" "<<v;
 cout<<"\n"<<flush;}

}
namespace gr {using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;
struct Spec {
 const A &B;int n;int J,C,D;int np=0;bool neg=false,uncertain=false;int P[52]{};double H[52][52]{},L[52][52]{},piv[52]{},K[52][52]{},iv[52][52]{},sh[52][52]{};
 using Tabs=std::array<std::array<double,64>,9>; std::array<Tabs,52> vtab{},ytab{};double vbase[52]{},ybase[52]{};
 bool witness(const double x[],U adj,bool extra)const{
  int N=n+extra;double ma=0;for(int i=0;i<N;i++){if(!std::isfinite(x[i]))return false;ma=std::max(ma,std::abs(x[i]));}if(!(ma>0&&std::isfinite(ma)))return false;
  for(int scale:{1000,100000,10000000}){long long w[53],sum=0;__int128 Q=0;for(int i=0;i<N;i++){double val=x[i]/ma*scale;if(!std::isfinite(val)||std::abs(val)>scale)return false;w[i]=std::llround(val);if(w[i]<-scale||w[i]>scale)return false;sum+=w[i];Q+=(__int128)D*w[i]*w[i];}
   Q+=(__int128)J*sum*sum;for(int i=0;i<n;i++)for(U a=B[i]&((U(1)<<i)-1);a;a&=a-1)Q+=(__int128)2*C*w[i]*w[low(a)];
   if(extra)for(U a=adj;a;a&=a-1)Q+=(__int128)2*C*w[n]*w[low(a)];if(Q<0)return true;}
  return false;
 }
 Spec(const A &b,int j=1,int c=-9,int d=27):B(b),n(b.size()),J(j),C(c),D(d){
  assert(n<=51);for(int i=0;i<n;i++){P[i]=i;for(int k=0;k<n;k++)H[i][k]=K[i][k]=J+D*(i==k)+C*int(B[i]>>k&1);}
  for(int t=0;t<n;t++){int pick=t;for(int a=t;a<n;a++)if(H[P[a]][P[a]]>H[P[pick]][P[pick]])pick=a;
   int bad=-1;for(int a=t;a<n;a++)if(H[P[a]][P[a]]< -1e-7){bad=a;break;}
   if(bad!=-1||H[P[pick]][P[pick]]<1e-7){
    double x[53]={};bool has=false;if(bad!=-1){x[P[bad]]=1;has=true;}else{
     int u=-1,v=-1;double ma=0;for(int a=t;a<n;a++)for(int b=t;b<a;b++)if(std::abs(H[P[a]][P[b]])>ma){u=P[a];v=P[b];ma=std::abs(H[u][v]);}
     if(ma>1e-7){x[u]=1;x[v]=H[u][v]>0?-1:1;has=true;}}
    if(has){for(int a=t-1;a>=0;a--){int v=P[a];for(int b=a+1;b<n;b++)x[v]-=L[P[b]][a]*x[P[b]];}neg=witness(x,0,false);if(!neg)uncertain=true;}
    break;}
   std::swap(P[t],P[pick]);int i=P[t];double tau=piv[t]=H[i][i];for(int a=t+1;a<n;a++)L[P[a]][t]=H[P[a]][i]/tau;
   for(int a=t+1;a<n;a++)for(int b=t+1;b<=a;b++){int u=P[a],v=P[b];H[u][v]=H[v][u]=H[u][v]-L[u][t]*L[v][t]*tau;}np++;
  }
  if(neg||uncertain)return;
  for(int k=0;k<np;k++){double a[52]={};a[P[k]]=1;
   for(int i=0;i<np;i++){int u=P[i];for(int t=0;t<i;t++)a[u]-=L[u][t]*a[P[t]];}
   for(int i=0;i<np;i++)a[P[i]]/=piv[i];
   for(int i=np-1;i>=0;i--){int u=P[i];for(int t=i+1;t<np;t++)a[u]-=L[P[t]][i]*a[P[t]];}
   for(int i=0;i<np;i++)iv[P[i]][P[k]]=a[P[i]];
  }
  auto table=[&](const double coef[52],Tabs&tab,double&base){base=0;for(int i=0;i<n;i++)base+=J*coef[i];
   for(int a=0;a<(n+5)/6;a++){tab[a][0]=0;for(int x=1;x<64;x++)tab[a][x]=tab[a][x&(x-1)]+(6*a+low(x)<n?C*coef[6*a+low(x)]:0.);}};
  for(int i=0;i<np;i++){int u=P[i];table(iv[u],vtab[u],vbase[u]);}
  for(int i=np;i<n;i++){int u=P[i];double co[52]{};co[u]=1;
   for(int j=0;j<np;j++){int v=P[j];for(int k=0;k<np;k++)sh[u][v]+=iv[v][P[k]]*K[P[k]][u];co[v]=-sh[u][v];}
   table(co,ytab[u],ybase[u]);}
 }
 bool allowed(U w)const{
  if(neg)return false;if(uncertain)return true;int t[9];for(int i=0;i<(n+5)/6;i++)t[i]=(w>>(6*i))&63;double u[53]={};double h=J+D;
  for(int i=0;i<np;i++){int j=P[i];double x=vbase[j];for(int b=0;b<(n+5)/6;b++)x+=vtab[j][b][t[b]];u[j]=-x;h-=(J+C*int(w>>j&1))*x;}u[n]=1;
  if(h< -1e-7&&witness(u,w,true))return false;
  for(int i=np;i<n;i++){int j=P[i];double y=ybase[j];for(int b=0;b<(n+5)/6;b++)y+=ytab[j][b][t[b]];
   if(std::abs(y)>1e-6){double x[53];for(int k=0;k<=n;k++)x[k]=u[k];double a=-(std::max(0.,h)+2)/(2*y);x[j]=a;
    for(int k=0;k<np;k++)x[P[k]]-=a*sh[j][P[k]];if(witness(x,w,true))return false;}}
  return true;
 }
};}

namespace ad {
using namespace std;using sl::U;using sl::A;using sl::pc;using sl::low;using sl::bit;using DS=vector<A>;
struct Board{
 int n;const A&B;U ban[52]{};int req[52][52]{};gr::Spec sp;
 Board(const A&b):n(b.size()),B(b),sp(b){assert(n<52);for(int i=0;i<n;i++)for(int j=0;j<n;j++){int v=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);assert(v>=0);req[i][j]=v;if(!v)ban[i]|=bit(j);}}
 bool allowed(U w){for(U a=w;a;a&=a-1)if(ban[low(a)]&w)return false;for(int i=0;i<n;i++)if(pc(B[i]&w)>2-int(w>>i&1))return false;return sp.allowed(w);}
 bool moments(DS&dom){for(;;){
 U lo[52][52]{},hi[52][52]{};int o=0;
 for(int c=0;c<dom.size();c++){if(dom[c].empty())return false;U v=bit(n)-1;o+=dom[c].size();for(U w:dom[c]){
  v&=w;for(U a=w;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)hi[i][low(z)]|=bit(c);}}
  for(U a=v;a;a&=a-1){int i=low(a);for(U z=a;z;z&=z-1)lo[i][low(z)]|=bit(c);}}
 U must[63]{},other[63][52]{};for(int i=0;i<n;i++)for(int j=i;j<n;j++){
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
namespace intrinsic {
using namespace std;using sl::A;using sl::U;using sl::bit;using sl::low;using sl::pc;const int p=101;bool enabled=false;
int red(int x){x%=p;return x<0?x+p:x;}int inv(int x){int y=1;for(int k=99;k;k>>=1){if(k&1)y=y*x%p;x=x*x%p;}return y;}
struct V{U z;array<unsigned char,52>h{};int sum=0,s=0;};
bool test(const A&b,A&ws){
 int n=b.size();if(!enabled||n<45)return true;int m[52][52]{},a[52][52]{},P[52]{},k=0;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=m[i][j]=red(1+27*(i==j)-9*int(b[i]>>j&1));
 for(int j=0;j<n;j++){int t=k;while(t<n&&!a[t][j])t++;if(t==n)continue;for(int l=0;l<n;l++)swap(a[t][l],a[k][l]);int v=inv(a[k][j]);for(int l=j;l<n;l++)a[k][l]=a[k][l]*v%p;
  for(int i=k+1;i<n;i++){int d=a[i][j];if(d)for(int l=j;l<n;l++)a[i][l]=red(a[i][l]-d*a[k][l]);}P[k++]=j;}
 if(k>44)return false;if(k<43)return true;bool isp[52]{};int q[52][104]{};for(int i=0;i<k;i++){isp[P[i]]=true;for(int j=0;j<k;j++)q[i][j]=m[P[i]][P[j]];q[i][k+i]=1;}
 for(int j=0;j<k;j++){int t=j;while(t<k&&!q[t][j])t++;assert(t<k);for(int l=0;l<2*k;l++)swap(q[t][l],q[j][l]);int v=inv(q[j][j]);for(int l=0;l<2*k;l++)q[j][l]=v*q[j][l]%p;
  for(int i=0;i<k;i++)if(i!=j){int v=q[i][j];if(v)for(int l=0;l<2*k;l++)q[i][l]=red(q[i][l]-v*q[j][l]);}}
 int eye[52][52]{},sum[52]{},nul[52][52]{},all[52]{};for(int i=0;i<k;i++)for(int j=0;j<k;j++){eye[P[i]][P[j]]=q[i][k+j];sum[P[i]]+=q[i][k+j];}
 for(int i=0;i<n;i++)if(!isp[i]){for(int j=0;j<k;j++){int v=0;for(int h=0;h<k;h++)v+=m[i][P[h]]*q[h][k+j];nul[i][P[j]]=red(v);all[i]+=nul[i][P[j]];}}
 vector<V> bank;
 for(U z:ws){bool ok=true;for(int i=0;i<n;i++)if(!isp[i]){int v=all[i];for(U a=z;a;a&=a-1)v-=9*nul[i][low(a)];if(red(v)!=red(1-9*int(z>>i&1))){ok=false;break;}}if(!ok)continue;
  V e;e.z=z;for(int i=0;i<k;i++){int u=P[i],v=sum[u];for(U a=z;a;a&=a-1)v-=9*eye[u][low(a)];e.h[u]=red(v);e.sum+=e.h[u];}
  int h=28-e.sum;for(U a=z;a;a&=a-1)h+=9*e.h[low(a)];e.s=red(h);if(k==44&&e.s)continue;bank.push_back(e);}
 if(bank.size()<99-n){ws.clear();return false;}
 if(bank.size()<=2500){
  int N=bank.size(),nc=99-n;map<U,int>ix[2];vector<array<int,2>> id(N);for(int j=0;j<N;j++)for(int t=0;t<2;t++){
   U g=bank[j].z&b[3*t];auto it=ix[t].find(g);if(it==ix[t].end()){int k=ix[t].size();it=ix[t].emplace(g,k).first;}id[j][t]=it->second;}
  if(ix[0].size()<nc||ix[1].size()<nc){ws.clear();return false;}assert(ix[0].size()==nc&&ix[1].size()==nc);
  vector<char> keep(N);for(int i=0;i<N;i++){U avail[]={bit(id[i][0]),bit(id[i][1])},near[2]{};auto&a=bank[i];for(int j=0;j<N;j++)if(id[i][0]!=id[j][0]&&id[i][1]!=id[j][1]){
   auto&g=bank[j];int c=pc(a.z&g.z);if(c>2)continue;int dot=a.sum;for(U u=g.z;u;u&=u-1)dot-=9*a.h[low(u)];int h=a.s*g.s%p;
   int v=red(1-dot),w=red(-8-dot);bool far=v*v%p==h,adj=(c<=1&&w*w%p==h);if(!adj&&!far)continue;
   for(int t=0;t<2;t++){avail[t]|=bit(id[j][t]);if(adj)near[t]|=bit(id[j][t]);}}
   keep[i]=pc(avail[0])==nc&&pc(avail[1])==nc&&pc(near[0])>=14-pc(a.z)&&pc(near[1])>=14-pc(a.z);
  }
  ws.clear();for(int i=0;i<N;i++)if(keep[i])ws.push_back(bank[i].z);
 }else{ws.clear();for(auto&e:bank)ws.push_back(e.z);}
 return ws.size()>=99-n;
}}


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
 for(;;){int was=ws.size();if(!intrinsic::test(b,ws))return 6;int n0=ws.size();if(n0<num)return 2;vector<U>edge(num),good;vector<array<int,2>> co;for(U w:ws){array<int,2> ab;for(int s=0;s<2;s++){auto it=idx[s].find(w&b[3*s]);assert(it!=idx[s].end());ab[s]=it->second;}co.push_back(ab);edge[ab[0]]|=bit(ab[1]);}
  if(!match(edge,num,good))return 3;vector<U>neww;for(int k=0;k<ws.size();k++)if(good[co[k][0]]&bit(co[k][1]))neww.push_back(ws[k]);ws.swap(neww);
  for(int s=0;s<2;s++){ad::DS dom(num);for(U w:ws)dom[idx[s].at(w&b[3*s])].push_back(w);if(!M.moments(dom))return 4;ws.clear();for(auto&c:dom)ws.insert(ws.end(),c.begin(),c.end());}
  if(ws.size()==was)break;}
 remain=ws;return 0;
}
}
namespace gr {
using namespace std;using sl::U;using sl::A;using sl::Sleeve;using sl::pc;using sl::low;using sl::bit;
struct Grid{static constexpr int nn=36, cc=63; int r;A B;vector<A>C;int req[nn][nn]{};U ban[nn]{};array<A,cc> cur;map<U,int> idx;
Grid(const A&b,const Sleeve&s,int root,const A&base):r(root),B(b){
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

namespace adv {
using namespace std;using sl::U;using sl::A;using sl::bit;using sl::low;using sl::pc;
int max_depth=6,budget=200,used=0,deep=0; vector<U> optional_path;
bool possible(const A&b,const A&ws,int dep){
 deep=max(deep,dep);if(dep>=max_depth)return true;int n=b.size();map<U,A>ds[2];
 for(U w:ws)for(int s=0;s<2;s++)ds[s][w&b[s*3]].push_back(w);
 const A*best=nullptr;for(int s=0;s<2;s++)for(auto &[k,q]:ds[s])if(!best||q.size()<best->size())best=&q;
 assert(best&&ds[0].size()==99-n&&ds[1].size()==99-n);
 for(U z:*best){if(++used>budget)return true;A c=b;for(U m=z;m;m&=m-1)c[low(m)]|=bit(n);c.push_back(z);
  vector<U>choices;{
   ad::Board M(c);if(M.sp.neg)continue;
   for(U w:ws){if((w&b[0])==(z&b[0])||(w&b[3])==(z&b[3]))continue;
    for(U v:{w,w|bit(n)})if(M.allowed(v))choices.push_back(v);}
  }
  A rem;int status=rkfree::filter(c,choices,rem);if(status)continue;
  if(possible(c,rem,dep+1))return true;
 }return false;
}
}


namespace sl {
void onboard(const A&C){
 if(head.negative(C)){stat[{-3,1}]++;return;}bn::B42 b;copy(C.begin(),C.end(),b.begin());bool ok;int miss;auto z=bn::cross(b,ok,miss);
 if(!ok){stat[{-3,5}]++;return;}A rest;int s=rkfree::filter(C,z,rest);if(s){stat[{-3,10+s}]++;return;}
 adv::used=adv::deep=0;if(!adv::possible(C,rest,0)){stat[{-4,adv::deep}]++;return;}stat[{0,0}]++;bad++;std::cout<<"U";for(auto v:C)std::cout<<" "<<v;std::cout<<"\n";if(opens.size()<4)opens.push_back(C);
}}

namespace joint {
using namespace std;using sl::U;using sl::A;using sl::Sleeve;
vector<Sleeve> keep(const A&b,const A&c,int r,const vector<Sleeve>&ss,const set<int>&idx,bool filter){
 vector<Sleeve>v;for(int k=0;k<ss.size();k++)if(!filter||idx.count(k)){auto&s=ss[k];gr::Grid g(b,s,r,c);gr::Spec sp(g.B);if(sp.neg)continue;bool empty=false;
  for(auto&ds:g.cur){ds.erase(remove_if(ds.begin(),ds.end(),[&](U w){return !sp.allowed(w);}),ds.end());if(ds.empty()){empty=true;break;}}
  if(!empty&&g.viable(g.cur,false))v.push_back(s);}return v;
}
void run(A&b,const int roots[2],const set<int>lists[2]){auto c=sl::core_bank(b);auto f0=sl::sleeves(b,c,0),g0=sl::sleeves(b,c,3);auto f=keep(b,c,0,f0,lists[0],roots[0]>=0),g=keep(b,c,3,g0,lists[1],roots[1]>=0);
 sl::head.init(b,c);sl::stat.clear();sl::opens.clear();sl::bad=0;sl::pn=sl::fn=0;for(auto &v:f)for(auto&w:g)sl::extend(b,v,w);
 cout<<f0.size()<<" "<<g0.size()<<" "<<f.size()<<" "<<g.size()<<" "<<sl::pn<<" "<<sl::fn<<" "<<sl::bad<<" "<<sl::stat.size();for(auto&[key,v]:sl::stat)cout<<" "<<key.first<<" "<<key.second<<" "<<v;cout<<"\n"<<flush;}
}
int bothmain(){using namespace std;string tag;while(cin>>tag){sl::A b(30);for(auto&x:b)cin>>x;int n[2];set<int>cand[2];for(int k=0;k<2;k++){cin>>n[k];for(int j=0;j<n[k];j++){int y;cin>>y;cand[k].insert(y);}}
 joint::run(b,n,cand);}return 0;}

int smallmain(int argc,char**argv){std::string tag;while(std::cin>>tag){sl::A b(30);for(auto&u:b)std::cin>>u;auto cols=sl::core_bank(b);auto s0=sl::sleeves(b,cols,0),s1=sl::sleeves(b,cols,3);
 int r=s0.size()<=s1.size()?0:3;if(argc>1&&std::string(argv[1])=="large")r=3-r;auto &ss=r?s1:s0;std::cout<<"H "<<r<<" "<<s0.size()<<" "<<s1.size()<<"\n";int k=-1;
 for(auto&v:ss){++k;gr::Grid g(b,v,r,cols);gr::Spec s(g.B);if(s.neg){std::cout<<"C "<<k<<" 1\n";continue;}bool em=false;for(auto&c:g.cur){c.erase(std::remove_if(c.begin(),c.end(),[&](sl::U w){return !s.allowed(w);}),c.end());if(c.empty()){em=true;break;}}
 if(em){std::cout<<"C "<<k<<" 2\n";continue;}if(!g.viable(g.cur,false)){std::cout<<"C "<<k<<" 3\n";continue;}
 std::cout<<"L "<<k<<" "<<g.count(g.cur);for(auto m:g.B) std::cout<<" "<<m;for(auto&cell:g.cur)for(auto m:cell)std::cout<<" "<<m;std::cout<<"\n";}
 std::cout<<"E\n"<<std::flush;}return 0;}

int deepmain(){std::string tag;while(std::cin>>tag){sl::A a(42);bn::B42 b;for(int i=0;i<42;i++){std::cin>>a[i];b[i]=a[i];}bool ok;int miss;auto z=bn::cross(b,ok,miss);sl::A rest;int status=5;if(ok)status=rkfree::filter(a,z,rest);adv::used=adv::deep=0;bool open=false;if(!status)open=adv::possible(a,rest,0);std::cout<<int(open)<<" "<<status<<" "<<adv::used<<" "<<adv::deep<<"\n"<<std::flush;}return 0;}
int main(int argc,char**argv){assert(argc==2);std::string mode=argv[1];if(mode=="deep"){intrinsic::enabled=true;adv::max_depth=6;adv::budget=200;return deepmain();}intrinsic::enabled=false;adv::max_depth=4;adv::budget=20;if(mode=="small")return smallmain(0,argv);if(mode=="large")return smallmain(argc,argv);assert(mode=="both");return bothmain();}
