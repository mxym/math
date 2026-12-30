#include <cassert>
#include <iostream>
#include <cstring>
#include <bitset>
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
using namespace std;using M=unsigned long long;int bc(M m){return __builtin_popcountll(m);}int val[99][3],r[99],L,n=0,per[99][99],W[4][10],F[16],nf,nwing[4],hf[4];int want(int u,int k){return (val[u][1]>>k)&1;}int cnb(int u,int v){return (val[u][0]&val[v][0])!=0;}int ev[16][6]; struct Op{M w;int pair[4],p,t;};map<int,vector<Op>> bank[16];vector<unsigned> wh[40]; int cnt=0; unsigned pbit;
void load(){scanf("%d",&L);while(n<99){int m,x,y,z;scanf("%d%d%d%d",&m,&x,&y,&z);while(m--){val[n][0]=x;val[n][1]=y;val[n][2]=z;n++;}}for(int i=0;i<n;i++)for(int j=0;j<n;j++)scanf("%d",&per[i][j]);for(int i=8;i<n;i++){if(val[i][0]){int q=__builtin_ctz(val[i][0]);W[q][nwing[q]++]=i;}else if(val[i][1])F[nf++]=i;}for(int c=0;c<4;c++)if(nwing[c]!=10)abort();if(nf<10||nf>15)abort();}
struct Near{int ma,pp,op,g[4];M mask;};int oq(int i){return abs(bc(val[i][0])-bc(val[i][1]))%2;}int plusq(int i){return val[i][0]&&val[i][1]==0;}int twoneg(int i){return bc(val[i][1])-bc(val[i][0])==2;}
set<int> neighborhood[16];int npos=0;
void prep(int b){
 int x=F[b],sm=val[x][1];vector<Near> P[4];
 for(int c=0;c<4;c++)for(int i=0;i<10;i++)for(int j=0;j<i;j++){int u=W[c][i],v=W[c][j];if((val[u][1]|val[v][1])&sm || !(per[x][u]&2)||!(per[x][v]&2)||!(per[u][v]&1))continue;Near s{};s.mask=(M(1)<<10*c)*((1<<i)|(1<<j));s.ma=((1<<i)|(1<<j));s.pp=plusq(u)+plusq(v);s.op=oq(u)+oq(v);for(int k=0;k<4;k++)s.g[k]=want(u,k)+want(v,k);P[c].push_back(s);}
 map<array<int,4>,vector<int>> H;
 for (int m=0;m<(1<<nf);m++){if((m>>b)&1||bc(m)>6)continue;bool ok=true;array<int,4> key{};for(int i=0;i<nf;i++){int y=F[i];if(y==x)continue;int t=m>>i&1;if(!(per[x][y]&(1<<t)) ||(t&&(sm&val[y][1])))ok=false;if(t)for(int k=0;k<4;k++)key[k]+=want(y,k);}if(ok)H[key].push_back(m);}
 for(auto&a:P[0])for(auto&v:P[1])for(auto&c:P[2])for(auto&d:P[3]){array<int,4> key{};for(int k=0;k<4;k++)key[k]=4*(1-((sm>>k)&1))-a.g[k]-v.g[k]-c.g[k]-d.g[k];auto it=H.find(key);if(it==H.end())continue;int po=a.pp+v.pp+c.pp+d.pp,od=a.op+v.op+c.op+d.op;for(int mm:it->second){int total=od;for(int z=0;z<nf;z++)if(mm>>z&1)total+=oq(F[z]);if(total>4||(total&1))continue;int tn=total/2,di=4-2*bc(sm)+po-tn;if(di<0||bc(sm)==2&&(di>npos-2||(di&&(tn!=1||po!=2))))continue;int iv0=0;M ptr=a.mask|v.mask|c.mask|d.mask;for(int ic=0;ic<4;ic++)for(int x=0;x<10;x++)if((ptr>>(ic*10+x))&1)iv0+=twoneg(W[ic][x]);for(int z=0;z<nf;z++)if(mm>>z&1)iv0+=twoneg(F[z]);if(iv0!=di)continue;bank[b][mm].push_back({ptr,{a.ma,v.ma,c.ma,d.ma},po,tn});}}
 }
