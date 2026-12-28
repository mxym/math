#include <bits/stdc++.h>
using namespace std; using U=unsigned long long; using V=vector<int>; using A=array<int,5>;
int G[16],M[73]; inline int pc(int x){return __builtin_popcount((unsigned)x);}
struct Half{int e,S,T;};vector<Half> H;
using u128=__uint128_t; struct Choice{A m,ids;u128 occ;};
vector<Choice> opts(int S){
 int req[16]={};for(int i=0;i<16;++i)req[i]=pc(G[i]&S);vector<Choice>Z;A ids,m;
 auto rec=[&](auto&&self,int st,int l,int remaining,u128 cur)->void{
  if(l==5){if(!remaining)Z.push_back({m,ids,cur});return;}
  if(remaining<0||remaining>4*(5-l))return;
  for(int x=st;x<73;++x){int y=M[x];if((y&S)!=y)continue;bool ok=1;for(int i=0;i<l;++i)if(y==m[i])ok=0;
   for(int k=y;ok&&k;k&=k-1)if(!req[__builtin_ctz((unsigned)k)])ok=0;if(!ok)continue;
   for(int k=y;k;k&=k-1)--req[__builtin_ctz((unsigned)k)];m[l]=y;ids[l]=x;self(self,x+1,l+1,remaining-pc(y),cur|(u128(x!=72)<<x));for(int k=y;k;k&=k-1)++req[__builtin_ctz((unsigned)k)];
  }
 };
 int total=0;for(int i=0;i<16;++i)if(S>>i&1)total+=req[i];
 rec(rec,0,0,total,0);return Z;
}
// Enumerate a private 5+5 completion. Extra quotas on every exterior four-hit footprint can be checked using forced through-f adjacencies only.
int Zs[26]; long long entered=0,solutions=0;
bool matrix(const Choice&c,const Choice&d,bool full){
 A row={},quota; for(int j=0;j<5;++j)quota[j]=4-pc(d.m[j])/2;
 int opts[5][32],nopts[5]={};
 for(int i=0;i<5;++i)for(int t=0;t<32;++t)if(pc(t)==4-pc(c.m[i])/2){
  bool ok=1;int hits[16]={}; for(int k=t;k;k&=k-1){int m=d.m[__builtin_ctz(k)];if(pc(c.m[i])==4&&pc(m)==4){ok=false;break;}for(int z=m;z;z&=z-1)++hits[__builtin_ctz(z)];}
  for(int a=0;a<16;++a)if(pc(G[a]&c.m[i])+hits[a]>2-(c.m[i]>>a&1)){ok=0;break;}
  if(ok)opts[i][nopts[i]++]=t;
 }
 auto rec=[&](auto&&self,int i)->bool{
  if(i==5){
   for(int j=0;j<5;++j){int col=0,hits[16]={};for(int i=0;i<5;++i)if(row[i]>>j&1){col|=1<<i;for(int z=c.m[i];z;z&=z-1)++hits[__builtin_ctz(z)];}
    for(int a=0;a<16;++a)if(pc(G[a]&d.m[j])+hits[a]>2-(d.m[j]>>a&1))return 0;
    for(int k=0;k<j;++k){int n=pc(d.m[j]&d.m[k]);for(int i=0;i<5;++i)n+=(row[i]>>j&row[i]>>k&1);if(n>2)return 0;}
   }
   return 1;
  }
  for(int ii=0;ii<nopts[i];++ii){int r=opts[i][ii];bool ok=1;for(int j=0;j<i;++j)if(pc(r&row[j])+pc(c.m[i]&c.m[j])>2){ok=0;break;}if(!ok)continue;
   for(int j=0;j<5;++j){int b=r>>j&1;if(quota[j]<b||quota[j]>4-i+b){ok=0;break;}}if(!ok)continue;
   for(int j=0;j<5;++j)quota[j]-=r>>j&1;row[i]=r;if(self(self,i+1))return 1;for(int j=0;j<5;++j)quota[j]+=r>>j&1;
  }return false;
 };return rec(rec,0);
}

