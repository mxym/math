#include <bits/stdc++.h>
using namespace std; using i64=long long;const int M=40;
struct V { array<unsigned char,M> v{};};struct BB{array<int,15> g{},at{};};vector<vector<V>> orig;vector<BB> board;vector<int> cn;int nt;
int pop(int x){return __builtin_popcount((unsigned)x);}
struct Mat{vector<int> n;vector<vector<V>> opt;};
Mat refine(const BB& q){
 vector<int> free,pin;for(int i=0;i<nt;i++)(count(q.at.begin(),q.at.end(),i)?pin:free).push_back(i);
 int t=free.size();Mat a;for(int i:free)a.n.push_back(cn[i]);a.n.resize(t+15,1);a.opt.resize(t+15);
 // A nibble gives the number of adjacent named sites of one original color.
 vector<int> off(nt,-1);for(int i=0;i<(int)pin.size();i++)off[pin[i]]=4*i;
 vector<unsigned> key(32768);array<int,15>bans{};
 for(int i=0;i<15;i++)for(int j=0;j<i;j++)if(pop(q.g[i]&q.g[j])+((q.g[i]>>j)&1)==2)bans[i]|=1<<j;
 unordered_map<unsigned,vector<int>> bank;
 for(int s=0;s<32768;s++){
  if(s){int bit=s&-s,j=__builtin_ctz((unsigned)bit);key[s]=key[s^bit]+(1u<<off[q.at[j]]);}
  bool ok=true;for(int j=0;j<15;j++)if(((s>>j&1)&&(s&bans[j]))||pop(s&q.g[j])+(s>>j&1)>2){ok=false;break;}
  if(ok)bank[key[s]].push_back(s);
 }
 for(int i=0;i<nt;i++)for(auto &v:orig[i]){
  unsigned h=0;for(int j:pin)h+=unsigned(v.v[j])<<off[j];
  V w;for(int j=0;j<t;j++)w.v[j]=v.v[free[j]];
  auto put=[&](int to,int s){for(int j=0;j<15;j++)w.v[t+j]=(s>>j)&1;a.opt[to].push_back(w);};
  if(off[i]>=0){for(int j=0;j<15;j++)if(q.at[j]==i&&key[q.g[j]]==h)put(t+j,q.g[j]);}
  else {int j=find(free.begin(),free.end(),i)-free.begin();auto it=bank.find(h);if(it!=bank.end())for(int s:it->second)put(j,s);}
 } return a;
}
struct Bound{int lo[M][M],hi[M][M],mn[M],mx[M];};
int narrow(Mat &a){
 int m=a.n.size();vector<Bound> b(m);int sl[M][M],av[M][M],elo[M][M],ehi[M][M];
 for(int round=0;round<50;round++){
  for(int i=0;i<m;i++){
   auto &u=b[i];if(a.opt[i].empty())return 1;
   for(int j=0;j<m;j++){u.mn[j]=99;u.mx[j]=0;for(int k=0;k<m;k++)u.lo[j][k]=250,u.hi[j][k]=0;}
   for(auto &w:a.opt[i]){
    for(int j=0;j<m;j++){int v=w.v[j];u.mn[j]=min(u.mn[j],v);u.mx[j]=max(u.mx[j],v);
     for(int k=j;k<m;k++){int z=v*(int(w.v[k])-(j==k));u.lo[j][k]=min(u.lo[j][k],z);u.hi[j][k]=max(u.hi[j][k],z);}
    }
   }for(int j=0;j<m;j++){elo[i][j]=a.n[i]*u.mn[j];ehi[i][j]=a.n[i]*u.mx[j];}
  }
  for(int j=0;j<m;j++)for(int k=j;k<m;k++){
   if(elo[j][k]>ehi[k][j]||elo[k][j]>ehi[j][k])return 2;
   int ta=2*a.n[j]*(a.n[k]-(j==k));int lo=max(elo[j][k],elo[k][j]),hi=min(ehi[j][k],ehi[k][j]);
   for(int i=0;i<m;i++)lo+=a.n[i]*b[i].lo[j][k],hi+=a.n[i]*b[i].hi[j][k];
   sl[j][k]=ta-lo;av[j][k]=hi-ta;if(sl[j][k]<0||av[j][k]<0)return 3;
  }
  int removed=0;
  for(int i=0;i<m;i++){
   auto &u=b[i];auto &v=a.opt[i];auto end=remove_if(v.begin(),v.end(),[&](const V&w){
    for(int j=0;j<m;j++){int n=w.v[j];if(n-u.mn[j]+elo[i][j]>ehi[j][i]||u.mx[j]-n+elo[j][i]>ehi[i][j])return true;
     for(int k=j;k<m;k++){int z=n*(int(w.v[k])-(j==k));if(z-u.lo[j][k]>sl[j][k]||u.hi[j][k]-z>av[j][k])return true;}
    }return false;});
   removed+=int(v.end()-end);v.erase(end,v.end());if(v.empty())return 4;
  }if(!removed)break;
 }return 0;
}
struct Id {int tp,i,j;};vector<Id> seq(int m){vector<Id>a;for(int i=0;i<m;i++)a.push_back({0,i,-1});for(int t:{1,2})for(int i=0;i<m;i++)for(int j=i+(t==2);j<m;j++)a.push_back({t,i,j});return a;}
using Ray=vector<pair<int,i64>>;
bool sep(const Mat&a,const vector<Id>& ids,const Ray& Y){
 i64 g=0;int m=a.n.size();for(auto [k,y]:Y){auto [t,i,j]=ids.at(k);if(t==0)g-=y*a.n[i];else if(t==1)g-=2LL*y*a.n[i]*(a.n[j]-(j==i));}
 for(int x=0;x<m;x++){
  i64 lo=LLONG_MAX;
  for(auto &v:a.opt[x]){i64 s=0;for(auto [k,y]:Y){auto [t,i,j]=ids[k];if(t==0){if(x==i)s+=y;}else if(t==1){s+=y*(int(v.v[i])*(int(v.v[j])-(i==j))+(x==i?int(v.v[j]):0));}else{s+=y*((x==i?v.v[j]:0)-(x==j?v.v[i]:0));}}
    lo=min(lo,s);
  }g+=lo*a.n[x];
 }return g>0;
}
const array<int,4> gm={16,4,6,11},fl={15,0,2,12};  // second board original color vs first-board unreplaced free color
array<int,4> anchors(const BB& q){array<int,4> p;int n=0;for(int i=0;i<15;i++){if(q.at[i]==17)p[n++]=i;if(q.at[i]==10)p[3]=i;}assert(n==3);return p;}
int indexkey(int t,int m,const array<int,4>& cnt){return (((((t*16+m)*6+cnt[0])*3+cnt[1])*3+cnt[2])*3+cnt[3]);}
const int K=8*16*6*3*3*3;
struct Partner{int idx,perm,sw,anch;array<int,15> keys;array<int,6> cap;};
int maskanc(const BB&q,int x,const array<int,4>&an){int m=0;for(int i=0;i<4;i++)m|=(1&(q.g[x]>>an[i]))<<i;return m;}
vector<Partner> expand(const BB&q,int idx){
 auto an=anchors(q);vector<Partner> vp;int perm=0;
 do{for(int swap:{0,1}){
  Partner p; p.idx=idx;p.perm=perm;p.sw=swap;p.anch=maskanc(q,an[3],an);array<int,15> gr;
  for(int j=0;j<15;j++){auto it=find(an.begin(),an.end(),j);if(it!=an.end())gr[j]=4+int(it-an.begin());else{int t=find(gm.begin(),gm.end(),q.at[j])-gm.begin();assert(t<4);gr[j]=(swap&&(t==1||t==2)?3-t:t);}}
  int v=0;for(int a=0;a<4;a++)for(int b=0;b<a;b++)p.cap[v++]=pop(q.g[an[a]]&q.g[an[b]])-pop(maskanc(q,an[a],an)&maskanc(q,an[b],an));
  for(int j=0;j<15;j++){array<int,4>cnt{};for(int k=0;k<15;k++)if((q.g[j]>>k&1)&&gr[k]<4)cnt[gr[k]]++;p.keys[j]=indexkey(gr[j],maskanc(q,j,an),cnt);}
  vp.push_back(p);
 }perm++;}while(next_permutation(an.begin(),an.begin()+3));return vp;
}
void readFront(char*name){
 ifstream f(name);f>>nt;cn.resize(nt);for(auto&n:cn)f>>n;orig.resize(nt);for(auto&ls:orig){int count;f>>count;ls.resize(count);for(auto&v:ls)for(int k=0,t;k<nt;k++){f>>t;v.v[k]=t;}}
 int n;f>>n;board.resize(n);for(int j=0,id;j<n;j++){auto &q=board[j];f>>id;assert(id==j);for(auto&g:q.g)f>>g;for(auto&a:q.at)f>>a;}assert(f);
}
using Opt=pair<int,int>;
struct O {BB q;vector<vector<Opt>> a;};
map<pair<int,array<unsigned char,18>>,int> Qid;int swid[2][3000];
int cmap(int i,int sw){int t=i;if(i<8)t=i^4;else if(i==11||i==12)t=23-i;else if(i==15||i==16)t=31-i;if(sw&&t<8)t^=2;else if(sw&&(t==8||t==9))t=17-t;return t;}
void initIds(){assert(nt==18);int kk=0;
 for(int i=0;i<nt;i++)for(auto &v:orig[i]){array<unsigned char,18>w;copy_n(v.v.begin(),18,w.begin());if(!Qid.count({i,w}))Qid[{i,w}]=kk++;}
 for(int sw:{0,1})for(auto&[key,id]:Qid){auto [i,w]=key;array<unsigned char,18> t;for(int j=0;j<18;j++)t[cmap(j,sw)]=w[j];swid[sw][id]=Qid.at({cmap(i,sw),t});}
}
O prep(const BB&q,const Mat&a){O o{q,vector<vector<Opt>>(33)};
 vector<int> lab;for(int i=0;i<nt;i++)if(!count(q.at.begin(),q.at.end(),i))lab.push_back(i);int t=lab.size();for(int j:q.at)lab.push_back(j);
 for(int u=0;u<(int)lab.size();u++)for(auto&v:a.opt[u]){array<unsigned char,18>z{};for(int k=0;k<(int)lab.size();k++)z[lab[k]]+=v.v[k];int id=Qid.at({lab[u],z});int s=0;for(int k=0;k<15;k++)s|=int(v.v[t+k])<<k;
 o.a[u<t?lab[u]:18+u-t].push_back({id,s});}
 return o;}
