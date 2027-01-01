#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;
U bit(int i){return U(1)<<i;}int pc(U a){return __builtin_popcountll(a)+__builtin_popcountll(a>>64);}int idx(U a){return (uint64_t)a?__builtin_ctzll(a):64+__builtin_ctzll(a>>64);}
struct fld{int p,n,near; vector<map<int,array<int,2>>> ds;};fld G[80];U adj[80],P[80],F[80][80][2],pos[80],neg[80];int ids[80],bn=0,TGT,HID;unsigned long long nodes=0;
struct choice{array<U,2>zero,one,two;}; // use per-mask list capacities
struct need{U bits;int cap;};struct deck{U ban[2];vector<need> mx[2];};vector<deck> plans[80];U allowed0;
bool valid(int i,U p,U n){if(p&n)return 0;for(auto &d:plans[i]){
 if((d.ban[0]&p)||(d.ban[1]&n))continue;bool ok=true;for(int sg=0;sg<2&&ok;++sg)for(auto&r:d.mx[sg])if(pc(r.bits&(sg?n:p))>r.cap){ok=false;break;}if(ok)return true;}return false;}
void prepare(vector<int>h){allowed0=0;
 for(int i=0;i<80;i++){auto &g=G[i];map<int,U> group;for(int w=0;w<83;w++)group[h[w]&(g.p|g.n)]|=bit(w);plans[i].clear();
 for(auto &d:g.ds){bool ok=true;for(auto &[k,v]:d)if(v[0]+v[1]>pc(group[k]))ok=false;if(!ok)continue;
 deck cc;cc.ban[0]=cc.ban[1]=0;for(auto[k,all]:group)for(int sg=0;sg<2;sg++){auto v=d.find(k);int cap=(v==d.end()?0:v->second[sg]);if(!cap)cc.ban[sg]|=all;else if(cap<pc(all))cc.mx[sg].push_back({all,cap});}plans[i].push_back(cc);}
 if(!plans[i].empty())allowed0|=bit(i);
 for(int j=0;j<80;j++){F[i][j][0]=F[i][j][1]=0;if(!(adj[i]&bit(j)))continue;
 for(int sg=0;sg<2;sg++)for(int xx:{G[j].p,G[j].n}){int m=xx&(sg?g.p:g.n);if(__builtin_popcount(m)!=2)continue;for(int t=0;t<83;t++)if((m&h[t])==m)F[i][j][sg]|=bit(t);}}
 }
 for(int i=0;i<80;i++){P[i]=adj[i]&allowed0;for(int j=0;j<80;j++)if((P[i]&bit(j))&&(!valid(i,F[i][j][0],F[i][j][1])||!valid(j,F[j][i][0],F[j][i][1])))P[i]^=bit(j);}
}
bool recv(U cand,int n){
 nodes++;if(n>bn){bn=n;if(bn>=TGT)return true;}
 int vert[80],color[80],tail=0,c=0;U temp=cand;
 while(temp){U cls=temp;c++;while(cls){int j=idx(cls);cls^=bit(j);temp^=bit(j);cls&=~P[j];vert[tail]=j;color[tail++]=c;}}
 for(int o=tail-1;o>=0;o--){if(n+color[o]<=bn)return false;int v=vert[o];U old[80][2];bool ok=true;pos[v]=neg[v]=0;
 for(int t=0;t<n;t++){int i=ids[t];old[t][0]=pos[i];old[t][1]=neg[i];pos[i]|=F[i][v][0];neg[i]|=F[i][v][1];pos[v]|=F[v][i][0];neg[v]|=F[v][i][1];if(!valid(i,pos[i],neg[i]))ok=false;}
 if(ok&&valid(v,pos[v],neg[v])){ids[n]=v;if(recv(cand&P[v],n+1))return true;}
 for(int t=0;t<n;t++){int i=ids[t];pos[i]=old[t][0];neg[i]=old[t][1];}cand^=bit(v);}
 return false;}

int core[16],mask16[83];

using T10=array<int,10>;map<T10,vector<pair<T10,array<int,16>>>> completions[80];map<pair<int,T10>,bool>quick;
void readboards(){ifstream f("light-board-maps.dat");for(int j=0;j<80;j++){int s;f>>s;for(int k=0;k<s;k++){int nn;f>>nn;T10 pat{};int t=0;while(nn--){int m,g,c;f>>m>>g>>c;while(c--)pat[t++]=(m<<1)|g;}if(t!=10)exit(4);int nr;f>>nr;auto &vec=completions[j][pat];vec.resize(nr);for(auto &r:vec){for(int &v:r.first)f>>v;for(int&v:r.second)f>>v;}}}if(!f)exit(5);}

