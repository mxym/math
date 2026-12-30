#include <bits/stdc++.h>
using namespace std;using W=uint64_t;using U=__uint128_t;using X=array<int,5>;
int A[16],v[48][16],obs[83],opt[83],tests=0,keys9=0,limit=2000000,targ;W lmask[83];map<int,vector<int>>host;
struct Plan{array<int,10> req,near; int mt,ms; };vector<Plan> pl[48];
int pc(int z){return __builtin_popcount(z);}
void makes(){
 int sig[48][6];for(int n=0;n<48;n++){
  int *s=sig[n],a=0,b=2;
  for(int i=0;i<8;i++)if(v[n][i]>0)s[a++]=i;else if(v[n][i]<0)s[4]=i;
  for(int i=8;i<16;i++)if(v[n][i]<0)s[b++]=i;else if(v[n][i]>0)s[5]=i; }
 for(int n=0;n<48;n++)for(int q=0;q<48;q++)for(int u=0;u<4;u++){
  int *s=sig[n],*t=sig[q];int f[6]={t[u&1],t[1-(u&1)],t[2+(u>>1)],t[3-(u>>1)],t[5],t[4]}; int sm=0,tm=0;
  for(int i=0;i<6;i++){sm|=1<<s[i];tm|=1<<f[i];}
  Plan p; p.ms=sm;p.mt=tm;int x=0;
  for(int i=0;i<16;i++)if(!(tm>>i&1)){p.near[x]=i;int m=0;for(int j=0;j<6;j++)if(A[i]>>f[j]&1)m|=1<<s[j];p.req[x++]=m;}
  pl[n].push_back(p);
 }}
using CK=uint32_t;int sqn=-1;int cm6[6],oc[83];
CK key5(array<int,5>a){sort(a.begin(),a.end());CK z=0;for(int c:a)z=(z<<6)|c;return z;}
int sx(int mask){int z=0;for(int i=0;i<6;i++)z|=((mask>>cm6[i])&1)<<i;return z;}
unordered_map<W,vector<int>>fit;unordered_set<CK> prefix5[2];
void mkPlan(int n){int t=0;for(int i=0;i<16;i++)if(v[n][i])cm6[t++]=i;assert(t==6);fit.clear();prefix5[0].clear();prefix5[1].clear();
 for(int j=0;j<int(pl[n].size());j++){array<int,5>a,b;for(int i=0;i<5;i++){a[i]=sx(pl[n][j].req[i]);b[i]=sx(pl[n][j].req[i+5]);}
 CK p=key5(a),m=key5(b);fit[(W(p)<<30)|m].push_back(j);prefix5[0].insert(p);prefix5[1].insert(m);}
 for(int i=0;i<83;i++)oc[i]=sx(obs[i]);}
