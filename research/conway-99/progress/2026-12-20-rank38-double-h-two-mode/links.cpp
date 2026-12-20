#include <array>
#include <vector>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <string>
#include <map>
#include <numeric>
using namespace std;
using Mask=uint64_t;
int N,B,request[36],need[36],h[800][4],R[800][800],sig[800],V[10],pa[10],res[10][10],rankH,depN,rootseen;
Mask m[800],over[10];
int hh[4][4],hc[4][10],pivs[4],dc[10][10],clr[10],basisSign[10]; // basis generators are unit pivot and not reduced upward.
int inv[7]={0,1,4,5,2,3,6};
using C=array<int,10>;
int mod(int x){return(x%7+7)%7;}
unsigned long long nodes,secs,leaf,bound,rr[11];int solved;
struct Rel{int q0=0, depDot[10]={},cc[10]={},ind=0;};
Rel prepareRelation(int k,int z){
 Rel o;o.cc[k]=1;int a[4];copy(h[z],h[z]+4,a);
 for(int i=0;i<rankH;i++){int s=a[pivs[i]];if(!s)continue;for(int j=0;j<4;j++)a[j]=mod(a[j]-s*hh[i][j]);for(int j=0;j<k;j++)o.cc[j]=mod(o.cc[j]-s*hc[i][j]);}
 int p=0;while(p<4&&!a[p])p++;
 if(p!=4){o.ind=1;pivs[rankH]=p;int d=inv[a[p]];for(int j=0;j<4;j++)hh[rankH][j]=a[j]*d%7;for(int j=0;j<10;j++)hc[rankH][j]=o.cc[j]*d%7;return o;}
 int v[10]={};for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)v[i]+=o.cc[j]*res[i][j];
 for(int i=0;i<=k;i++)o.q0+=o.cc[i]*v[i];o.q0%=7;
 for(int i=0;i<depN;i++){for(int j=0;j<k;j++)o.depDot[i]+=dc[i][j]*v[j];o.depDot[i]%=7;}
 copy(o.cc,o.cc+10,dc[depN]);return o;
}
bool fits(const Rel&o,int a){
 if(o.ind)return true;
 int q=a<0?o.q0:mod(o.q0-2*o.cc[a]);if(q==3||q==5||q==6)return false;
 int s=q==0?0:q==1?1:q==2?3:2;bool anchored=false;
 for(int i=0;i<depN;i++){int d=a<0?o.depDot[i]:mod(o.depDot[i]-dc[i][a]);if(!clr[i]){if(d)return false;continue;}
  int t=inv[clr[i]]*d%7;if(t*t%7!=q||(anchored&&t!=s))return false;s=t;anchored=true;
 }clr[depN]=s;return true;
}
extern int adjacent[18][18];const int SZ=12;struct Rows{array<Mask,SZ> a{};};
Rows sites[36],conf[800];int nw;
int pop(Mask w){return __builtin_popcountll(w);}
void dfs(int k,Rows Q){
 nodes++;rr[k]++;if(nodes>=bound||solved)return;
 if(k==10){for(int i=0;i<10;i++)if(sig[V[i]]&&pa[i]<0)return;solved=1;return;}
 int vi=-1,best=0;
 for(int v=0;v<36;v++)if(need[v]){
  int c=0;for(int w=0;w<nw;w++)c+=pop(sites[v].a[w]&Q.a[w]);if(c<need[v])return;
  int score=need[v]==1?c:c*(c-1)/2; if(v/18==B/18 && adjacent[B%18][v%18])score=(score+1)/2; if(vi<0||score<best){vi=v;best=score;}
 }
 if(vi<0)return;
 for(int b0=0;b0<nw;b0++){Mask qq=Q.a[b0]&sites[vi].a[b0];while(qq){
  int z=64*b0+__builtin_ctzll(qq);Mask bit=qq&-qq;qq^=bit;Q.a[b0]^=bit;
  Rows A=Q;V[k]=z;pa[k]=-1;
  for(int w=0;w<nw;w++)A.a[w]&=~conf[z].a[w];
  for(Mask w=m[z];w;w&=w-1){int j=__builtin_ctzll(w);if(--need[j]==0)for(int n=0;n<nw;n++)A.a[n]&=~sites[j].a[n];}
  for(int j=0;j<k;j++)res[j][k]=res[k][j]=R[V[j]][z];res[k][k]=R[z][z];
  Rel rel=prepareRelation(k,z);for(int a=-1;a<k;a++){if(a>=0&&(!sig[z]||!sig[V[a]]||pa[a]>=0||(m[z]&m[V[a]])))continue;if(a>=0){pa[k]=a;pa[a]=k;res[k][a]=res[a][k]=mod(R[z][V[a]]-1);}
   int opens=0;for(int j=0;j<=k;j++)opens+=sig[V[j]]&&pa[j]<0;
   if(opens<=9-k&&fits(rel,a)){if(rel.ind)rankH++;else depN++;dfs(k+1,A);if(rel.ind)rankH--;else depN--;}
   if(a>=0){pa[a]=-1;pa[k]=-1;res[k][a]=res[a][k]=R[z][V[a]];}
   if(nodes>=bound||solved)return;
  }
  for(Mask w=m[z];w;w&=w-1)need[__builtin_ctzll(w)]++;
 }}
}
using Triple=array<int,3>;Triple tri[612];int DW[3][18],D[18][18],shape[612],key[612],dotv[343][343],sumv[343][343],mul[7][343];
Mask xm[612];unsigned char bb,lc[612],rc[612],ll[612][612],tt[612][612],lt[612][612];
int adjacent[18][18];int xyz[18];
void input(const char* f0,const char*f1){
 FILE*f=fopen(f0,"r");assert(f);for(auto&r:DW)for(auto&v:r)assert(fscanf(f,"%d",&v)==1);for(auto&r:D)for(auto&v:r)assert(fscanf(f,"%d",&v)==1);
 int k;assert(fscanf(f,"%d",&k)==1&&k==612);
 for(int x=0;x<343;x++)for(int y=0;y<343;y++){sumv[x][y]=(x%7+y%7)%7+7*((x/7%7+y/7%7)%7)+49*((x/49+y/49)%7);dotv[x][y]=(x%7*(y%7)+x/7%7*(y/7%7)+x/49*(y/49))%7;}
 for(int x=0;x<343;x++)for(int a=1;a<7;a++)mul[a][x]=sumv[x][mul[a-1][x]];
 for(int i=0;i<18;i++)xyz[i]=DW[0][i]+7*DW[1][i]+49*DW[2][i];
 for(int a=0;a<612;a++)for(int&i:tri[a]){assert(fscanf(f,"%d",&i)==1);key[a]=sumv[key[a]][xyz[i]];xm[a]|=Mask(1)<<i;shape[a]+=i<6?1:i<12?3:9;}
 fclose(f);FILE*bin=fopen(f1,"rb");assert(bin);for(auto p:{pair<void*,size_t>(&bb,1),{lc,612},{rc,612},{ll,612*612},{tt,612*612},{lt,612*612}})assert(fread(p.first,1,p.second,bin)==p.second);fclose(bin);
 // The actual bit masks for H (validated against the input in the wrapper).
 FILE*gd=fopen("h-graph.txt","r");assert(gd);for(auto&r:adjacent)for(auto& x:r)assert(fscanf(gd,"%d",&x)==1);fclose(gd);
}
struct Cand{int x,y;Mask z;int hv[4];};vector<Cand> cand;vector<int> ats[36];
void init(int n,int u,int v){
 int a=n<49?1+49*(n%7):n<56?1+7*(n-49):7, b=n<49?7+49*(n/7):49;
 int a4=-1;bool sp[343]={};for(int i=0;i<7;i++)for(int j=0;j<7;j++)sp[sumv[mul[i][u]][mul[j][v]]]=1;
 for(int g:{1,7,49})if(!sp[g]){a4=g;break;}assert(a4>=0);
 vector<int>right[27][49];for(int i=0;i<612;i++)right[shape[i]][(7-dotv[key[i]][u])%7+7*((7-dotv[key[i]][v])%7)].push_back(i);
 cand.clear();for(auto&f:ats)f.clear();
 for(int i=0;i<612;i++){int s=key[i];for(int j:right[26-shape[i]][dotv[s][a]+7*dotv[s][b]]){
  Cand c={i,j,xm[i]|(xm[j]<<18),{s%7,s/7%7,s/49,dotv[key[j]][a4]}};int k=cand.size();cand.push_back(c);for(Mask w=c.z;w;w&=w-1)ats[__builtin_ctzll(w)].push_back(k);
 }}
}
int single(int q,unsigned long long cap){
 B=q;nodes=solved=rankH=depN=0;fill(rr,rr+11,0);bound=cap;auto&v=ats[q];N=v.size();assert(N<SZ*64);nw=(N+63)/64;
 for(int j=0;j<36;j++){need[j]=j/18==q/18?D[j%18][q%18]:2-(j%18/6==q%18/6);sites[j]={};}
 Rows all;for(int r=0;r<N;r++){
  auto&c=cand[v[r]];Mask bit=Mask(1)<<(r%64);int wr=r/64;all.a[wr]|=bit;m[r]=c.z&~(Mask(1)<<q);conf[r]={};
  for(Mask w=m[r];w;w&=w-1)sites[__builtin_ctzll(w)].a[wr]|=bit;
  copy(c.hv,c.hv+4,h[r]);sig[r]=1;for(int v:tri[q<18?c.x:c.y])if(adjacent[q%18][v])sig[r]=0;
 }
 for(int i=0;i<N;i++){auto&a=cand[v[i]];for(int j=0;j<=i;j++){auto&b=cand[v[j]];
 int val=(i==j?0:4)-bb-lc[a.x]-rc[a.y]-lc[b.x]-rc[b.y]-ll[a.x][b.x]-tt[a.y][b.y]-lt[a.x][b.y]-lt[b.x][a.y];
 R[i][j]=R[j][i]=mod(val);
 if(pop(m[i]&m[j])>=2){conf[i].a[j/64]|=Mask(1)<<(j%64);conf[j].a[i/64]|=Mask(1)<<(i%64);}
 }}
 dfs(0,all);return solved?1:nodes==bound?-1:0;
}
int main(int argc,char**argv){
 input(argv[1],argv[2]);FILE*f=fopen(argv[3],"r");int n,u,v,t=0,skip=atoi(argv[4]),limit=atoi(argv[5]),numRoots=atoi(argv[7]);unsigned long long cap=strtoull(argv[6],0,10);
 for(int idx=0;fscanf(f," rep %d %d %d",&n,&u,&v)==3;idx++){if(idx<skip)continue;if(t++==limit)break;init(n,u,v);
  vector<int> roots(36);iota(roots.begin(),roots.end(),0);roots.erase(remove_if(roots.begin(),roots.end(),[](int i){int v=i%18; for(int k=0;k<v;k++)if(xyz[k]==mul[6][xyz[v]])return true;return false;}),roots.end());stable_sort(roots.begin(),roots.end(),[](int i,int j){return ats[i].size()<ats[j].size();});
  if(argc>8)roots={atoi(argv[8])};int state=-1,root=-1;unsigned long long alln=0;
  for(int q:roots){if(numRoots--<=0)break;int s=single(q,cap);alln+=nodes;if(s==0){root=q;state=0;break;}}
  numRoots=atoi(argv[7]);printf("%d %d %d %d %d %d %llu\n",idx,n,u,v,state,root,alln);fflush(stdout);
 }
}
