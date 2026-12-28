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
vector<U> core_bank(const A&B){bn::B42 b{};copy(B.begin(),B.end(),b.begin());auto F=bn::cells(b,bn::FP,bn::FM),G=bn::cells(b,bn::GP,bn::GM);
 vector<U> out;U bl[30]={};for(int i=0;i<30;i++)for(int j=0;j<30;j++)if(!(i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j])))bl[i]|=bit(j);
 for(U f:F)if((f&9)!=9)for(U g:G)if(((f^g)&9)==0){U z=f|g;bool ok=true;for(U m=z;m;m&=m-1)if(bl[low(m)]&z){ok=false;break;}
  if(ok)for(int i=0;i<30;i++)if(pc(B[i]&z)>2-int(z>>i&1)){ok=false;break;}
  if(ok)out.push_back(z);}
 return out;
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
namespace gr {
struct Spec {
 const A &B;int n;int J,C,D;int np=0;bool neg=false,uncertain=false;int P[36]{};double H[36][36]{},L[36][36]{},piv[36]{},K[36][36]{},iv[36][36]{},sh[36][36]{};
 using Tabs=std::array<std::array<double,64>,6>; std::array<Tabs,36> vtab{},ytab{};double vbase[36]{},ybase[36]{};
 bool witness(const double x[],U adj,bool extra)const{
  int N=n+extra;double ma=0;for(int i=0;i<N;i++){if(!std::isfinite(x[i]))return false;ma=std::max(ma,std::abs(x[i]));}if(!(ma>0&&std::isfinite(ma)))return false;
  for(int scale:{1000,100000,10000000}){long long w[37],sum=0;__int128 Q=0;for(int i=0;i<N;i++){double val=x[i]/ma*scale;if(!std::isfinite(val)||std::abs(val)>scale)return false;w[i]=std::llround(val);if(w[i]<-scale||w[i]>scale)return false;sum+=w[i];Q+=(__int128)D*w[i]*w[i];}
   Q+=(__int128)J*sum*sum;for(int i=0;i<n;i++)for(U a=B[i]&((U(1)<<i)-1);a;a&=a-1)Q+=(__int128)2*C*w[i]*w[low(a)];
   if(extra)for(U a=adj;a;a&=a-1)Q+=(__int128)2*C*w[n]*w[low(a)];if(Q<0)return true;}
  return false;
 }
 Spec(const A &b,int j=1,int c=-9,int d=27):B(b),n(b.size()),J(j),C(c),D(d){
  assert(n==36);for(int i=0;i<n;i++){P[i]=i;for(int k=0;k<n;k++)H[i][k]=K[i][k]=J+D*(i==k)+C*int(B[i]>>k&1);}
  for(int t=0;t<n;t++){int pick=t;for(int a=t;a<n;a++)if(H[P[a]][P[a]]>H[P[pick]][P[pick]])pick=a;
   int bad=-1;for(int a=t;a<n;a++)if(H[P[a]][P[a]]< -1e-7){bad=a;break;}
   if(bad!=-1||H[P[pick]][P[pick]]<1e-7){
    double x[37]={};bool has=false;if(bad!=-1){x[P[bad]]=1;has=true;}else{
     int u=-1,v=-1;double ma=0;for(int a=t;a<n;a++)for(int b=t;b<a;b++)if(std::abs(H[P[a]][P[b]])>ma){u=P[a];v=P[b];ma=std::abs(H[u][v]);}
     if(ma>1e-7){x[u]=1;x[v]=H[u][v]>0?-1:1;has=true;}}
    if(has){for(int a=t-1;a>=0;a--){int v=P[a];for(int b=a+1;b<n;b++)x[v]-=L[P[b]][a]*x[P[b]];}neg=witness(x,0,false);if(!neg)uncertain=true;}
    break;}
   std::swap(P[t],P[pick]);int i=P[t];double tau=piv[t]=H[i][i];for(int a=t+1;a<n;a++)L[P[a]][t]=H[P[a]][i]/tau;
   for(int a=t+1;a<n;a++)for(int b=t+1;b<=a;b++){int u=P[a],v=P[b];H[u][v]=H[v][u]=H[u][v]-L[u][t]*L[v][t]*tau;}np++;
  }
  if(neg||uncertain)return;
  for(int k=0;k<np;k++){double a[36]={};a[P[k]]=1;
   for(int i=0;i<np;i++){int u=P[i];for(int t=0;t<i;t++)a[u]-=L[u][t]*a[P[t]];}
   for(int i=0;i<np;i++)a[P[i]]/=piv[i];
   for(int i=np-1;i>=0;i--){int u=P[i];for(int t=i+1;t<np;t++)a[u]-=L[P[t]][i]*a[P[t]];}
   for(int i=0;i<np;i++)iv[P[i]][P[k]]=a[P[i]];
  }
  auto table=[&](const double coef[36],Tabs&tab,double&base){base=0;for(int i=0;i<n;i++)base+=J*coef[i];
   for(int a=0;a<6;a++){tab[a][0]=0;for(int x=1;x<64;x++)tab[a][x]=tab[a][x&(x-1)]+C*coef[6*a+low(x)];}};
  for(int i=0;i<np;i++){int u=P[i];table(iv[u],vtab[u],vbase[u]);}
  for(int i=np;i<n;i++){int u=P[i];double co[36]{};co[u]=1;
   for(int j=0;j<np;j++){int v=P[j];for(int k=0;k<np;k++)sh[u][v]+=iv[v][P[k]]*K[P[k]][u];co[v]=-sh[u][v];}
   table(co,ytab[u],ybase[u]);}
 }
 bool allowed(U w)const{
  if(neg)return false;if(uncertain)return true;int t[6];for(int i=0;i<6;i++)t[i]=(w>>(6*i))&63;double u[37]={};double h=J+D;
  for(int i=0;i<np;i++){int j=P[i];double x=vbase[j];for(int b=0;b<6;b++)x+=vtab[j][b][t[b]];u[j]=-x;h-=(J+C*int(w>>j&1))*x;}u[n]=1;
  if(h< -1e-7&&witness(u,w,true))return false;
  for(int i=np;i<n;i++){int j=P[i];double y=ybase[j];for(int b=0;b<6;b++)y+=ytab[j][b][t[b]];
   if(std::abs(y)>1e-6){double x[37];for(int k=0;k<=n;k++)x[k]=u[k];double a=-(std::max(0.,h)+2)/(2*y);x[j]=a;
    for(int k=0;k<np;k++)x[P[k]]-=a*sh[j][P[k]];if(witness(x,w,true))return false;}}
  return true;
 }
};}