using A4=array<int,4>;using A11=array<int,11>;
A11 others(A4 a){A11 o;int t=0;for(int i=0;i<15;i++)if(find(a.begin(),a.end(),i)==a.end())o[t++]=i;return o;}
template <size_t K>int project(int s,const array<int,K>&a){int t=0;for(unsigned i=0;i<K;i++)if(s>>a[i]&1)t|=1<<i;return t;}
vector<int> possible(const O&L,int pt,const O&R,int slot,A4 ql,A4 qr,A11 er,int sw){array<bool,3000> good{};for(auto [id,_]:L.a[18+pt])good[swid[sw][id]]=1;int s=project(L.q.g[pt],ql);vector<int> z;
 for(auto [id,m]:R.a[slot])if(good[id]&&project(m,qr)==s)z.push_back(project(m,er));sort(z.begin(),z.end());z.erase(unique(z.begin(),z.end()),z.end());return z;}
struct CSP{
 int cap[22][22]{},within[22]{},anc[22]{};long long nodes=0;int budget;
 bool compat(int i,int x,int j,int y){if((i<11)==(j<11))return pop(x&y)<=cap[i][j];if(i>j){swap(i,j);swap(x,y);}int d=x>>(j-11)&1;return d==(y>>i&1)&&pop(anc[i]&anc[j])+pop(within[i]&y)+pop(within[j]&x)+d<=2;}
 bool solve(vector<vector<int>>&v,bool complete){if(++nodes>budget)return true;
  for(;;){bool ch=0;for(int i=0;i<22;i++){auto& a=v[i];for(int j=0;j<22;j++)if(i!=j){auto it=remove_if(a.begin(),a.end(),[&](int x){return none_of(v[j].begin(),v[j].end(),[&](int y){return compat(i,x,j,y);});});if(it!=a.end()){ch=1;a.erase(it,a.end());if(a.empty())return false;}}}if(!ch)break;}
  if(!complete)return true;int best=-1;for(int i=0;i<22;i++)if(v[i].size()>1&&(best<0||v[i].size()<v[best].size()))best=i;
  if(best<0)return true;
  for(int x:v[best]){auto w=v;w[best]={x};if(solve(w,true))return true;}return false;
 }
};
int test(const O&l,const O&r,int pp,int sw,int budget,int &nodes){
 auto a=anchors(l.q),b=anchors(r.q);while(pp--)next_permutation(b.begin(),b.begin()+3);auto ex=others(a),ey=others(b);for(int j=0;j<4;j++){
 if(possible(l,a[j],r,18+b[j],a,b,ey,sw).empty())return 1;}
 vector<vector<int>>v(22);CSP c;c.budget=budget;
 for(int side:{0,1}){auto &L=side?r:l;auto &R=side?l:r;auto Q=side?b:a,P=side?a:b;auto X=side?ey:ex,Y=side?ex:ey;int base=11*side;
  for(int i=0;i<11;i++){int pt=X[i];int pi=i+base;v[pi]=possible(L,pt,R,cmap(L.q.at[pt],sw),Q,P,Y,sw);if(v[pi].empty())return 2;c.within[pi]=project(L.q.g[pt],X);c.anc[pi]=project(L.q.g[pt],Q);
   for(int j=0;j<i;j++)c.cap[pi][base+j]=c.cap[base+j][pi]=2-(L.q.g[pt]>>X[j]&1)-pop(L.q.g[pt]&L.q.g[X[j]]);
  }
 }
 bool res=c.solve(v,1);nodes=c.nodes;return res?(c.nodes>budget?5:6):3;
}
using Label=tuple<int,int,int,int>;
auto labelrev(Label p){auto[i,j,r,w]=p;array<int,3>a{0,1,2},b;for(int k=0;k<r;k++)next_permutation(a.begin(),a.end());for(int k=0;k<3;k++)b[a[k]]=k;a={0,1,2};int tt=0;while(a!=b)next_permutation(a.begin(),a.end()),tt++;return Label{j,i,tt,w};}
int main(int ac,char**av){
 assert(ac==3);readFront(av[1]);assert(nt==18&&board.size()==4129);int N=0;for(auto &z:orig)N+=z.size();assert(N==1873);initIds();
 ifstream pf(av[2]);int nr,na;pf>>nr;assert(nr>=1&&nr<=1000);vector<Ray> rays(nr);
 for(auto&y:rays){int n;pf>>n;assert(n>0&&n<=800);set<int> seen;while(n--){int j;i64 v;pf>>j>>v;assert(27<=j&&j<27+27*27&&v&&abs(v)<=1000000000LL&&seen.insert(j).second);y.push_back({j,v});}}
 pf>>na;map<int,int> use;while(na--){int i,j;pf>>i>>j;assert(0<=i&&i<4129&&0<=j&&j<nr&&use.emplace(i,j).second);}assert(pf);
 vector<int> ok;int fail=0,nprice=0;vector<array<unsigned char,K>> avs(board.size());vector<array<int,6>> caps(board.size());vector<int> bits(board.size());map<int,O> known;
 for(int id=0;id<(int)board.size();id++){auto &q=board[id];Mat a=refine(q);if(narrow(a)){assert(!use.count(id));fail++;continue;}
  if(auto it=use.find(id);it!=use.end()){if(!sep(a,seq(a.n.size()),rays.at(it->second))){cerr<<"INVALID PRICE "<<id<<"\n";return 9;}nprice++;continue;}
  ok.push_back(id);known.emplace(id,prep(q,a));auto acg=anchors(q);int t=int(a.n.size())-15;array<int,8>gg;for(int j=0;j<4;j++){gg[4+j]=t+acg[j];gg[j]=0;for(int c=0;c<fl[j];c++)if(!count(q.at.begin(),q.at.end(),c))gg[j]++;}
  auto&avail=avs[id];for(int k=0;k<8;k++)for(auto&v:a.opt[gg[k]]){array<int,4>cnt{};int m=0;for(int j=0;j<4;j++){cnt[j]=v.v[gg[j]];m|=int(v.v[gg[4+j]])<<j;}avail[indexkey(k,m,cnt)]=1;}
  int h=0;for(int u=0;u<4;u++)for(int v=0;v<u;v++)caps[id][h++]=2-(q.g[acg[u]]>>acg[v]&1)-pop(q.g[acg[u]]&q.g[acg[v]]);
  bits[id]=maskanc(q,acg[3],acg);
 }
 assert(fail+nprice+int(ok.size())==4129&&nprice==(int)use.size());cout<<"single: "<<fail<<" integer intervals, "<<nprice<<" strict exact prices ("<<nr<<" distinct), "<<ok.size()<<" open"<<endl;
 vector<Partner> pp;for(int id:ok){auto t=expand(board[id],id);assert(t.size()==12);pp.insert(pp.end(),t.begin(),t.end());}
 set<Label> dir;for(int id:ok)for(auto&p:pp){if(bits[id]!=p.anch)continue;bool pass=true;for(int z=0;z<6;z++)if(caps[id][z]<p.cap[z])pass=false;if(!pass)continue;
  for(int k:p.keys)if(!avs[id][k]){pass=false;break;}if(pass)dir.emplace(id,p.idx,p.perm,p.sw);
 }
 int n=0,n1=0,n2=0,n3=0,nodes=0,depthmax=0;for(auto l:dir){auto r=labelrev(l);assert(labelrev(r)==l);if(r<l||!dir.count(r))continue;auto[i,j,p,w]=l;int visits=0;int st=test(known.at(i),known.at(j),p,w,2000,visits);
  n++;if(st==1)n1++;else if(st==2)n2++;else if(st==3)n3++;else{cerr<<"OPEN JOINT BOARD "<<i<<" "<<j<<" "<<p<<" "<<w<<" "<<st<<endl;return 10;}nodes+=visits;depthmax=max(depthmax,visits);
 }cout<<"joint: "<<dir.size()<<" one-way, "<<n<<" reciprocal up to exchange; "<<n1<<"/"<<n2<<"/"<<n3<<" excluded, "<<nodes<<" search nodes, max "<<depthmax<<endl;
 assert(fail==2745&&nprice==930&&ok.size()==454&&dir.size()==13804&&n==462&&n3==462&&nodes==464&&depthmax==3);
 cout<<"PASS: no exterior product ten, all ranks and palettes."<<endl;return 0;}