// Two private five sets on the same side of distinct splits of one half.
// x-signed 018 zero at c enforces deg(C')=h(c)+deg(D'), total of deg(D')=e=0 or 1.
// Keep the possible indices of that excess, on both shores.
using Z=unsigned; struct Opp{u128 occ;A m;};
Z adj(const Choice&c,const Choice&d,int e){
 if(c.occ&d.occ)return 0;Z allowed=0;A row;int quota[5];
 for(int a=0;a<(e?5:1);++a)for(int b=0;b<(e?5:1);++b){if(!e&&allowed)return 1;
  for(int j=0;j<5;++j)quota[j]=pc(d.m[j])/2+(e&&j==b);
  auto dfs=[&](auto&&self,int i)->bool{
   if(i==5){for(int j=0;j<5;++j){int col=0,hits[16]={};for(int t=0;t<5;++t)if(row[t]>>j&1){col|=1<<t;for(int z=c.m[t];z;z&=z-1)++hits[__builtin_ctz(z)];}
      for(int u=0;u<16;++u)if(hits[u]+pc(G[u]&d.m[j])>2-(d.m[j]>>u&1))return 0;
      for(int t=0;t<j;++t){int n=pc(d.m[t]&d.m[j]);for(int k=0;k<5;++k)n+=(row[k]>>t&row[k]>>j&1);if(n>2)return 0;}}
     return true;}
   int need=pc(c.m[i])/2+(e&&i==a);
   for(int t=0;t<32;++t)if(pc(t)==need){
    bool ok=1;int hits[16]={};for(int j=0;j<5&&ok;++j){int z=t>>j&1;if(quota[j]<z||quota[j]>4-i+z)ok=0;
      if(z){if(pc(c.m[i]&d.m[j])>1||(pc(c.m[i])==4&&pc(d.m[j])==4))ok=0;for(int k=d.m[j];k;k&=k-1)++hits[__builtin_ctz(k)];}}
    for(int u=0;u<16&&ok;++u)if(hits[u]+pc(G[u]&c.m[i])>2-(c.m[i]>>u&1))ok=0;
    for(int j=0;j<i&&ok;++j)if(pc(row[j]&t)+pc(c.m[j]&c.m[i])>2)ok=0;
    if(!ok)continue;row[i]=t;for(int j=0;j<5;++j)quota[j]-=t>>j&1;
    if(self(self,i+1))return true;for(int j=0;j<5;++j)quota[j]+=t>>j&1;
   }return false;
  };
  if(dfs(dfs,0))return 1; // each e considered separately; ignore identity of extra endpoints
 }return allowed;
}

int main(int ac,char**av){for(int i=0;i<8;++i)G[i+8]=((int[]){43,86,89,101,149,172,178,202})[i];for(int i=0;i<8;++i)for(int j=8;j<16;++j)G[i]|=(G[j]>>i&1)<<j;
 for(int a=0;a<256;++a)if(pc(a)==4)for(int b=0;b<256;++b)if(pc(b)==4){int s=a|(b<<8);if(s>(s^65535))continue;int e=0;bool ok=1;for(int i=0;i<16;++i){int d=pc(G[i]&(s>>i&1?s:~s));if(d==4)ok=0;if(i<8&&(s>>i&1))e+=d;}if(ok&&e>=11)H.push_back({e,(255^a)|(b<<8),a|((b^255)<<8)});}
 int tmp=0,n;U discard;for(int i=0;i<144;++i)cin>>discard;cin>>n;assert(H.size()==9&&n==243);for(int ix=0;ix<n;++ix){for(int i=0;i<72;++i)cin>>M[i];if(ac>1&&ix<atoi(av[1]))continue;if(ac>2&&ix>=atoi(av[2]))break;if(ix!=189&&ix!=191&&ix!=194&&ix!=219&&ix!=242)continue;int hi0=-1;int cap=0;
 for(auto h:H){++hi0;if(hi0!=0)continue;auto cs=opts(h.S),ds=opts(h.T);vector<pair<int,int>> works;int mx=0;int nc=cs.size(),nd=ds.size();
 set<array<A,4>> layouts;vector<array<int,2>> ps(nc*nc,{-1,-1}),qs(nd*nd,{-1,-1});
 for(int ci=0;ci<nc;++ci)for(int di=0;di<nd;++di){auto&c=cs[ci];auto&d=ds[di];if(!matrix(c,d,false))continue;mx=1;if(h.e==12)break;
  for(auto[cj,dj]:works)if(!(c.occ&cs[cj].occ)&&!(d.occ&ds[dj].occ)){
   for(int e=0;e<=1;++e){
    auto&p=ps[min(ci,cj)*nc+max(ci,cj)][e];if(p<0)p=adj(c,cs[cj],e);if(!p)continue;
    auto&q=qs[min(di,dj)*nd+max(di,dj)][e];if(q<0)q=adj(d,ds[dj],e);
    if(q){array<A,4> v{c.m,d.m,cs[cj].m,ds[dj].m};for(auto&z:v)sort(z.begin(),z.end());if(make_pair(v[0],v[1])>make_pair(v[2],v[3])){swap(v[0],v[2]);swap(v[1],v[3]);}layouts.insert(v);break;}
   }
  }
  works.emplace_back(ci,di);
 }for(auto& v:layouts){printf("%d %d %d %d",ix,hi0,h.S,h.T);for(auto a:v)for(int m:a)printf(" %d",m);puts("");}fprintf(stderr,"%d %d %d\n",ix,hi0,(int)layouts.size());fflush(stdout);}}
}