using M1820=bitset<1820>;using W64=array<unsigned char,64>;using K6=array<int,6>;
map<pair<int,int>,M1820> poolmap;array<int,99>hostall[1820];map<K6,map<W64,M1820>> sixreg;
void readall(){ifstream in("light-hosts-all.dat");for(int h=0;h<1820;h++){map<int,int>ct;for(int i=0;i<83;i++){int m;in>>m;hostall[h][i]=m;poolmap[{m,++ct[m]}].set(h);}for(int i=0;i<16;i++)hostall[h][83+i]=core[i];}if(!in)exit(111);}
W64 sixhist(const int *H,const K6&k){W64 v{};for(int z=0;z<99;z++){int m=0;for(int i=0;i<6;i++)m|=((H[z]>>k[i])&1)<<i;v[m]++;}return v;}
bool backward(int id,const array<int,26>&M,const array<int,16>&perm){
 int nam[6],ct=0;for(int m:{G[id].p,G[id].n})for(;m;m&=m-1)nam[ct++]=__builtin_ctz(m);
 M1820 avail;avail.set();map<int,int> used;
 int marked=G[id].p|G[id].n;
 for(int i=0;i<16;i++)if(!(marked>>i&1)){int m=0;for(int u=0;u<16;u++){int v=u<6?nam[u]:u+10;if(M[i]>>v&1)m|=1<<perm[u];}auto it=poolmap.find({m,++used[m]});if(it==poolmap.end())return false;avail&=it->second;if(avail.none())return false;}
 K6 gkey,fkey;copy_n(perm.begin(),6,gkey.begin());copy_n(nam,6,fkey.begin());
 if(!sixreg.count(gkey)){auto &z=sixreg[gkey];for(int h=0;h<1820;h++)z[sixhist(hostall[h].data(),gkey)].set(h);}
 int H[99];copy_n(mask16,83,H);copy_n(core,16,H+83);auto &z=sixreg[gkey];auto it=z.find(sixhist(H,fkey));
 return it!=z.end()&&(avail&it->second).any();
}
struct Named{T10 order;vector<T10> const*boards;};
map<pair<int,T10>,vector<T10>> allboards;
Named named(int g,U p,U n) {
 int sig=G[g].p|G[g].n;vector<array<int,3>> K;for(int sg=0;sg<=1;sg++)for(U b=sg?n:p;b;b&=b-1){int i=idx(b),m=mask16[i];K.push_back({((m&sig)<<1)|sg,(m<<1)|sg,i});}
 sort(K.begin(),K.end());T10 key{},pat{},order{};for(int j=0;j<10;j++){key[j]=K[j][1];pat[j]=K[j][0];order[j]=K[j][2];}
 auto jt=allboards.find({g,key});if(jt!=allboards.end())return {order,&jt->second};
 auto &out=allboards[{g,key}];auto &rows=completions[g][pat];for(auto &rr:rows){auto &r=rr.first;array<int,26>M{};for(int i=0;i<16;i++)M[i]=core[i];for(int t=0;t<10;t++){int m=key[t]>>1;M[t+16]=m|(r[t]<<16);for(int x=m;x;x&=x-1)M[__builtin_ctz(x)]|=1<<(t+16);}bool ok=true;
 for(int v=16;v<26&&ok;v++)for(int w=0;w<v;w++)if(__builtin_popcount(M[v]&M[w])+int(M[v]>>w&1)>2){ok=false;break;}
 if(ok&&backward(g,M,rr.second))out.push_back(r);}return {order,&out};
}
bool boardok(int g,U p,U n){return !named(g,p,n).boards->empty();}
struct pool {U used,privateplus;int lim;vector<int>v;};
struct rolec {array<unordered_map<int,vector<U>>,2>pop;};
vector<pair<U,U>> sols[80];
int MAXS=100000;
bool completion(int f,U plus,U minus){
 set<pair<U,U>> out;
 if(plus&minus)return false;auto&g=G[f];int gl=g.p|g.n;int mm[2]={g.p,g.n};U forced[2]={plus,minus};int mx[2][16],c0[2][16];
 for(int s=0;s<2;s++)for(int i=0;i<16;i++){c0[s][i]=__builtin_popcount(core[i]&mm[s]);mx[s][i]=(gl>>i&1)?(mm[s]>>i&1?0:4):2;if(c0[s][i]>mx[s][i])return false;}
 for(auto&d:g.ds){
 rolec bound;bool skip=false,success=false;
 for(int s=0;s<2&&!skip;s++){
  array<int,16> c;for(int i=0;i<16;i++)c[i]=c0[s][i];
  map<int,U> cnt,ff;for(int t=0;t<83;t++){if(forced[1-s]&bit(t))continue;int k=mask16[t]&gl;cnt[k]|=bit(t);if(forced[s]&bit(t))ff[k]|=bit(t);}
  vector<pair<int,U>> req;U used=0;
  for(auto [k,m]:cnt){int n=d.count(k)?d.at(k)[s]:0;U u=ff[k];if(pc(u)>n||pc(m)<n){skip=true;break;}used|=u;
   for(U b=u;b;b&=b-1){int t=idx(b);for(int a=mask16[t];a;a&=a-1)++c[__builtin_ctz(a)];}
   if(n>pc(u))req.push_back({n-pc(u),m^u});}
  for(auto&[k,v]:d)if(pc(cnt[k])<v[s])skip=true;
  for(int i=0;i<16;i++)if(c[i]>mx[s][i])skip=true;if(skip)break;
  sort(req.begin(),req.end(),[](auto a,auto b){return pc(a.second)<pc(b.second);});
  auto dfs=[&](auto &&self,int t,int left,U avail,U use)->bool{
   if(!left){
    if(t==(int)req.size()){
     int code=0,hi=0;for(int i=0;i<16;i++){if(gl>>i&1){if(c[i]!=mx[s][i])return false;}else {code=3*code+c[i];hi+=(c[i]==2);}}
     if(hi>8)return false;
     if(s==0){bound.pop[0][code].push_back(use);return false;}
     auto it=bound.pop[0].find(code);if(it!=bound.pop[0].end())for(auto v:it->second)if(!(v&use)&&boardok(f,v,use)){out.insert({v,use});if((int)out.size()>=MAXS)return true;}
     return false;
    }
    auto&r=req[t];return self(self,t+1,r.first,r.second,use);
   }
   while(pc(avail)>=left){U b=avail&-avail;avail^=b;int w=idx(b),m=mask16[w];bool good=true;
    for(int i=m;i;i&=i-1){int a=__builtin_ctz(i);if(++c[a]>mx[s][a])good=false;}
    if(good&&self(self,t,left-1,avail,use|b))return true;
    for(int i=m;i;i&=i-1)--c[__builtin_ctz(i)];
   }return false;
  };
  if(dfs(dfs,0,0,0,used)){sols[f].assign(out.begin(),out.end());return true;}
  if(s==0&&bound.pop[0].empty())skip=true;
 }
 }
 sols[f].assign(out.begin(),out.end());return !out.empty();
}

