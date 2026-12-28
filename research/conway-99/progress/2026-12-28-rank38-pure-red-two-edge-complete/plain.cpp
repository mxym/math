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

int mod(int x){return (x%7+7)%7;}int iv(int x){int t[]={0,1,4,5,2,3,6};return t[x];}
using MV=vector<int>;using MM=vector<MV>;
MM gram(const B42&B){MM m(42,MV(42));for(int i=0;i<42;i++)for(int j=0;j<42;j++)m[i][j]=mod(1+27*(i==j)-9*int(B[i]>>j&1));return m;}
MV piv(MM a){MV p;int s=0;for(int j=0;j<(int)a[0].size();j++){int k=s;while(k<(int)a.size()&&!a[k][j])k++;if(k==(int)a.size())continue;swap(a[k],a[s]);int c=iv(a[s][j]);for(int&u:a[s])u=mod(u*c);for(k=s+1;k<(int)a.size();k++){int d=a[k][j];for(int l=j;l<(int)a[0].size();l++)a[k][l]=mod(a[k][l]-d*a[s][l]);}p.push_back(j);s++;}return p;}
MM inverse(MM a){int n=a.size();for(int i=0;i<n;i++){a[i].resize(2*n);a[i][n+i]=1;}
 for(int j=0;j<n;j++){int k=j;while(k<n&&!a[k][j])k++;assert(k<n);swap(a[k],a[j]);int v=iv(a[j][j]);for(auto&x:a[j])x=mod(v*x);
  for(int k=0;k<n;k++)if(k!=j){int d=a[k][j];for(int l=0;l<2*n;l++)a[k][l]=mod(a[k][l]-d*a[j][l]);}}
 for(auto&r:a)r.erase(r.begin(),r.begin()+n);return a;}
