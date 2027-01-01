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

using T10=array<int,10>;map<T10,vector<T10>> completions[80];map<pair<int,T10>,bool>quick;
void readboards(){ifstream f("light-board-registry.dat");for(int j=0;j<80;j++){int s;f>>s;for(int k=0;k<s;k++){int nn;f>>nn;T10 pat{};int t=0;while(nn--){int m,g,c;f>>m>>g>>c;while(c--)pat[t++]=(m<<1)|g;}if(t!=10)exit(4);int nr;f>>nr;auto &vec=completions[j][pat];vec.resize(nr);for(auto &r:vec)for(int &v:r)f>>v;}}if(!f)exit(5);}
bool boardok(int g,U p,U n){
 int sig=G[g].p|G[g].n;vector<pair<int,int>> K;for(int sg=0;sg<=1;sg++)for(U b=sg?n:p;b;b&=b-1){int m=mask16[idx(b)];K.emplace_back(((m&sig)<<1)|sg,(m<<1)|sg);}
 sort(K.begin(),K.end());T10 key{},pat{};for(int j=0;j<10;j++){key[j]=K[j].second;pat[j]=K[j].first;}
 auto jt=quick.find({g,key});if(jt!=quick.end())return jt->second;
 auto &rows=completions[g][pat];for(auto &r:rows){array<int,26>M{};for(int i=0;i<16;i++)M[i]=core[i];for(int t=0;t<10;t++){int m=key[t]>>1;M[t+16]=m|(r[t]<<16);for(int x=m;x;x&=x-1)M[__builtin_ctz(x)]|=1<<(t+16);}bool ok=true;
 for(int v=16;v<26&&ok;v++)for(int w=0;w<v;w++)if(__builtin_popcount(M[v]&M[w])+int(M[v]>>w&1)>2){ok=false;break;}
 if(ok)return quick[{g,key}]=true;}return quick[{g,key}]=false;
}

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

struct SS{U p,n;}; SS pad(int id,pair<U,U>a){return {a.first|(U(G[id].p)<<83),a.second|(U(G[id].n)<<83)};}
bool never(int i,int j){if(i>j)swap(i,j);if(i>=83)return !(core[i-83]>>(j-83)&1);if(j>=83)return !(mask16[i]>>(j-83)&1);return __builtin_popcount(mask16[i]&mask16[j])>=2;}
bool gcompat(SS A,SS B){U cells[]={A.p&B.p,A.n&B.n,A.p&B.n,A.n&B.p};int a[4];for(int i=0;i<4;i++){a[i]=pc(cells[i]);if(a[i]>2)return false;}int j=abs(a[0]+a[1]-a[2]-a[3]);if(j==3||j>4)return false;
 for(int i=0;i<4;i++)if(a[i]==2){if(a[i^1]!=2||a[i^2]>1||a[i^2]!=a[i^3])return false;for(U u=cells[i];u;u&=u-1)for(U v=cells[i^1];v;v&=v-1)if(never(idx(u),idx(v)))return false;}
 return true;
}
unsigned long long tries;

bool graphok(vector<SS>const& X){
 U M[99]={},I[99]={}; // all known neighbours and all known incompatible pairs
 for(int i=0;i<16;i++)M[i+83]=U(core[i])<<83;
 for(int v=0;v<83;v++){M[v]=U(mask16[v])<<83;for(int j=mask16[v];j;j&=j-1)M[83+__builtin_ctz(j)]|=bit(v);}
 for(auto g:X)for(auto c:{g.p,g.n})for(U t=c;t;t&=t-1)I[idx(t)]|=c;
 for(int i=0;i<(int)X.size();i++)for(int j=0;j<i;j++){
  for(auto b:{X[j],SS{X[j].n,X[j].p}}){U p=X[i].p&b.p,n=X[i].n&b.n;if(pc(p)!=2)continue;
   if(pc(n)!=2)return false;for(U t=p;t;t&=t-1){int u=idx(t);if(n&I[u])return false;M[u]|=n;}for(U t=n;t;t&=t-1)M[idx(t)]|=p;}
 }
 // Include the full 83 named vertices of the fixed host; their unspecified outside edges only increase known degree/codegree.
 for(int u=0;u<99;u++){
  if(pc(M[u])>14||(M[u]&I[u]))return false;
  for(int v=0;v<u;v++)if(pc(M[u]&M[v])+int((M[u]>>v)&1)>2)return false;
 }return true;
}
bool joint(vector<vector<SS>>&V,int i,vector<SS>&X){
 if(V.empty())return graphok(X);
 int mi=0;for(int t=1;t<(int)V.size();t++)if(V[t].size()<V[mi].size())mi=t;for(auto g:V[mi]){
  tries++;vector<vector<SS>>W;bool ok=true;for(int j=0;j<(int)V.size();j++)if(j!=mi){W.emplace_back();for(auto v:V[j])if(gcompat(v,g))W.back().push_back(v);if(W.back().empty()){ok=false;break;}}
  if(ok){X.push_back(g);if((X.size()<4||graphok(X))&&joint(W,i+1,X))return true;X.pop_back();}
 }return false;
}
int main(int argc,char**argv){ifstream in("light-registry.dat");int L;in>>L;vector<vector<int>> hs(L,vector<int>(83));vector<int> weights(L);for(int a=0;a<L;a++){in>>weights[a];for(int&v:hs[a])in>>v;}
 U near=0;for(int i=0;i<80;i++){auto &g=G[i];in>>g.p>>g.n>>g.near;if(g.near)near|=bit(i);for(int j=0;j<80;j++){int y;in>>y;if(y)adj[i]|=bit(j);}int z;in>>z;while(z--){int nn;in>>nn;map<int,array<int,2>>d;while(nn--){int m,s,c;in>>m>>s>>c;d[m][s<0]=c;}g.ds.push_back(d);}}

 readboards();int rows8[]={43,86,89,101,149,172,178,202};for(int q=0;q<8;q++){core[q+8]=rows8[q];for(int j=0;j<8;j++)if(rows8[q]>>j&1)core[j]|=1<<(q+8);}
 int last=-1,n=0,pass=0;ifstream fi(argv[1]);string l;
 while(getline(fi,l)){if(l.size()<2||l[0]!='C')continue;istringstream ll(l.substr(1));int h;ll>>h;vector<int>ss;int c;
 while(ll>>c)ss.push_back(c);if(h!=last){prepare(hs[h]);copy(hs[h].begin(),hs[h].end(),mask16);last=h;}
 bool ok=true;for(int i:ss){U a=0,b=0;for(int j:ss)a|=F[i][j][0],b|=F[i][j][1];if(!completion(i,a,b)){ok=false;break;}if(sols[i].size()>=MAXS){cerr<<"UNCHECKED, assignment cap"<<endl;return 2;}}
 n++;if(ok){vector<vector<SS>> V(ss.size());for(int t=0;t<(int)ss.size();t++)for(auto ab:sols[ss[t]])V[t].push_back(pad(ss[t],ab));sort(V.begin(),V.end(),[](auto &o,auto&p){return o.size()<p.size();});vector<SS>X;if(joint(V,0,X)){pass++;cout<<l<<"\n"<<flush;}}
 }
 cerr<<n<<" checked; "<<pass<<" survive; nodes "<<tries<<" total\n";
}