struct SS{U p,n;int id=-1;}; SS pad(int id,pair<U,U>a){return {a.first|(U(G[id].p)<<83),a.second|(U(G[id].n)<<83),id};}
bool never(int i,int j){if(i>j)swap(i,j);if(i>=83)return !(core[i-83]>>(j-83)&1);if(j>=83)return !(mask16[i]>>(j-83)&1);return __builtin_popcount(mask16[i]&mask16[j])>=2;}
bool gcompat(SS A,SS B){U cells[]={A.p&B.p,A.n&B.n,A.p&B.n,A.n&B.p};int a[4];for(int i=0;i<4;i++){a[i]=pc(cells[i]);if(a[i]>2)return false;}int j=abs(a[0]+a[1]-a[2]-a[3]);if(j==3||j>4)return false;
 for(int i=0;i<4;i++)if(a[i]==2){if(a[i^1]!=2||a[i^2]>1||a[i^2]!=a[i^3])return false;for(U u=cells[i];u;u&=u-1)for(U v=cells[i^1];v;v&=v-1)if(never(idx(u),idx(v)))return false;}
 return true;
}
unsigned long long tries;

bool finitegram(vector<SS>const&X){
 int n=int(X.size())+1;if(n<6)return true;int T[16][16]={};static int iv[]={0,1,4,5,2,3,6};
 for(int i=0;i<n;i++)T[i][i]=2;for(int i=1;i<n;i++){T[0][i]=T[i][0]=2;auto a=X[i-1];for(int j=1;j<i;j++){auto b=X[j-1];int v=pc(a.p&b.p)+pc(a.n&b.n)-pc(a.p&b.n)-pc(a.n&b.p);T[i][j]=T[j][i]=(v+28)%7;}}
 int k=0,det=1;for(;k<n;k++){int p=k;while(p<n&&!T[p][p])p++;
  if(p==n){for(int i=k;i<n&&p==n;i++)for(int j=i+1;j<n;j++)if(T[i][j]){int d=(2*T[i][j])%7;
   for(int t=k;t<n;t++)if(t!=i)T[i][t]=T[t][i]=(T[i][t]+T[j][t])%7;T[i][i]=d;p=i;break;}if(p==n)break;}
  if(p!=k){for(int j=0;j<n;j++)swap(T[k][j],T[p][j]);for(int j=0;j<n;j++)swap(T[j][k],T[j][p]);}
  int v=T[k][k];det=det*v%7;for(int i=k+1;i<n;i++)for(int j=i;j<n;j++){int w=(T[i][j]+343-T[i][k]*iv[v]*T[k][j])%7;T[i][j]=T[j][i]=w;}
  if(k>=6)return false;
 }
 return k<6||det==1||det==2||det==4;
}
bool reverseMatch(SS g,U M[],U hi[]){
 const U out=bit(83)-1;int id=g.id,sig=G[id].p|G[id].n;
 vector<array<int,3>> items;for(int s=0;s<=1;s++)for(U x=(s?g.n:g.p)&out;x;x&=x-1){int v=idx(x);items.push_back({2*(mask16[v]&sig)+s,2*mask16[v]+s,v});}
 sort(items.begin(),items.end());T10 pat{};int site[16];int n=0;for(int a:{G[id].p,G[id].n})for(;a;a&=a-1)site[n++]=83+__builtin_ctz(a);
 for(int i=0;i<10;i++){pat[i]=items[i][0];site[6+i]=items[i][2];}
 vector<pair<int,int>> ranges; // 16-bit masks in canonical order site[].
 U sup=g.p|g.n;
 for(int y=0;y<99;y++)if(!(sup&bit(y))){
  int lo=0,up=0;for(int i=0;i<16;i++){lo|=int((M[y]>>site[i])&1)<<i;up|=int((hi[y]>>site[i])&1)<<i;}
  ranges.emplace_back(lo,up);
 }
 auto &rows=completions[id][pat];for(auto &rw:rows){auto &r=rw.first;auto &perm=rw.second;bool ok=true;
  for(int i=0;i<10&&ok;i++)for(int j=0;j<10;j++){int v=site[6+i],w=site[6+j];if((r[i]>>j&1)?!(hi[v]&bit(w)):(M[v]&bit(w))!=0){ok=false;break;}}
  if(!ok)continue;
  map<pair<int,int>,int> hist;map<int,int> fixed;map<int,int> hist6;K6 k;
  for(int j=0;j<6;j++)k[j]=perm[j];int proj=0;for(auto j:k)proj|=1<<j;
  for(auto [lo,up]:ranges){
   int a=0,b=0;for(int i=0;i<16;i++){a|=((lo>>i)&1)<<perm[i];b|=((up>>i)&1)<<perm[i];}
   hist[{a,b}]++;if(a==b)fixed[a]++;if((a^b)&proj)exit(77);hist6[a&proj]++;
  }
  M1820 avail;avail.set();for(auto [a,qty]:fixed){auto it=poolmap.find({a,qty});if(it==poolmap.end()){avail.reset();break;}avail&=it->second;}if(avail.none())continue;
  // The 6 named sites on f determine a split into small independent matching problems.
  W64 want{};for(int y=0;y<99;y++){int mk=0;for(int j=0;j<6;j++)mk|=int((M[y]>>site[j])&1)<<j;want[mk]++;}
  if(!sixreg.count(k)){auto &z=sixreg[k];for(int h=0;h<1820;h++)z[sixhist(hostall[h].data(),k)].set(h);}auto it=sixreg[k].find(want);if(it==sixreg[k].end())continue;avail&=it->second;
  for(size_t H=avail._Find_first();H<1820;H=avail._Find_next(H)){
   map<int,int> freq;for(int j=0;j<83;j++)freq[hostall[H][j]]++;for(auto[q,v]:fixed)freq[q]-=v;
   map<int,vector<pair<U,int>>> L;vector<int> masks;for(auto [mm,qt]:freq)for(int i=0;i<qt;i++)masks.push_back(mm);
   for(auto [qr,qt]:hist)if(qr.first!=qr.second){auto [a,b]=qr;U c=0;for(int j=0;j<(int)masks.size();j++){int v=masks[j];if(!(a&~v)&&!(v&~b))c|=bit(j);}if(pc(c)<qt){ok=false;break;}L[a&proj].emplace_back(c,qt);}
   if(!ok){ok=true;continue;}for(auto &[m,ls]:L){vector<U> rows_;for(auto [a,v]:ls)for(int j=0;j<v;j++)rows_.push_back(a);
    sort(rows_.begin(),rows_.end(),[](U a,U b){return pc(a)<pc(b);});int used[83];fill_n(used,83,-1);
    for(int j=0;j<(int)rows_.size();j++){U seen=0;auto aug=[&](auto&&self,int i)->bool{for(U cand=rows_[i]&~seen;cand;cand&=cand-1){
     int k=idx(cand);if(seen&bit(k))continue;seen|=bit(k);if(used[k]<0||self(self,used[k])){used[k]=i;return true;}}
     return false;};if(!aug(aug,j)){ok=false;break;}}
    if(!ok)break;
   }if(ok)return true;ok=true;
  }
 }return false;
}

