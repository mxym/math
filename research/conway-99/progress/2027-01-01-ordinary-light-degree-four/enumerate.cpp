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
bool boardok(int g,U p,U n){
 int sig=G[g].p|G[g].n;vector<pair<int,int>> K;for(int sg=0;sg<=1;sg++)for(U b=sg?n:p;b;b&=b-1){int m=mask16[idx(b)];K.emplace_back(((m&sig)<<1)|sg,(m<<1)|sg);}
 sort(K.begin(),K.end());T10 key{},pat{};for(int j=0;j<10;j++){key[j]=K[j].second;pat[j]=K[j].first;}
 auto jt=quick.find({g,key});if(jt!=quick.end())return jt->second;
 auto &rows=completions[g][pat];for(auto &rr:rows){auto &r=rr.first;array<int,26>M{};for(int i=0;i<16;i++)M[i]=core[i];for(int t=0;t<10;t++){int m=key[t]>>1;M[t+16]=m|(r[t]<<16);for(int x=m;x;x&=x-1)M[__builtin_ctz(x)]|=1<<(t+16);}bool ok=true;
 for(int v=16;v<26&&ok;v++)for(int w=0;w<v;w++)if(__builtin_popcount(M[v]&M[w])+int(M[v]>>w&1)>2){ok=false;break;}
 if(ok&&backward(g,M,rr.second))return quick[{g,key}]=true;}return quick[{g,key}]=false;
}

struct pool {U used,privateplus;int lim;vector<int>v;};
struct rolec {array<unordered_map<int,vector<U>>,2>pop;};
bool completion(int f,U plus,U minus){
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
     auto it=bound.pop[0].find(code);if(it!=bound.pop[0].end())for(auto v:it->second)if(!(v&use)&&boardok(f,v,use))return true;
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
  if(dfs(dfs,0,0,0,used))return true;
  if(s==0&&bound.pop[0].empty())skip=true;
 }
 }
 return false;
}

map<tuple<int,U,U>,bool> memo26;
bool valid26(int i,U a,U b){if(!valid(i,a,b))return false;auto t=make_tuple(i,a,b);auto it=memo26.find(t);if(it!=memo26.end())return it->second;return memo26[t]=completion(i,a,b);}
set<vector<int>> found;bool recv(U cand,int n){
 nodes++;if(n==TGT){vector<int>q(ids,ids+n);sort(q.begin(),q.end());found.insert(q);return false;}
 int vert[80],color[80],tail=0,c=0;U temp=cand;
 while(temp){U cls=temp;c++;while(cls){int j=idx(cls);cls^=bit(j);temp^=bit(j);cls&=~P[j];vert[tail]=j;color[tail++]=c;}}
 for(int o=tail-1;o>=0;o--){if(n+color[o]<TGT)return false;int v=vert[o];U old[80][2];bool ok=true;pos[v]=neg[v]=0;
 for(int t=0;t<n;t++){int i=ids[t];old[t][0]=pos[i];old[t][1]=neg[i];pos[i]|=F[i][v][0];neg[i]|=F[i][v][1];pos[v]|=F[v][i][0];neg[v]|=F[v][i][1];if(!valid26(i,pos[i],neg[i]))ok=false;}
 if(ok&&valid26(v,pos[v],neg[v])){ids[n]=v;if(recv(cand&P[v],n+1))return true;}
 for(int t=0;t<n;t++){int i=ids[t];pos[i]=old[t][0];neg[i]=old[t][1];}cand^=bit(v);}
 return false;}

int main(int argc,char**argv){ifstream in("light-registry.dat");int L;in>>L;vector<vector<int>> hs(L,vector<int>(83));vector<int> weights(L);for(int a=0;a<L;a++){in>>weights[a];for(int&v:hs[a])in>>v;}
 U near=0;for(int i=0;i<80;i++){auto &g=G[i];in>>g.p>>g.n>>g.near;if(g.near)near|=bit(i);for(int j=0;j<80;j++){int y;in>>y;if(y)adj[i]|=bit(j);}int z;in>>z;while(z--){int nn;in>>nn;map<int,array<int,2>>d;while(nn--){int m,s,c;in>>m>>s>>c;d[m][s<0]=c;}g.ds.push_back(d);}}
 readboards();int rows8[]={43,86,89,101,149,172,178,202};for(int q=0;q<8;q++){core[q+8]=rows8[q];for(int j=0;j<8;j++)if(rows8[q]>>j&1)core[j]|=1<<(q+8);}
 readall();int f=atoi(argv[1]),t=atoi(argv[2]);U mask=f==0?near:(f==1?~near:~U(0));TGT=t;
 U filter[163]={};ifstream sf(argv[3]);string tag;int h0,v0;while(sf>>tag>>h0>>v0){if(tag!="C")exit(108);filter[h0]|=bit(v0);} if(!sf.eof())exit(107);
 U edges[163][80]={};ifstream ef(argv[4]);int u0;while(ef>>tag>>h0>>v0>>u0){if(tag!="C")exit(92);edges[h0][v0]|=bit(u0);edges[h0][u0]|=bit(v0);}if(!ef.eof())exit(93);for(HID=0;HID<L;HID++){quick.clear();prepare(hs[HID]);copy(hs[HID].begin(),hs[HID].end(),mask16);memo26.clear();allowed0&=filter[HID];
 for(int i=0;i<80;i++)if(allowed0&bit(i))if(!valid26(i,0,0))allowed0^=bit(i);
 for(int i=0;i<80;i++){P[i]&=allowed0&edges[HID][i];if(!(allowed0&bit(i)))continue;for(int j=0;j<i;j++)if(P[i]&bit(j)){if(!valid26(i,F[i][j][0],F[i][j][1])||!valid26(j,F[j][i][0],F[j][i][1])){P[i]&=~bit(j);P[j]&=~bit(i);}}}

 found.clear();
 auto finish=[&](U m){bn=0;nodes=0;recv(allowed0&m,0);};
 if(f<=2)finish(mask);
 else for(int v=0;v<16;v++){vector<int> other;if(f==3)other={v};else if(v<8){for(int t=8;t<16;t++)if(core[t]>>v&1)other.push_back(t);}for(int w:other){U mask=0;for(int i=0;i<80;i++){int sq=(G[i].p&255)|(G[i].n&~255);if((sq>>v&1)&&(sq>>w&1))mask|=bit(i);}finish(mask);}}
 for(auto&q:found){cout<<"C "<<HID;for(int i:q)cout<<" "<<i;cout<<"\n";}cout<<"H "<<HID<<" "<<found.size()<<"\n"<<flush;
 }}
