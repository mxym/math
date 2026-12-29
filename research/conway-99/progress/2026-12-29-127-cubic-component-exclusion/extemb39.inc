#include "spectral39.inc"
#include "propagate39.inc"
#include "six127.inc"
#include "embed127.inc"
using Row=array<U,39>;
long long nChk=0,nMat=0,nExt=0,ngen=0,nOk=0;
const U all39=(1ULL<<39)-1;
bool ext(G39&g){
 nChk++;sixbank s6;if(!s6.core(g))return false;Child child[4];for(int z=0;z<4;z++)if(!child[z].derive(g,s6.fs[z]))return false;Gram K,C;if(!K.init(g,false)||!C.init(g,true))return false; const U roots=3, P=(63ULL<<2), PP=(63ULL<<8),hat=1ULL<<14;
 const U I=4095ULL<<15,II=4095ULL<<27;
 U N0=g[0],N1=g[1]; if(pc(N0)!=14||pc(N1)!=14||pc(N0&N1)!=1)return false;
 auto labels=[&](int k){vector<U>v; U Nk=g[k];for(U l=Nk;l;l&=l-1){int a=bit(l);for(U t=l&(l-1);t;t&=t-1){int b=bit(t);if(g[a]>>b&1)continue;U xy=(1ULL<<a)|(1ULL<<b);
   if(pc(g[a]&g[b])==1)v.push_back(xy); }}return v;};
 auto L=labels(0),R=labels(1); if(L.size()!=60||R.size()!=60)return false;
 U bad[39]={};int dem[39][39]={};for(int a=0;a<39;a++)for(int b=0;b<a;b++){int n=2-int(g[a]>>b&1)-pc(g[a]&g[b]);if(n<0)return false;dem[a][b]=dem[b][a]=n;if(!n){bad[a]|=1ULL<<b;bad[b]|=1ULL<<a;}}
 auto sets=[&](U pc6){vector<U>s={0};U iso=0;for(U w=pc6;w;w&=w-1){int j=bit(w);s.push_back(1ULL<<j); if(!(g[j]&pc6))iso|=1ULL<<j;}if(pc(iso)!=2)abort();s.push_back(iso);return s;};auto S=sets(P),T=sets(PP);
 auto no=[&](U x){for(U w=x;w;w&=w-1)if(bad[bit(w)]&x)return false;return true;};
 vector<U>other[5];for(U s:S)for(U t:T)if(no(s|t))other[2+pc(s)-pc(t)].push_back(s|t);
 vector<tuple<int,int,U>> cc;U match[60]={}; Row ux[2][60]={}; U all[2][60];for(auto &A:all)fill(begin(A),end(A),all39);
 for(int i=0;i<60;i++)for(int h=0;h<60;h++){
 U l=L[i],r=R[h];if((l|r)&roots||((l^r)&(N0&N1)))continue;
 U m=l|r;int ix=pc(m&I)+pc(m&hat);if(ix>4||ix+pc(m&II)+pc(m&hat)!=4||!no(m))continue;
 for(U k:other[ix]){U v=m|k;if(!no(v))continue;bool ok=true;for(int t=0;t<39;t++)if(pc(g[t]&v)>2-int(v>>t&1)){ok=false;break;}if(!ok||!s6.ext(v)||!K.col(v)||!C.col(v))continue;
   bool emb=true;for(int z=0;z<4;z++){auto &ff=s6.fs[z];if((((v>>ff.lo)|(v>>ff.hi))&1)&&!child[z].negs[child[z].mask(v)]){emb=false;break;}}if(!emb)continue;cc.push_back({i,h,v});ngen++;match[i]|=1ULL<<h;all[0][i]&=v;all[1][h]&=v;
   for(U w=v;w;w&=w-1){int a=bit(w);ux[0][i][a]|=v;ux[1][h][a]|=v;}
 }
 }
 auto packed=[&](int z){int cnt[39]={}; int upp[39][39]={},low[39][39]={};
 for(int i=0;i<60;i++){if(all[z][i]==all39)return false;U must=all[z][i];for(U a=must;a;a&=a-1){cnt[bit(a)]++;for(U b=a&(a-1);b;b&=b-1)low[bit(b)][bit(a)]++;}
  for(int a=0;a<39;a++){for(U x=ux[z][i][a]&((1ULL<<(a+1))-1);x;x&=x-1)upp[a][bit(x)]++;}}
 for(int a=0;a<39;a++){if(cnt[a]>14-pc(g[a])||upp[a][a]<14-pc(g[a]))return false;for(int b=0;b<a;b++)if(low[a][b]>dem[a][b]||upp[a][b]<dem[a][b])return false;}return true;};
 if(!packed(0)||!packed(1))return false;nExt++;
 int mate[60];fill(begin(mate),end(mate),-1);
 for(int i=0;i<60;i++){U seen=0;auto dfs=[&](auto&&self,int j)->bool{for(U z=match[j]&~seen;z;z&=z-1){int b=bit(z);if(seen>>b&1)continue;seen|=1ULL<<b;if(mate[b]<0||self(self,mate[b])){mate[b]=j;return true;}}return false;};if(!dfs(dfs,i))return false;}if(!propagate(g,cc))return false;nOk++;return true;
}