int main(int argc,char**argv){std::string tag;while(std::cin>>tag){sl::A b(30);for(auto&u:b)std::cin>>u;auto cols=sl::core_bank(b);auto s0=sl::sleeves(b,cols,0),s1=sl::sleeves(b,cols,3);
 int r=s0.size()<=s1.size()?0:3;if(argc>1&&std::string(argv[1])=="large")r=3-r;auto &ss=r?s1:s0;std::cout<<"H "<<r<<" "<<s0.size()<<" "<<s1.size()<<"\n";int k=-1;
 for(auto&v:ss){++k;gr::Grid g(b,v,r,cols);gr::Spec s(g.B);if(s.neg){std::cout<<"C "<<k<<" 1\n";continue;}bool em=false;for(auto&c:g.cur){c.erase(std::remove_if(c.begin(),c.end(),[&](sl::U w){return !s.allowed(w);}),c.end());if(c.empty()){em=true;break;}}
 if(em){std::cout<<"C "<<k<<" 2\n";continue;}if(!g.viable(g.cur,false)){std::cout<<"C "<<k<<" 3\n";continue;}
 std::cout<<"L "<<k<<" "<<g.count(g.cur);for(auto m:g.B) std::cout<<" "<<m;for(auto&cell:g.cur)for(auto m:cell)std::cout<<" "<<m;std::cout<<"\n";}
 std::cout<<"E\n"<<std::flush;}}