CK obs5(const X&a){array<int,5> b;for(int k=0;k<5;k++)b[k]=oc[a[k]];return key5(b);}
bool shape(W fitkey,int n,const X&p,const X&m){
 int t0[10];for(int k=0;k<5;k++){t0[k]=p[k];t0[k+5]=m[k];}
 for(int qi:fit[fitkey]){auto &pl0=pl[n][qi];
  int a[10];int ord[10],choices[10];
  for(int i=0;i<10;i++){int z=0;
   for(int j=i<5?0:5;j<(i<5?5:10);j++)if((obs[t0[j]]&pl0.ms)==pl0.req[i])z|=1<<j;
   choices[i]=z;ord[i]=i;if(!z)goto nxt;
  }
  sort(ord,ord+10,[&](int a,int b){return pc(choices[a])<pc(choices[b]);});
  {auto dfs=[&](auto&& self,int k,int used)->bool{
   if(k==10){
    for(int f=0;f<16;f++)if(!(pl0.ms>>f&1)){
     for(int i=0;i<10;i++){int x=t0[a[i]],count=pc(A[f]&obs[x]);
      for(int j=0;j<10;j++)if((A[pl0.near[i]]>>pl0.near[j]&1)&&(obs[t0[a[j]]]>>f&1))count++;
      if(count>2-(obs[x]>>f&1))return false;}}
    return true;}
   int i=ord[k];for(int z=choices[i]&~used;z;z&=z-1){
    int j=__builtin_ctz(z),x=t0[j];bool ok=1;
    for(int t=0;t<k;t++){int s=ord[t],y=t0[a[s]],e=(A[pl0.near[i]]>>pl0.near[s])&1;
     if(e&&pc(obs[x])==4&&pc(obs[y])==4){ok=0;break;}
     if(pc(obs[x]&obs[y])+pc((A[pl0.near[i]]&A[pl0.near[s]])&~pl0.mt)>2-e){ok=0;break;}}
    if(ok){a[i]=j;if(self(self,k+1,used|1<<j))return true;}}
   return false;};
   if(dfs(dfs,0,0))return true;
  }
  nxt:;
 }
 return false;
}
struct Pts{X f;W key;CK sig;};vector<Pts> pool[2];bool init(int t,int n){
 int flag=2<<t;vector<int> forced,may;
 for(int i=0;i<83;i++){if(opt[i]==flag)forced.push_back(i);else if(opt[i]&flag)may.push_back(i);}
 if(forced.size()>5||forced.size()+may.size()<5)return false;X q{};int f=0;W base=0;
 for(int i:forced){q[f++]=i;base+=lmask[i];}
 pool[t].clear();auto rec=[&](auto&&self,int s,int l,W m)->void{
  if(l==5){CK s=obs5(q);if(prefix5[t].count(s))pool[t].push_back({q,m,s});return;}
  for(int k=s;k+5-l<=int(may.size());k++){q[l]=may[k];self(self,k+1,l+1,m+lmask[may[k]]);} };
 rec(rec,0,f,base);return true;}