// A single adjacency row is a 0-1 feasibility problem. If the node budget
// is exhausted return true (unknown); only a complete tree excludes a row.
struct Quota{U set;int low,high;};
bool rowdual(int who,U*M,U*hi,vector<SS>const&X){
 U all=bit(99)-1,H=0,B=0,Y=0;for(int i=0;i<83;i++){int d=__builtin_popcount(mask16[i]);if(!d)B|=bit(i);else if(d==4)H|=bit(i);else Y|=bit(i);}
 vector<Quota> Q;auto add=[&](U m,int a,int b){Q.push_back({m,a,b});};
 add(all,14,14);
 for(int i=0;i<99;i++)if(i!=who){if(M[i]==hi[i])add(M[i]|bit(i),2,2);
 else{add(M[i]|bit(i),0,2);add(hi[i]|bit(i),2,15);}}
 if(H&bit(who)){add(B,4,4);add(Y,6,6);}
 int off=Y&bit(who)?1:-2,ub=(B&bit(who))?5:3;
 for(auto a:X){int s=((a.p&bit(who))?1:(a.n&bit(who))?-1:0);if(s){add(a.p,s<0?4:0,s<0?4:0);add(a.n,s>0?4:0,s>0?4:0);}else{add(a.p,0,2);add(a.n,0,2);}}
 int budget=7000;
 auto dfs=[&](auto&&self,U m,U h)->bool{if(--budget<0)return true;
  U alt=0;int best=1000,altmin=0;
  auto con=[&](U set,int a,int b)->bool{int x=pc(m&set),y=pc(h&set);if(x>b||y<a)return false;
   U free=(h^m)&set;if(!free)return true;if(x==b){h&=~free;return true;}if(y==a){m|=free;return true;}
   if(x<a||y>b){int d=pc(free);if(d<best){best=d;alt=free;altmin=a-x;}}return true;};
  for(;;){U m0=m,h0=h;best=1000;alt=0;for(auto&q:Q)if(!con(q.set,q.low,q.high))return false;
    if(!(H&bit(who))){int a=max(pc(m&H),pc(m&B)-off),b=min({pc(h&H),pc(h&B)-off,ub});if(B&bit(who))a=max(a,2);if(a>b||!con(H,a,b)||!con(B,a+off,b+off))return false;}
    for(auto g:X)if(!((g.p|g.n)&bit(who))){int a=max(pc(m&g.p),pc(m&g.n)),b=min({2,pc(h&g.p),pc(h&g.n)});if(a>b||!con(g.p,a,b)||!con(g.n,a,b))return false;
     if(a<b){if(int d=pc((h^m)&g.p);d<best){best=d;alt=(h^m)&g.p;altmin=a-pc(m&g.p);}}}
    if(m==m0&&h==h0)break;
  }
  if(m==h)return true;
  if(!alt)alt=h^m;
  U e=alt&-alt;return altmin>0?(self(self,m|e,h)||self(self,m,h^e)):(self(self,m,h^e)||self(self,m|e,h));
 };
 return dfs(dfs,M[who],hi[who]);
}

int TREEB=500;static unsigned long long treeNodes=0,budgetStops=0;
U yesE[99]={},noE[99]={};
bool getFanos(vector<SS>const&X,vector<SS>&W){
 for(auto g:X){if(G[g.id].near)continue;
  int a=83+__builtin_ctz(G[g.id].n&255),b=83+__builtin_ctz(G[g.id].p&~255);U aa=U(core[a-83])<<83,ab=U(core[b-83])<<83;
  for(int y=0;y<83;y++){if((mask16[y]>>(a-83))&1)aa|=bit(y);if((mask16[y]>>(b-83))&1)ab|=bit(y);}
  if(aa&bit(b))exit(152);
  U p=0,n=0;for(int y=0;y<99;y++){int h=(y<83?0:(y<91?1:-1)) - int((g.p>>y)&1)+int((g.n>>y)&1)-3*(y==a)+3*(y==b)+int((aa>>y)&1)-int((ab>>y)&1);
   if(abs(h)>1)return false;if(h==1)p|=bit(y);if(h==-1)n|=bit(y);}
  if(pc(p)!=7||pc(n)!=7)return false;
  for(auto k:W){int q=abs(pc(p&k.p)+pc(n&k.n)-pc(n&k.p)-pc(p&k.n));if(q!=1&&q!=2&&q!=4&&q!=14)return false;}
  W.push_back({p,n,-1});
 }return true;
}