int os[10],ow[99],nof[10],fo[16],ng[10],nO;int ff2,rootF[10],FFO[1<<15],PW,owb[4][10];
struct Budget{int m,mc,k,P;}; vector<int>allowed[10][1024];
int enc(int a[5]){int k=0;for(int i=0;i<5;i++){if(a[i]<0||a[i]>=8)return -1;k|=a[i]<<(3*i);}return k;}
// Every W-odd station is nonadjacent to all four triangle leaves.
void make(int p){int x=os[p],M=val[x][1],C=val[x][0],goal[5]={},nfmax=14-bc(C);
 struct Near{int m, v;};vector<Near>P[4];for(int k=0;k<4;k++){int nearcor=bc(C&((1<<((k+1)%4))|(1<<((k+3)%4))));goal[k]=4*(1-((M>>k)&1))+nearcor-((C>>((k+2)%4))&1);
 int req=2-((C>>k)&1)-nearcor;nfmax-=req;
 set<pair<int,int>> ded;for(int a=0;a<1024;a++)if(bc(a)==req){int pt=0,m=0,v[5]={},prev=-1;bool good=true;for(int j=0;j<10;j++){int y=W[k][j],z=(a>>j)&1;if(x==y){if(z)good=false;continue;}if(!(per[x][y]>>z&1))good=false;if(!z)continue;
 if((M&val[y][1])&&(!C||(C&M&val[y][1])||((1<<k)&M&val[y][1])))good=false;if(prev>=0&&!(per[prev][y]&1))good=false;prev=y;if(ow[y]>=0)m|=1<<ow[y];
 for(int b=0;b<4;b++)v[b]+=want(y,b);v[4]+=twoneg(y);}
 if(good)ded.emplace(m,enc(v));}for(auto [m,u]:ded)P[k].push_back({m,u});}
 // Mixed-radix addition with base 16, no carry since total wing picks <=8.
 auto ext=[](int z){int n=0;for(int k=0;k<5;k++)n+=((z>>(3*k))&7)<<(4*k);return n;};
 set<pair<int,int>> pool;for(auto a:P[0])for(auto b:P[1])for(auto c:P[2])for(auto d:P[3])pool.emplace(a.m|b.m|c.m|d.m,ext(a.v)+ext(b.v)+ext(c.v)+ext(d.v));
 vector<int> nM[1024];for(auto [m,v]:pool)nM[m].push_back(v);
 for(int fm=0;fm<(1<<nf);fm++)if(bc(fm)<=nfmax){
 bool ok=1;int sm[5]={};for(int i=0;i<nf;i++){int y=F[i],g=(fm>>i)&1;if(y==x){if(g)ok=0;continue;}if(!(per[x][y]>>g&1)||g&&(M&val[y][1]))ok=0;if(g){for(int b=0;b<4;b++)sm[b]+=want(y,b);sm[4]+=twoneg(y);}}
 if(!ok)continue;int oc=FFO[fm];for(int wm=0;wm<1024;wm++)if(!nM[wm].empty()){int md=oc|wm,ds=bc(md);if((ds&1)||ds>4||(md>>p&1))continue;int di=4+2*(plusq(x)?1:-1)+bc(md&PW)-ds/2;int tar[5];for(int i=0;i<4;i++)tar[i]=goal[i]-sm[i];tar[4]=di-sm[4];int v=0;bool ok=true;for(int j=0;j<5;j++){if(tar[j]<0||tar[j]>8)ok=false;v|=max(0,tar[j])<<(4*j);}if(ok&&binary_search(nM[wm].begin(),nM[wm].end(),v))allowed[p][md].push_back(fm);}
 }
}
struct Ray{int mask,o;};vector<Ray> complete[16];int fsign[16],conf[10];
void compress(int i){set<pair<int,int>>uni;for(auto&[m,rows]:bank[i])for(auto&x:rows){int oc=FFO[m];for(int d=0;d<4;d++){int y=x.pair[d];while(y){int l=__builtin_ctz(unsigned(y));if(owb[d][l]>=0)oc|=1<<owb[d][l];y&=y-1;}}uni.emplace(m,oc);}for(auto[m,o]:uni)complete[i].push_back({m,o});}
int attr(int i,int m,int h){return ((m>>h)&1);}
// Scope 10 O + all F; each enumerated station in their union has one symmetric incidence vector. Elementary arc consistency plus a node-limited exact CSP.
struct Dom{vector<int>v;int near,id,of,site;};int seenNode,limitN=1000,stage[8];struct Opt{int type,m,f,o;};vector<Opt> choices[26];int nr,nconf[10],oi[10],fi[16];bool pairOK(int i,int a,int j,int b){
 auto x=choices[i][a],y=choices[j][b];int adj1=x.m>>j&1,adj2=y.m>>i&1;if(adj1!=adj2)return 0;
 return bc(unsigned(x.m&y.m))+bc(val[x.type][0]&val[y.type][0])+adj1<=2;
}
bool resolve(vector<vector<int>> d){if(++seenNode>limitN)return true;
 for(;;){bool change=0;for(int i=0;i<nr;i++)for(int j=0;j<nr;j++)if(i!=j){vector<int>neu;for(int a:d[i]){bool ok=0;for(auto b:d[j])if(pairOK(i,a,j,b)){ok=1;break;}if(ok)neu.push_back(a);}if(neu.size()<d[i].size()){change=1;d[i].swap(neu);if(d[i].empty())return false;}}if(!change)break;}
 int k=-1;for(int i=0;i<nr;i++)if(d[i].size()>1&&(k<0||d[i].size()<d[k].size()))k=i;if(k<0)return true;
 for(int a:d[k]){auto p=d;p[k]={a};if(resolve(move(p)))return true;}return false;}