struct Pair{U p,m;};vector<Pair> vr; 
int solve(int n){vr.clear();
 for(auto x:opt)if(!x)return 0;
 mkPlan(n);if(!init(0,n)||!init(1,n))return 0;
 W base=0;for(int i=0;i<16;i++){int tar=-4*v[n][i];for(int j=0;j<16;j++)if(A[i]>>j&1)tar-=v[n][j];base+=(W)tar<<(4*i);}
 auto &pp=pool[0],&nn=pool[1];unordered_multimap<W,int>tab;tab.reserve(nn.size());
 for(int i=0;i<int(nn.size());i++)tab.emplace(nn[i].key,i);
 auto inp=[&](const X&l,int k){return find(l.begin(),l.end(),k)!=l.end();};tests=keys9=0;
 for(auto &p:pp){auto b=tab.equal_range(p.key-base);for(auto it=b.first;it!=b.second;++it){
  auto &m=nn[it->second];W fk=(W(p.sig)<<30)|m.sig;if(!fit.count(fk))continue;bool ok=1;for(int i:p.f)if(inp(m.f,i)){ok=0;break;}if(!ok)continue;
  for(int i=0;i<83;i++)if(!(opt[i]&1)&&!inp(m.f,i)&&!inp(p.f,i)){ok=0;break;}if(!ok)continue;
  keys9++;if(++tests>1500000){vr.clear();return 2;};if(!shape(fk,n,p.f,m.f))continue;U a=0,b=0;for(int x:p.f)a|=U(1)<<x;for(int x:m.f)b|=U(1)<<x;
 if(vr.size()>unsigned(limit)){vr.clear();return 2;}
 vr.push_back({a,b});}}
 return !vr.empty();
}
using Tab=vector<Pair>;U coord[99],nog[99],fbase[48][2],ALL99=(U(1)<<99)-1;
int cu(U z){return __builtin_popcountll(W(z))+__builtin_popcountll(W(z>>64));}
int lbit(U z){return W(z)?__builtin_ctzll(W(z)):64+__builtin_ctzll(W(z>>64));}
bool agree(Pair x,Pair y){U a=x.p&y.p,b=x.m&y.m,c=x.p&y.m,d=x.m&y.p;
 int u=cu(a),v=cu(b),w=cu(c),z=cu(d),h=u+v-w-z;if(h<0){h=-h;swap(a,c);swap(b,d);swap(u,w);swap(v,z);}
 if(h>2)return 0;if(max({u,v,w,z})<=1)return 1;if(u!=2||v!=2||w!=1||z!=1)return 0;
 for(U r=a|b;r;r&=r-1){int i=lbit(r);if((coord[i]&(c|d))||(nog[i]&((a&(U(1)<<i))?b:a)))return 0;}
 return 1;
}
int calls;int clique(vector<Tab>&f){calls++;if(calls>5000)return 2;if(f.empty())return 1;
 sort(f.begin(),f.end(),[](auto&a,auto&b){return a.size()<b.size();});if(f[0].empty())return 0; if(f.size()==1)return 1;
 for(auto&x:f[0]){vector<Tab> g;bool ok=1;for(int t=1;t<int(f.size());t++){Tab a;for(auto&v:f[t])if(agree(x,v))a.push_back(v);if(a.empty()){ok=0;break;}g.push_back(move(a));}
  if(ok){int r=clique(g);if(r)return r;}}
 return 0;
}
void initnet(){U h2=0;for(int i=0;i<16;i++)coord[i]=A[i];for(int i=0;i<83;i++){coord[16+i]=obs[i];if(pc(obs[i])==4)h2|=U(1)<<(16+i);
 for(int k=0;k<16;k++)if(obs[i]>>k&1)coord[k]|=U(1)<<(16+i);}
 for(int i=0;i<99;i++)nog[i]=(U(1)<<i)|((i<16?ALL99:U(65535))&~coord[i])|((h2&(U(1)<<i))?h2:0);
}
int main(int ac,char**av){if(ac>1)limit=atoi(av[1]);ifstream f("sqcaps.dat");for(auto&x:A)f>>x;int n;f>>n;
 for(int i=0;i<n;i++){for(auto&x:v[i])f>>x;W e;f>>e;}
 int nd;f>>nd;map<int,vector<int>>data;for(int i=0;i<nd;i++){int k;f>>k;data[k].resize(83);for(auto&x:data[k])f>>x;}makes();
 int j,k,t,last=-1,alive=1;vector<Tab> tabs;map<vector<int>,pair<int,Tab>> cache;
 int li=0;while(cin>>j>>k>>t){for(int i=0;i<83;i++){cin>>opt[i];obs[i]=data[k][i];W m=0;for(int u=0;u<16;u++)if(obs[i]>>u&1)m|=W(1)<<(4*u);lmask[i]=m;}
 if(li!=k){cache.clear();li=k;} if(j!=last){if(last>=0)cout<<"ROW "<<last<<" "<<alive<<endl;alive=1;last=j;tabs.clear();initnet();}
 if(!alive)continue;vector<int> key={k,t};key.insert(key.end(),opt,opt+83);int ans;
 if(cache.count(key)){ans=cache[key].first;vr=cache[key].second;}else{ans=solve(t);if(cache.size()<10000)cache.emplace(key,make_pair(ans,vr));}
 if(!ans){alive=0;continue;}if(ans==2)continue;Tab out=vr;U pp=0,mm=0;for(int i=0;i<16;i++){if(v[t][i]>0)pp|=U(1)<<i;if(v[t][i]<0)mm|=U(1)<<i;}
 for(auto&x:out){x.p=(x.p<<16)|pp;x.m=(x.m<<16)|mm;}tabs.push_back(move(out));if(tabs.size()>=2){calls=0;alive=clique(tabs);}}
 if(last>=0)cout<<"ROW "<<last<<" "<<alive<<endl;
}