struct Boundary{U z;array<unsigned char,42> a{};int sum=0,sz=0,tau=0,dir=-1;};
struct Variant{int n,t,u;}; // two residual coordinates or (tau,a) for a hyperbolic plane
bool eval(const B42&B,const vector<Boundary>&D,const vector<Variant>&S,int form,int&stage){
 if(S.size()<57){stage=1;return false;}int req[42][42]={},cov[42][42]={};for(int i=0;i<42;i++)for(int j=0;j<=i;j++)
  req[i][j]=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);
 int n=S.size();vector<vector<int>> cells(n);MV cellneed;int id[42][42]={};for(int i=0;i<42;i++)for(int j=0;j<=i;j++)if(req[i][j]){id[i][j]=cellneed.size();cellneed.push_back(req[i][j]);}
 for(int h=0;h<n;h++){U z=D[S[h].n].z;for(U a=z;a;a&=a-1){int i=low(a);for(U b=z&(bit(i+1)-1);b;b&=b-1){
  int j=low(b);assert(req[i][j]);cov[i][j]++;cells[h].push_back(id[i][j]);}}}
 for(int i=0;i<42;i++)for(int j=0;j<=i;j++)if(cov[i][j]<req[i][j]){stage=1;return false;}
 vector<MV> near(n),far(n);array<int,42> needed;vector<array<int,42>> nmap(n);vector<U> ban(n);for(int h=0;h<n;h++){U z=D[S[h].n].z,v=0;for(int i=0;i<42;i++){
  int a=2-int(z>>i&1)-pc(B[i]&z);assert(a>=0);nmap[h][i]=a;if(!a)v|=bit(i);}ban[h]=v;}
 for(int i=0;i<n;i++){const auto &m=D[S[i].n];U z=m.z;for(int j=0;j<i;j++){
  U w=D[S[j].n].z;int common=pc(z&w);if(common>2)continue;
  int dot=m.sum;for(U a=w;a;a&=a-1)dot-=2*m.a[low(a)];
  if(form==8)dot+=S[i].t*S[j].u+S[j].t*S[i].u;else dot+=S[i].t*S[j].t+form*S[i].u*S[j].u;
  int h=mod(dot);if(h!=1&&h!=6)continue;if(h==6&&(common>1||(ban[i]&w)||(ban[j]&z)))continue;
  auto&v=h==6?near:far;v[i].push_back(j);v[j].push_back(i);
 }}
 vector<unsigned char> live(n,1),next(n);int ng=n;
 for(int step=0;step<100;step++){int newn=0;for(int i=0;i<n;i++)if(live[i]){
  MV times(cellneed.size());array<int,42> avail{};for(int x:cells[i])times[x]++;
  int neighbors=0,all=0;for(int j:near[i])if(live[j]){neighbors++;all++;for(int x:cells[j])times[x]++;for(U z=D[S[j].n].z;z;z&=z-1)avail[low(z)]++;}
  for(int j:far[i])if(live[j]){all++;for(int x:cells[j])times[x]++;}
  bool good=neighbors>=14-pc(D[S[i].n].z)&&all>=56;
  if(good)for(int k=0;k<42;k++)if(avail[k]<nmap[i][k]){good=false;break;}
  if(good)for(int k=0;k<(int)times.size();k++)if(times[k]<cellneed[k]){good=false;break;}
  next[i]=good;newn+=good;
 }else next[i]=0;
 if(newn<57){stage=2;return false;}if(newn==ng){stage=3;return true;}ng=newn;live.swap(next);}
 stage=3;return true;
}
bool lower_tail(const MM&m,const MV&p,const B42&B,const vector<U>&cols,int &stage){
 int r=p.size(),lim=(38-r)/2;
 MM base(r,MV(r));for(int i=0;i<r;i++)for(int j=0;j<r;j++)base[i][j]=m[p[i]][p[j]];MM I=inverse(base);
 MV J;for(int i=0;i<42;i++)if(find(p.begin(),p.end(),i)==p.end())J.push_back(i);int k=J.size();
 MM coef(k,MV(42));for(int h=0;h<k;h++){int y=J[h];coef[h][y]=1;for(int j=0;j<r;j++){int a=0;for(int i=0;i<r;i++)a+=m[y][p[i]]*I[i][j];coef[h][p[j]]=mod(-a);}}
 vector<MV>dirs(1,MV(k));map<MV,int>ix;ix[dirs[0]]=0;vector<int> typ;for(U z:cols){assert(pc(z)>=3);
  MV a(k);int lead=0;for(int h=0;h<k;h++){int y=0;for(int i=0;i<42;i++)y+=coef[h][i]*(1-2*int(z>>i&1));a[h]=mod(y);if(!lead&&a[h])lead=a[h];}
  if(lead){int t=iv(lead);for(int&v:a)v=mod(v*t);}
  auto it=ix.find(a);if(it==ix.end()){int id=dirs.size();ix[a]=id;dirs.push_back(a);typ.push_back(id);}else typ.push_back(it->second);
 }
 int ns=dirs.size();vector<MV> levels,inc;MV need;
 for(int i=0;i<42;i++)for(int j=0;j<=i;j++){int g=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);if(!g)continue;
  MV cnt(ns);for(int h=0;h<(int)cols.size();h++)if((cols[h]>>i&1)&&(cols[h]>>j&1))cnt[typ[h]]++;levels.push_back(cnt);need.push_back(g);}
 MV c(ns);for(int h:typ)c[h]++;levels.push_back(c);need.push_back(57);
 for(auto&row:levels){MV s;for(int i=0;i<ns;i++)if(row[i])s.push_back(i);inc.push_back(s);}
 auto canon=[&](MM a){int t=0;for(int j=0;j<k&&t<(int)a.size();j++){int l=t;while(l<(int)a.size()&&!a[l][j])l++;if(l==(int)a.size())continue;swap(a[t],a[l]);int h=iv(a[t][j]);for(int&v:a[t])v=mod(v*h);for(l=0;l<(int)a.size();l++)if(l!=t){h=a[l][j];for(int s=0;s<k;s++)a[l][s]=mod(a[l][s]-h*a[t][s]);}t++;}a.resize(t);return a;};
 set<MM> failed;int visits=0;
 auto solve=[&](auto&&me,MM a)->bool{
  if(failed.count(a))return false;
  if(++visits>250000)return true; // explicitly unresolved, never an exclusion
  vector<char> live(ns);MV pivots;for(auto&v:a){int h=0;while(!v[h])h++;pivots.push_back(h);}
  for(int i=0;i<ns;i++){MV w=dirs[i];for(int j=0;j<(int)a.size();j++){int c=w[pivots[j]];for(int h=0;h<k;h++)w[h]=mod(w[h]-c*a[j][h]);}live[i]=!any_of(w.begin(),w.end(),[](int x){return x!=0;});}
  int best=-1,cost=1000000;for(int j=0;j<(int)levels.size();j++){int n=0,altern=0;for(int h:inc[j]){if(live[h])n+=levels[j][h];else altern++;}
   if(n>=need[j])continue;if(!altern||int(a.size())>=lim){failed.insert(a);return false;}if(altern<cost){cost=altern;best=j;}}
  if(best==-1)return true;
  set<MM> sub;for(int h:inc[best])if(!live[h]){auto b=a;b.push_back(dirs[h]);sub.insert(canon(b));}
  for(auto&b:sub)if(me(me,b))return true;failed.insert(a);return false;
 };
 bool good=solve(solve,{});stage=good?4:5;return good;
}