int go(){nr=10;for(int i=0;i<10;i++)oi[i]=i;for(int f=0;f<nf;f++)fi[f]=fo[f]>=0?fo[f]:nr++;for(int i=0;i<nr;i++)choices[i].clear();
 for(int a=0;a<10;a++){if(allowed[a][ng[a]].empty())return 0;for(int fm:allowed[a][ng[a]]){int m=ng[a];for(int f=0;f<nf;f++)m|=((fm>>f)&1)<<fi[f];choices[a].push_back({os[a],m,fm,ng[a]});}}
 for(int f=0;f<nf;f++)if(fo[f]<0){for(auto r:complete[f]){int m=r.o;for(int j=0;j<nf;j++)m|=(r.mask>>j&1)<<fi[j];bool ok=true;
 for(int a=0;a<10;a++){int b=(r.o>>a)&1;if(bc(r.o&ng[a])+b>2){ok=false;break;}bool some=false;for(auto &u:choices[a])if((u.f>>f&1)==b && bc(u.m&m)+b<=2){some=true;break;}if(!some){ok=false;break;}}
 if(ok)choices[fi[f]].push_back({F[f],m,r.mask,r.o});}if(choices[fi[f]].empty())return 1;}
 vector<vector<int>>d(nr);for(int i=0;i<nr;i++){d[i].resize(choices[i].size());iota(d[i].begin(),d[i].end(),0);}seenNode=0;return resolve(move(d))?4:2;
}
int main(){load();for(int i=8;i<n;i++)npos+=plusq(i);assert(npos==2||npos==3);memset(ow,-1,sizeof ow);for(int i=8;i<n;i++)if(oq(i)){os[nO]=i;ow[i]=nO;if(plusq(i))PW|=1<<nO;nO++;}assert(nO==10);
 for(int c=0;c<4;c++)for(int j=0;j<10;j++)owb[c][j]=ow[W[c][j]];for(int i=0;i<nf;i++)fo[i]=ow[F[i]];for(int m=0;m<(1<<nf);m++)for(int i=0;i<nf;i++)if((m>>i&1)&&fo[i]>=0)FFO[m]|=1<<fo[i];
 for(int i=0;i<10;i++)make(i);for(int i=0;i<nf;i++)if(fo[i]<0){prep(i);compress(i);}
 int K;scanf("%d",&K);int nlive=0;long long w;for(int k=0;k<K;k++){scanf("%lld",&w);int h=0;memset(ng,0,sizeof ng);for(int i=0;i<10;i++)for(int j=0;j<i;j++)if((w>>h++)&1){ng[i]|=1<<j;ng[j]|=1<<i;}int s=go();stage[s]++;if(s==4){printf("%lld\n",w);nlive++;}}
 fprintf(stderr,"far+odd %d %d %d %d %d / %d\n",stage[0],stage[1],stage[2],stage[3],stage[4],K);}