struct Bar123{U p,n;int a,b;};
bool get123(vector<SS>const&X,vector<Bar123>&W){
 set<pair<U,U>> seen;
 for(auto g:X){if(!G[g.id].near)continue;
  int a=83+__builtin_ctz(G[g.id].n&255),b=83+__builtin_ctz(G[g.id].p&~255);U aa=U(core[a-83])<<83,ab=U(core[b-83])<<83;
  for(int y=0;y<83;y++){if((mask16[y]>>(a-83))&1)aa|=bit(y);if((mask16[y]>>(b-83))&1)ab|=bit(y);}
  if(!(aa&bit(b)))exit(151);
  for(int side=0;side<2;side++){U p=0,n=0;for(int y=0;y<99;y++){int v=(y<83?0:(y<91?1:-1))-int((g.p>>y)&1)+int((g.n>>y)&1);
   int c=!side?3*(y==a)-int((aa>>y)&1)-v:v+3*(y==b)-int((ab>>y)&1);
   if(abs(c)>1)return false;if(c==1)p|=bit(y);if(c==-1)n|=bit(y);}
   if(pc(p)!=6||pc(n)!=17||(p&(bit(a)|bit(b)))!=(bit(a)|bit(b)))return false;W.push_back({p,n,a,b});
  }
 }return true;
}