bool tail(const B42&B,const vector<U>&cols,int&r,int&stage){
 MM m=gram(B);MV p=piv(m);r=p.size();stage=0;if(r>38)return false;if(r<36)return lower_tail(m,p,B,cols,stage);
 MM q(r,MV(r));for(int i=0;i<r;i++)for(int j=0;j<r;j++)q[i][j]=m[p[i]][p[j]];
 MM I=inverse(q);
 // Precompute inverse(A) dot (1−2z) and null boundary projections via 6-bit tables.
 using Tab=array<array<int,64>,7>;vector<Tab> lut(r+42);MV off(r+42);
 for(int row=0;row<r+42;row++){MV coeff(42);if(row<r)for(int j=0;j<r;j++)coeff[p[j]]=I[row][j];else{int v=row-r;coeff[v]=1;
   for(int j=0;j<r;j++){int h=0;for(int i=0;i<r;i++)h+=m[v][p[i]]*I[i][j];coeff[p[j]]-=h;}}
  int a=0;for(int k=0;k<42;k++){a+=mod(coeff[k]);coeff[k]=mod(-2*coeff[k]);}off[row]=mod(a);
  for(int k=0;k<7;k++){lut[row][k][0]=0;for(int t=1;t<64;t++)lut[row][k][t]=lut[row][k][t&(t-1)]+coeff[6*k+low(t)];}
 }
 vector<Boundary>D;map<MV,int> dirs;MV nonp;for(int k=0;k<42;k++)if(find(p.begin(),p.end(),k)==p.end())nonp.push_back(k);
 for(U z:cols){int chunks[7];for(int k=0;k<7;k++)chunks[k]=int(z>>(6*k)&63);
  auto value=[&](int row){int ret=off[row];for(int k=0;k<7;k++)ret+=lut[row][k][chunks[k]];return mod(ret);};
  Boundary b;b.z=z;MV nulls;for(int i:nonp)nulls.push_back(value(r+i));int t=0;for(int a:nulls)if(a){t=a;break;}
  if(t&&r>=37)continue;if(t){int it=iv(t);for(int&u:nulls)u=mod(u*it);auto kv=dirs.emplace(nulls,dirs.size());b.dir=kv.first->second;b.tau=t;}
  int dot=0;for(int j=0;j<r;j++){int a=value(j);b.a[p[j]]=a;b.sum+=a;if(z>>p[j]&1)dot+=a;}b.sum=mod(b.sum);b.sz=mod(-b.sum+2*dot);
  D.push_back(b);
 }
 int maxstage=0;auto chk=[&](const vector<Variant>&s,int form){int d=0;bool ok=eval(B,D,s,form,d);maxstage=max(maxstage,d);return ok;};
 if(r==38){vector<Variant>s;for(int i=0;i<(int)D.size();i++)if(!D[i].sz)s.push_back({i,0,0});if(chk(s,1)){stage=3;return true;}}
 if(r==37){for(int f:{1,3}){vector<Variant>s;for(int i=0;i<(int)D.size();i++)for(int u=0;u<7;u++)if(mod(f*u*u)==D[i].sz)s.push_back({i,0,u});if(chk(s,f)){stage=3;return true;}}}
 if(r==36){for(int f:{1,3}){vector<Variant>s;for(int i=0;i<(int)D.size();i++)if(!D[i].tau)for(int t=0;t<7;t++)for(int u=0;u<7;u++)if(mod(t*t+f*u*u)==D[i].sz)s.push_back({i,t,u});if(chk(s,f)){stage=3;return true;}}
  for(int d=0;d<(int)dirs.size();d++){vector<Variant>s;for(int i=0;i<(int)D.size();i++){auto&b=D[i];if(!b.tau){if(!b.sz)for(int a=0;a<7;a++)s.push_back({i,0,a});}
    else if(b.dir==d)s.push_back({i,b.tau,mod(iv(mod(2*b.tau))*b.sz)});}
   if(chk(s,8)){stage=3;return true;}
  }}
 stage=maxstage;return false;
}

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
void onboard(const A&C){
 if(head.negative(C)){stat[{-2,-2}]++;return;}
 bn::B42 b{};copy(C.begin(),C.end(),b.begin());bool ok;int miss,rank=-1,st=-1;auto z=bn::cross(b,ok,miss);if(ok)ok=bn::tail(b,z,rank,st);stat[{rank,st}]++;
 if(ok){bad++;if(opens.size()<4)opens.push_back(C);}
}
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

