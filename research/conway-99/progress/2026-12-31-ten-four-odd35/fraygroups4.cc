#include <cstdio>
#include <vector>
#include <array>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <map>
#include <algorithm>
#include <numeric>
#include <fstream>
using namespace std;using M=unsigned long long;int bc(M m){return __builtin_popcountll(m);}int val[99][3],r[99],L,n=0,per[99][99],W[4][10],F[11],nf,nwing[4],hf[4];int want(int u,int k){return (val[u][1]>>k)&1;}int cnb(int u,int v){return (val[u][0]&val[v][0])!=0;}int ev[11][6]; struct Op{M w;int pair[4],p,t;};map<int,vector<Op>> bank[11];vector<unsigned> wh[40]; int cnt=0; unsigned pbit;
void load(){scanf("%d",&L);while(n<99){int m,x,y,z;scanf("%d%d%d%d",&m,&x,&y,&z);while(m--){val[n][0]=x;val[n][1]=y;val[n][2]=z;n++;}}for(int i=0;i<n;i++)for(int j=0;j<n;j++)scanf("%d",&per[i][j]);for(int i=8;i<n;i++){if(val[i][0]){int q=__builtin_ctz(val[i][0]);W[q][nwing[q]++]=i;}else if(val[i][1])F[nf++]=i;}for(int c=0;c<4;c++)if(nwing[c]!=10)abort();if(nf!=11)abort();}
struct Near{int ma,pp,op,g[4];M mask;};int oq(int i){return abs(bc(val[i][0])-bc(val[i][1]))%2;}int plusq(int i){return val[i][0]&&val[i][1]==0;}int twoneg(int i){return bc(val[i][1])-bc(val[i][0])==2;}
set<int> neighborhood[11];M cnts[11][2048];
void prep(int b){
 int x=F[b],sm=val[x][1];vector<Near> P[4];
 for(int c=0;c<4;c++)for(int i=0;i<10;i++)for(int j=0;j<i;j++){int u=W[c][i],v=W[c][j];if((val[u][1]|val[v][1])&sm || !(per[x][u]&2)||!(per[x][v]&2)||!(per[u][v]&1))continue;Near s{};s.mask=(M(1)<<10*c)*((1<<i)|(1<<j));s.ma=((1<<i)|(1<<j));s.pp=plusq(u)+plusq(v);s.op=oq(u)+oq(v);for(int k=0;k<4;k++)s.g[k]=want(u,k)+want(v,k);P[c].push_back(s);}
 map<array<int,4>,vector<int>> H;
 for (int m=0;m<2048;m++){if((m>>b)&1||bc(m)>6)continue;bool ok=true;array<int,4> key{};for(int i=0;i<nf;i++){int y=F[i];if(y==x)continue;int t=m>>i&1;if(!(per[x][y]&(1<<t)) ||(t&&(sm&val[y][1])))ok=false;if(t)for(int k=0;k<4;k++)key[k]+=want(y,k);}if(ok)H[key].push_back(m);}
 for(auto&a:P[0])for(auto&v:P[1])for(auto&c:P[2])for(auto&d:P[3]){array<int,4> key{};for(int k=0;k<4;k++)key[k]=4*(1-((sm>>k)&1))-a.g[k]-v.g[k]-c.g[k]-d.g[k];auto it=H.find(key);if(it==H.end())continue;int po=a.pp+v.pp+c.pp+d.pp,od=a.op+v.op+c.op+d.op;for(int mm:it->second){int total=od;for(int z=0;z<11;z++)if(mm>>z&1)total+=oq(F[z]);if(total>4||(total&1))continue;int tn=total/2,di=4-2*bc(sm)+po-tn;if(di<0||bc(sm)==2&&di>1)continue;int iv0=0;M ptr=a.mask|v.mask|c.mask|d.mask;for(int ic=0;ic<4;ic++)for(int x=0;x<10;x++)if((ptr>>(ic*10+x))&1)iv0+=twoneg(W[ic][x]);for(int z=0;z<11;z++)if(mm>>z&1)iv0+=twoneg(F[z]);if(iv0!=di)continue;bank[b][mm].push_back({ptr,{a.ma,v.ma,c.ma,d.ma},po,tn});}}
 }
void report(){for(int i=0;i<nf;i++){map<int,int>h; int tot=0;for(auto&x:bank[i]){tot+=x.second.size();h[x.second.size()]++;}printf("F%d m%d  subsets%zu rows%d",i,val[F[i]][1],bank[i].size(),tot);for(auto z:h)printf(" %d:%d",z.first,z.second);puts("");}fflush(stdout);}
vector<array<int,11>> perms;
vector<int> G;map<array<int,4>, bool>okay;long counts[5]{};
bool pairOK(int x,int y,int Hx,int Hy){
 array<int,4>k{x,y,Hx,Hy};auto it=okay.find(k);if(it!=okay.end())return it->second;
 int Mx=2-((Hx>>y)&1)-bc(Hx&Hy);
 for(auto&a:bank[x][Hx])for(auto&b:bank[y][Hy]){
  if(bc(a.w&b.w)>Mx)continue;bool ok=1;for(int i=0;i<4;i++)if(a.pair[i]==b.pair[i])ok=0;if(ok)return okay[k]=true;}
 return okay[k]=false;
}
void graph(int x){
 if(x==nf){
  counts[0]++;
  for(auto&p:perms){int cmp=0;for(int a=0;a<nf;a++){int m=0;for(int b=0;b<nf;b++)m+=((G[p[a]]>>p[b])&1)<<b;if(m<G[a])return;if(m>G[a])break;}}
  counts[1]++;for(int a=0;a<nf;a++)for(int b=0;b<a;b++)if(!pairOK(b,a,G[b],G[a]))return;counts[2]++;
  for(int a:G)printf("%d ",a);puts("");return;
 }
 for(auto&itr:bank[x]){int m=itr.first;bool ok=true;for(int a=0;a<x;a++)if(((m>>a)&1)!=((G[a]>>x)&1)||bc(m&G[a])+((m>>a)&1)>2)ok=false;
 if(ok){G.push_back(m);graph(x+1);G.pop_back();}}
}
int main(){load();for(int i=0;i<nf;i++)prep(i);
 vector<vector<int>>groups;map<int,vector<int>>dr;for(int i=0;i<nf;i++)dr[val[F[i]][1]].push_back(i);for(auto x:dr)groups.push_back(x.second);
 array<int,11>p; iota(p.begin(),p.end(),0);perms.push_back(p);for(auto gg:groups){auto old=perms;perms.clear();auto t=gg;do{for(auto pp:old){for(int i=0;i<(int)t.size();i++)pp[gg[i]]=t[i];perms.push_back(pp);}}while(next_permutation(t.begin(),t.end()));}
 graph(0);fprintf(stderr,"FULL %ld CANON %ld RAYPAIR %ld perms %zu\n",counts[0],counts[1],counts[2],perms.size());}