bool graphok(vector<SS>const& X,bool strong=false,int depth=0){
 if(strong){if(!depth){fill_n(yesE,99,U(0));fill_n(noE,99,U(0));TREEB=500;} if(--TREEB<0){++budgetStops;return true;}++treeNodes;}
 if(!finitegram(X))return false;vector<SS> W;if(!getFanos(X,W))return false;vector<Bar123>T;if(!get123(X,T))return false;
 U M[99]={},I[99]={}; // all known neighbours and all known incompatible pairs
 for(int i=0;i<16;i++)M[i+83]=U(core[i])<<83;
 for(int v=0;v<83;v++){M[v]=U(mask16[v])<<83;for(int j=mask16[v];j;j&=j-1)M[83+__builtin_ctz(j)]|=bit(v);}
 U B=0,Y=0,H=0;for(int i=0;i<83;i++){int k=__builtin_popcount(mask16[i]);if(k==0)B|=bit(i);else if(k==2)Y|=bit(i);else if(k==4)H|=bit(i);else exit(18);}
 for(U g=H;g;g&=g-1)I[idx(g)]|=H; if(strong)for(int i=0;i<83;i++){M[i]|=yesE[i];I[i]|=noE[i];}
 for(auto t:T)for(U b=t.p;b;b&=b-1){int i=idx(b);I[i]|=t.p&~(i==t.a?bit(t.b):i==t.b?bit(t.a):U(0));}
 for(auto g:W)for(auto c:{g.p,g.n})for(U t=c;t;t&=t-1)I[idx(t)]|=c;
 for(auto g:X)for(auto c:{g.p,g.n})for(U t=c;t;t&=t-1)I[idx(t)]|=c;
 for(int i=0;i<(int)X.size();i++)for(int j=0;j<i;j++){
  for(auto b:{X[j],SS{X[j].n,X[j].p}}){U p=X[i].p&b.p,n=X[i].n&b.n;if(pc(p)!=2)continue;
   if(pc(n)!=2)return false;for(U t=p;t;t&=t-1){int u=idx(t);if(n&I[u])return false;M[u]|=n;}for(U t=n;t;t&=t-1)M[idx(t)]|=p;}
 }
 vector<Named> D;U outs=bit(83)-1;
 for(auto g:X){auto d=named(g.id,g.p&outs,g.n&outs);D.push_back(d);for(int i=0;i<10;i++){int mn=1023,mx=0;for(auto&R:*d.boards){mn&=R[i];mx|=R[i];}for(int j=0;j<10;j++){U B=bit(d.order[j]);if(mn>>j&1)M[d.order[i]]|=B;if(!(mx>>j&1))I[d.order[i]]|=B;}}}
 // Include the full 83 named vertices of the fixed host; their unspecified outside edges only increase known degree/codegree.
 for(int u=0;u<99;u++){
  if(pc(M[u])>14||(M[u]&I[u]))return false;
  for(int v=0;v<u;v++)if(pc(M[u]&M[v])+int((M[u]>>v)&1)>2)return false;

 }
 for(auto w:W)for(int y=83;y<99;y++){int a=pc(M[y]&w.p),b=pc(M[y]&w.n);
  if(w.p&bit(y)){if(a||b!=4)return false;}else if(w.n&bit(y)){if(b||a!=4)return false;}else if(a!=b||a>1)return false;}
 for(auto w:T)for(int y=83;y<99;y++){int p=pc(M[y]&w.p),n=pc(M[y]&w.n),v=int((w.p>>y)&1)-int((w.n>>y)&1);
 if(n!=p+2+4*v)return false;if(!v&&p>3)return false;if(v<0&&n>2)return false;}
 if(!strong)return true;
 U hi[99],all=bit(99)-1;bool changed=false;
 for(int i=0;i<99;i++)hi[i]=i>=83?M[i]:(((bit(83)-1)|M[i])&~I[i]&~bit(i));
 auto restrict=[&](int i,U set,int a,int b){int n=pc(set&M[i]),m=pc(set&hi[i]);if(n>b||m<a)return false;
  U gap=(hi[i]^M[i])&set;if(!gap)return true;
  if(n==b){hi[i]&=~gap;while(gap){int k=idx(gap);gap&=gap-1;hi[k]&=~bit(i);}changed=true;}
  else if(m==a){M[i]|=gap;while(gap){int k=idx(gap);gap&=gap-1;M[k]|=bit(i);}changed=true;}
  return true;};
 vector<array<U,3>> col;for(auto g:X){U w=all^(g.p|g.n);col.push_back({w,w,w});}
 do{changed=false;
 for(auto w:T){int low=0,up=0,ci=0;for(U u=w.n;u;u&=u-1){int y=idx(u);low+=pc(w.n&M[y]);up+=pc(w.n&hi[y]);}
  if(low>4||up<4)return false;
  if(low==4||up==4)for(U u=w.n;u;u&=u-1){int y=idx(u);U tar=(low==4?M[y]:hi[y])&w.n;int n=pc(tar);if(!restrict(y,w.n,n,n))return false;}
  for(int y=0;y<99;y++){int val=int((w.p>>y)&1)-int((w.n>>y)&1),off=2+4*val;
   int a=max(pc(M[y]&w.p),pc(M[y]&w.n)-off),b=min(pc(hi[y]&w.p),pc(hi[y]&w.n)-off);
   if(!val)b=min(b,3);if(val<0)b=min(b,3);if(val>0){int actual=(y==w.a||y==w.b);a=max(a,actual);b=min(b,actual);}
   if(a>b||!restrict(y,w.p,a,b)||!restrict(y,w.n,a+off,b+off))return false;
   ci+=a*(a-1)/2;
  }if(ci>29)return false;
 }
 for(auto&d:D){T10 must{},can{},a,b; a.fill(1023);b.fill(0);int live=0;
 for(int i=0;i<10;i++)for(int j=0;j<10;j++){int y=d.order[j];if(M[d.order[i]]&bit(y))must[i]|=1<<j;if(hi[d.order[i]]&bit(y))can[i]|=1<<j;}
 for(auto&R:*d.boards){bool ok=true;for(int i=0;i<10&&ok;i++)ok=!(must[i]&~R[i])&&!(R[i]&~can[i]);if(ok){++live;for(int i=0;i<10;i++)a[i]&=R[i],b[i]|=R[i];}}
 if(!live)return false;for(int i=0;i<10;i++){U add=0,rem=0;for(int j=0;j<10;j++){if(a[i]>>j&1)add|=bit(d.order[j]);if(!(b[i]>>j&1))rem|=bit(d.order[j]);}
 if(!restrict(d.order[i],add,pc(add),pc(add))||!restrict(d.order[i],rem,0,0))return false;}}
 for(int i=0;i<83;i++){
  if(H&bit(i)){if(!restrict(i,Y,6,6)||!restrict(i,B,4,4))return false;}
  else{int off=(B&bit(i))?-2:1; // number in B is number in H, plus offset; for a blind site deg_B=deg_H-2
   int a=max(pc(M[i]&H),pc(M[i]&B)-off),b=min(pc(hi[i]&H),pc(hi[i]&B)-off);
   if(B&bit(i)){a=max(a,2);b=min(b,5);}else b=min(b,3);
   if(a>b||!restrict(i,H,a,b)||!restrict(i,B,a+off,b+off))return false;
  }
  if(!restrict(i,all,14,14))return false;
 for(auto w:W){if(w.p&bit(i)){if(!restrict(i,w.n,4,4))return false;}else if(w.n&bit(i)){if(!restrict(i,w.p,4,4))return false;}
 else{int a=max(pc(M[i]&w.p),pc(M[i]&w.n)),b=min({1,pc(hi[i]&w.p),pc(hi[i]&w.n)});if(a>b||!restrict(i,w.p,a,b)||!restrict(i,w.n,a,b))return false;}}
  for(int j=83;j<99;j++){int need=2-int(M[i]>>j&1);if(!restrict(i,M[j],need,need))return false;}
  for(auto g:X){int s=(g.p>>i&1)?1:(g.n>>i&1)?-1:0;if(s){if(!restrict(i,s>0?g.n:g.p,4,4))return false;}else{
   int a=max(pc(g.p&M[i]),pc(g.n&M[i])),b=min(2,min(pc(g.p&hi[i]),pc(g.n&hi[i])));if(a>b||!restrict(i,g.p,a,b)||!restrict(i,g.n,a,b))return false;}}
 }
 for(int i=0;i<99;i++)for(int j=0;j<i;j++){
  U c=M[i]&M[j],d=hi[i]&hi[j];int n=pc(c),m=pc(d);bool ad=M[i]&bit(j),maybe=hi[i]&bit(j);
  if(n>2||m<1||(ad&&n>1)||(!maybe&&m<2))return false;
  if(!ad&&maybe){if(n==2){hi[i]&=~bit(j);hi[j]&=~bit(i);maybe=0;changed=true;}
   else if(m==1){M[i]|=bit(j);M[j]|=bit(i);ad=1;changed=true;}
  }
  int upper=2-ad,lower=2-maybe;
  if(n==upper){U extra=d&~c;U ip=M[j]&extra,jp=M[i]&extra;if(!restrict(i,ip,0,0)||!restrict(j,jp,0,0))return false;}
  if(m==lower){if(!restrict(i,d,m,m)||!restrict(j,d,m,m))return false;}
 }
// Generalized actual exterior partition for *each* satellite. col[j][h] represents
// all exterior vertices which can have ordinary height h. Use exact incidences
// of an ordinary, never a guessed consensus colouring or an unproved exclusion.
for(int jj=0;jj<(int)X.size();jj++){
 auto f=X[jj];U supp=f.p|f.n;auto &p=col[jj];int qty[3]={11,64,8};U de[3];
 for(int h=0;h<3;h++)de[h]=p[h]&~(p[(h+1)%3]|p[(h+2)%3]);
 for(int h=0;h<3;h++){if(pc(de[h])>qty[h]||pc(p[h])<qty[h])return false;
  auto drop=[&](int t,U b){if(b&p[t]){p[t]&=~b;changed=true;}};
  if(pc(de[h])==qty[h])drop(h,~de[h]);if(pc(p[h])==qty[h]){drop((h+1)%3,p[h]);drop((h+2)%3,p[h]);}}
 if((p[0]|p[1]|p[2])!=(all^supp))return false;
 for(int h=0;h<3;h++)de[h]=p[h]&~(p[(h+1)%3]|p[(h+2)%3]);
 for(int i=0;i<99;i++){U ii=bit(i);
 int lo[3],ub[3],low[3]={15,15,15},high[3]={-1,-1,-1};for(int h=0;h<3;h++){lo[h]=pc(M[i]&de[h]);ub[h]=pc(hi[i]&p[h]);}
 if(supp&ii){const int ns[3]={0,8,2};for(int h=0;h<3;h++)low[h]=high[h]=ns[h];}
 else{int a=max(pc(f.p&M[i]),pc(f.n&M[i])),b=min(pc(f.p&hi[i]),pc(f.n&hi[i]));
 for(int h=0;h<3;h++)if(ii&p[h]){bool ok=false;
 if(a<=h&&h<=b)for(int n0=0;n0<=(h==0?3:4);n0++){
 int n2=n0+(h==0?2:h==1?-1:-4),n1=14-2*h-n0-n2;int ns[3]={n0,n1,n2};bool may=1;
 for(int g=0;g<3;g++)if(ns[g]<lo[g]||ns[g]>ub[g])may=0;
 if(!may)continue;ok=true;for(int g=0;g<3;g++){low[g]=min(low[g],ns[g]);high[g]=max(high[g],ns[g]);}}
 if(!ok){p[h]^=ii;changed=true;}}}
 for(int g=0;g<3;g++){if(lo[g]>high[g]||ub[g]<low[g])return false;
 if(!restrict(i,de[g],0,high[g])||!restrict(i,p[g],low[g],14))return false;}
 if(!(supp&ii)){int h0=3,h1=-1;for(int h=0;h<3;h++)if(p[h]&ii)h0=min(h0,h),h1=max(h1,h);
 if(h0>h1||!restrict(i,f.p,h0,h1)||!restrict(i,f.n,h0,h1))return false;}
 }
}

 }while(changed);for(auto g:X)if(!reverseMatch(g,M,hi))return false;
 if(!depth){
 static int n=0;++n;auto str=[](U v){ostringstream o;o<<hex<<(unsigned long long)(v>>64)<<setw(16)<<setfill('0')<<(unsigned long long)v;return o.str();};
 ofstream o("near3emitall.raw",ios::app);o<<"FRAME "<<n<<"\n";for(auto g:X)o<<"S "<<g.id<<" "<<str(g.p)<<" "<<str(g.n)<<"\n";
 for(auto w:T)o<<"R "<<w.a<<" "<<w.b<<" "<<str(w.p)<<" "<<str(w.n)<<"\n";
 for(int j=0;j<99;j++)o<<"V "<<str(M[j])<<" "<<str(hi[j])<<"\n";o<<"END\n";return false;}

 vector<int> ord(83);iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int i,int j){return pc(hi[i]^M[i])<pc(hi[j]^M[j]);});
 for(int v:ord)if(!rowdual(v,M,hi,X))return false;