namespace ss36{
using namespace std;
vector<sl::Sleeve> viable(const sl::A&b,const sl::A&cols,int r,const vector<sl::Sleeve>&ss, array<int,4>&ct){
 vector<sl::Sleeve>out;ct.fill(0);for(auto&v:ss){gr::Grid g(b,v,r,cols);gr::Spec spec(g.B);if(spec.neg){ct[1]++;continue;}
  bool empty=false;for(auto&d:g.cur){d.erase(remove_if(d.begin(),d.end(),[&](sl::U w){return !spec.allowed(w);}),d.end());if(d.empty()){empty=true;break;}}
  if(empty){ct[2]++;continue;}if(!g.viable(g.cur,false)){ct[3]++;continue;}ct[0]++;out.push_back(v);}return out;
}
void work(sl::A&b){auto c=sl::core_bank(b);auto f0=sl::sleeves(b,c,0),g0=sl::sleeves(b,c,3);array<int,4> sf,sg;
 auto f=viable(b,c,0,f0,sf),g=viable(b,c,3,g0,sg);
 sl::head.init(b,c);sl::stat.clear();sl::opens.clear();sl::bad=0;sl::pn=sl::fn=0;
 for(auto&v:f)for(auto&w:g)sl::extend(b,v,w);
 for(int a:sf)cout<<a<<" ";for(int a:sg)cout<<a<<" ";cout<<sl::pn<<" "<<sl::fn<<" "<<sl::bad<<" "<<sl::stat.size();
 for(auto&[key,k]:sl::stat)cout<<" "<<key.first<<" "<<key.second<<" "<<k;
 cout<<"\n"<<flush;
}}
int single(int argc,char**argv){std::string tag;while(std::cin>>tag){sl::A b(30);for(auto&u:b)std::cin>>u;auto cols=sl::core_bank(b);auto s0=sl::sleeves(b,cols,0),s1=sl::sleeves(b,cols,3);
 int r=s0.size()<=s1.size()?0:3;if(argc>1&&std::string(argv[1])=="large")r=3-r;auto &ss=r?s1:s0;std::cout<<"H "<<r<<" "<<s0.size()<<" "<<s1.size()<<"\n";int k=-1;
 for(auto&v:ss){++k;gr::Grid g(b,v,r,cols);gr::Spec s(g.B);if(s.neg){std::cout<<"C "<<k<<" 1\n";continue;}bool em=false;for(auto&c:g.cur){c.erase(std::remove_if(c.begin(),c.end(),[&](sl::U w){return !s.allowed(w);}),c.end());if(c.empty()){em=true;break;}}
 if(em){std::cout<<"C "<<k<<" 2\n";continue;}if(!g.viable(g.cur,false)){std::cout<<"C "<<k<<" 3\n";continue;}
 std::cout<<"L "<<k<<" "<<g.count(g.cur);for(auto m:g.B) std::cout<<" "<<m;for(auto&cell:g.cur)for(auto m:cell)std::cout<<" "<<m;std::cout<<"\n";}
 std::cout<<"E\n"<<std::flush;}return 0;}

int main(int argc,char**argv){assert(argc==2);std::string mode=argv[1];if(mode=="single")return single(0,argv);assert(mode=="full"||mode=="hybrid");std::string tag;while(std::cin>>tag){sl::A b(30);for(auto&v:b)std::cin>>v;if(mode=="full")sl::run(b);else ss36::work(b);}}