// The eight physical height-two vertices have four anchor neighbours, no
// neighbours among the remaining height-two sites, six height-one and four blind.
// Enumerate their literal rows, without mixing independent witnesses from different rows.
struct HBank{int mask;U y;};static int hcache[83][16];static vector<U> yl[83];
auto highY=[&](int v)->vector<U> const&{
 // Cache guarded by equality on all 83 anchor masks.
 static vector<int> lastmask;if(lastmask.size()!=83||!equal(lastmask.begin(),lastmask.end(),mask16)){
   lastmask.assign(mask16,mask16+83);for(auto &row:yl)row.clear();memset(hcache,0,sizeof(hcache));}
 if(hcache[v][0])return yl[v];hcache[v][0]=1;
 int target[16]={};for(int i=0;i<16;i++)target[i]=2-((mask16[v]>>i)&1)-__builtin_popcount(mask16[v]&core[i]);vector<int> edges[8];
 for(int y=0;y<83;y++)if(__builtin_popcount(mask16[y])==2){int pos=mask16[y]&255,n=(mask16[y]>>8)&255;if(__builtin_popcount(pos)!=1||__builtin_popcount(n)!=1)exit(191);edges[__builtin_ctz(pos)].push_back(y);}
 auto run=[&](auto &&self,int i,int offset,int left,U s)->void{
 if(i==8){for(int j=8;j<16;j++)if(target[j])return;if(pc(s)!=6)exit(192);yl[v].push_back(s);return;}
 if(!left){self(self,i+1,0,i==7?0:target[i+1],s);return;}
 if(left<0)return;
 for(int t=offset;t+left<=int(edges[i].size());t++){int b=edges[i][t],j=__builtin_ctz(mask16[b]&~255);if(target[j]<=0)continue;--target[j];self(self,i,t+1,left-1,s|bit(b));++target[j];}
 };
 run(run,0,0,target[0],0);return yl[v];
};
int bh=-1;vector<U> hs;
for(U hhh=H;hhh;hhh&=hhh-1){int v=idx(hhh);if(hi[v]==M[v])continue;vector<U> ys;
 for(U u:highY(v))if(!(u&~hi[v])&&!((M[v]&Y)&~u))ys.push_back(u);
 if(ys.empty())return false;
 U mn=M[v]&B,mx=hi[v]&B;vector<U>bs;auto pick=[&](auto&&rec,U all,U b,int need)->void{if(need<0)return;if(!need){bs.push_back(b);return;}while(pc(all)>=need){U e=all&-all;all^=e;rec(rec,all,b|e,need-1);}};pick(pick,mx^mn,mn,4-pc(mn));if(bs.empty())return false;
 vector<U> permitted;bool overflow=false;int bound=bh<0?12:int(hs.size())-1;
 for(auto y:ys){for(auto b:bs){U row=y|b|(M[v]&~(bit(83)-1));bool ok=true;
 auto eq=[&](U p,U n,int q){int d=int(p>>v&1)-int(n>>v&1);return pc(n&row)-pc(p&row)==4*d+2*q;};
 for(auto g:X)if(!eq(g.p,g.n,0)){ok=false;break;}if(!ok)continue;
 for(auto g:W)if(!eq(g.p,g.n,0)||(!((g.p|g.n)&bit(v))&&pc(g.p&row)>1)){ok=false;break;}if(!ok)continue;
 for(auto g:T)if(!eq(g.p,g.n,1)){ok=false;break;}if(!ok)continue;
 for(int u=0;u<99;u++)if(u!=v){int k=2-int(row>>u&1);if(pc(row&M[u])>k||pc(row&hi[u])<k){ok=false;break;}}
 if(ok){permitted.push_back(row);if(int(permitted.size())>bound){overflow=true;break;}}
 }if(overflow)break;}
 if(!overflow){if(permitted.empty())return false;bh=v;hs=move(permitted);}
}
if(bh>=0){array<U,99> saveY,saveN;copy_n(yesE,99,saveY.begin());copy_n(noE,99,saveN.begin());
 for(U row:hs){for(int i=0;i<83;i++)if(i!=bh){if(row&bit(i)){yesE[bh]|=bit(i);yesE[i]|=bit(bh);}else{noE[bh]|=bit(i);noE[i]|=bit(bh);}}
 bool ok=graphok(X,true,depth+1);copy(saveY.begin(),saveY.end(),yesE);copy(saveN.begin(),saveN.end(),noE);if(ok)return true;}
 return false;}


 /* All companion and single-row checks passed. Now test both states of a real undetermined edge. */ int score=-1,i1=-1,j1=-1;U inner=0;int wt[83]={};for(auto g:X){for(U x=(g.p|g.n)&(bit(83)-1);x;x&=x-1)++wt[idx(x)];}
 for(int i=0;i<83;i++)if(wt[i])inner|=bit(i);
 for(int i=0;i<83;i++){U blank=(hi[i]^M[i])&inner&(bit(i)-1);for(;blank;blank&=blank-1){int j=idx(blank);bool same=false;for(auto g:X)if(((g.p|g.n)&bit(i))&&((g.p|g.n)&bit(j))){same=true;break;}
   int pri=100*same+5*(wt[i]+wt[j])+int(bool(H&bit(i)))+int(bool(H&bit(j)));if(pri>score)score=pri,i1=i,j1=j;}}
 if(i1<0)return true;
 int i=i1,j=j1;
 yesE[i]|=bit(j);yesE[j]|=bit(i);bool y=graphok(X,true,depth+1);yesE[i]^=bit(j);yesE[j]^=bit(i);
 if(y)return true;
 noE[i]|=bit(j);noE[j]|=bit(i);bool n=graphok(X,true,depth+1);noE[i]^=bit(j);noE[j]^=bit(i);return n;
}
bool joint(vector<vector<SS>>&V,int i,vector<SS>&X){
 if(V.empty())return graphok(X,true);
 int mi=0;for(int t=1;t<(int)V.size();t++)if(V[t].size()<V[mi].size())mi=t;
 map<int,U>maskGroups;for(int v=0;v<83;v++)maskGroups[mask16[v]]|=bit(v);
 vector<U> bins;for(auto [k,v]:maskGroups)if(v&(v-1))bins.push_back(v);
 for(auto a:X){vector<U>nxt;for(U b:bins)for(U u:{b&a.p,b&a.n,b&~(a.p|a.n)})if(u&(u-1))nxt.push_back(u);swap(bins,nxt);}
 set<pair<U,U>> seen;
 for(auto g:V[mi]){
 U cp=g.p,cn=g.n;
 for(U b:bins){int pp=pc(cp&b),nn=pc(cn&b);cp&=~b;cn&=~b;for(U u=b;pp--;u&=u-1)cp|=u&-u;for(U u=b;nn--;u&=u-1)cn|=u&-u;}
 if(!seen.insert({cp,cn}).second)continue;

  tries++;vector<vector<SS>>W;bool ok=true;for(int j=0;j<(int)V.size();j++)if(j!=mi){W.emplace_back();for(auto v:V[j])if(gcompat(v,g))W.back().push_back(v);if(W.back().empty()){ok=false;break;}}
  if(ok){X.push_back(g);if((X.size()<2||graphok(X,false))&&joint(W,i+1,X))return true;X.pop_back();}
 }return false;
}
int main(int argc,char**argv){ifstream in("light-registry.dat");int L;in>>L;vector<vector<int>> hs(L,vector<int>(83));vector<int> weights(L);for(int a=0;a<L;a++){in>>weights[a];for(int&v:hs[a])in>>v;}
 U near=0;for(int i=0;i<80;i++){auto &g=G[i];in>>g.p>>g.n>>g.near;if(g.near)near|=bit(i);for(int j=0;j<80;j++){int y;in>>y;if(y)adj[i]|=bit(j);}int z;in>>z;while(z--){int nn;in>>nn;map<int,array<int,2>>d;while(nn--){int m,s,c;in>>m>>s>>c;d[m][s<0]=c;}g.ds.push_back(d);}}

 readboards();int rows8[]={43,86,89,101,149,172,178,202};for(int q=0;q<8;q++){core[q+8]=rows8[q];for(int j=0;j<8;j++)if(rows8[q]>>j&1)core[j]|=1<<(q+8);}
 readall();int last=-1,n=0,pass=0;ifstream fi(argv[1]);string l;
 while(getline(fi,l)){if(l.size()<2||l[0]!='C')continue;istringstream ll(l.substr(1));int h;ll>>h;vector<int>ss;int c;
 while(ll>>c)ss.push_back(c);if(h!=last){allboards.clear();prepare(hs[h]);copy(hs[h].begin(),hs[h].end(),mask16);last=h;}
 bool ok=true;for(int i:ss){U a=0,b=0;for(int j:ss)a|=F[i][j][0],b|=F[i][j][1];if(!completion(i,a,b)){ok=false;break;}if(sols[i].size()>=MAXS){cerr<<"UNCHECKED, assignment cap"<<endl;return 2;}}
 n++;if(n%10==0)cerr<<"at "<<n<<" live "<<pass<<" nodes "<<tries<<endl;if(ok){vector<vector<SS>> V(ss.size());for(int t=0;t<(int)ss.size();t++)for(auto ab:sols[ss[t]])V[t].push_back(pad(ss[t],ab));sort(V.begin(),V.end(),[](auto &o,auto&p){return o.size()<p.size();});vector<SS>X;if(joint(V,0,X)){pass++;cout<<l<<"\n"<<flush;}}
 }
 cerr<<n<<" checked; "<<pass<<" survive; nodes "<<tries<<" total treeNodes "<<treeNodes<<" limits "<<budgetStops<<"\n";
}
