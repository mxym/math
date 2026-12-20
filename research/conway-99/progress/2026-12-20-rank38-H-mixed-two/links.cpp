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
#include <functional>
using namespace std;
using Mask=uint64_t;
int N,B,request[36],need[36],h[1600][4],R[1600][1600],sig[1600],V[10],pa[10],res[10][10],rankH,depN,rootseen;
Mask m[1600],over[10];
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

// A quadratic plane of square determinant in F7 is anisotropic: any zero norm is zero.
// xy stores coordinates of previous kernel relations in at most two orthogonal pivots.
int geo,kg[2],nm[2],xy[10][2];
bool fits(const Rel&o,int a){
 if(o.ind)return true;
 int q=a<0?o.q0:mod(o.q0-2*o.cc[a]);int v[10];
 for(int i=0;i<depN;i++)v[i]=a<0?o.depDot[i]:mod(o.depDot[i]-dc[i][a]);
 int x=0,y=0;if(geo>=1)x=inv[nm[0]]*v[kg[0]]%7;
 if(geo==2)y=mod(v[kg[1]]-xy[kg[1]][0]*nm[0]*x)*inv[nm[1]]%7;
 for(int i=0;i<depN;i++){
  int pred=geo?xy[i][0]*nm[0]*x:0;if(geo==2)pred+=xy[i][1]*nm[1]*y;
  if(pred%7!=v[i])return false;
 }
 int left=mod(q-(geo?nm[0]*x*x:0)-(geo==2?nm[1]*y*y:0));
 if(left){if(geo==2)return false;if(geo==1){int d=nm[0]*left%7;if(d!=1&&d!=2&&d!=4)return false;}
  kg[geo]=depN;nm[geo]=left;if(geo==0)x=1;else y=1;geo++;
 }xy[depN][0]=x;xy[depN][1]=y;return true;
}
extern int adjacent[18][18];const int SZ=24;struct Rows{array<Mask,SZ> a{};};
Rows sites[36],conf[1600];int nw;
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
  Rel rel=prepareRelation(k,z);for(int a=-1;a<k;a++){int oldGeo=geo;if(a>=0&&(!sig[z]||!sig[V[a]]||pa[a]>=0||(m[z]&m[V[a]])))continue;if(a>=0){pa[k]=a;pa[a]=k;res[k][a]=res[a][k]=mod(R[z][V[a]]-1);}
   int opens=0;for(int j=0;j<=k;j++)opens+=sig[V[j]]&&pa[j]<0;
   if(opens<=9-k&&fits(rel,a)){if(rel.ind)rankH++;else depN++;dfs(k+1,A);if(rel.ind)rankH--;else depN--;}
   geo=oldGeo; if(a>=0){pa[a]=-1;pa[k]=-1;res[k][a]=res[a][k]=R[z][V[a]];}
   if(nodes>=bound||solved)return;
  }
  for(Mask w=m[z];w;w&=w-1)need[__builtin_ctzll(w)]++;
 }}
}
struct Side{int d,W[3][18]{},D[18][18],id[18][18],G[18][18];vector<array<int,3>>tr;vector<int>z,sh;};Side sideL,sideR;
int addv[343][343],dotv[343][343],mul[7][343],idX[18][18],rhs[635],rows;
struct Col{array<int,15> ix;int i,j;};vector<Col>unused_columns;
void read(Side&S,FILE*f){assert(fscanf(f,"%d",&S.d)==1);for(int k=0;k<S.d;k++)for(int &j:S.W[k])assert(fscanf(f,"%d",&j)==1);for(auto&r:S.D)for(auto&j:r)assert(fscanf(f,"%d",&j)==1);
 for(int i=0;i<18;i++)for(int j=0;j<i;j++)if(S.D[i][j]){S.id[i][j]=S.id[j][i]=rows;rhs[rows++]=S.D[i][j];}
 int n;assert(fscanf(f,"%d",&n)==1);for(int o=0;o<n;o++){array<int,3>a;int h=0,k=0;for(int&j:a){assert(fscanf(f,"%d",&j)==1);h=addv[h][S.W[0][j]+7*S.W[1][j]+49*S.W[2][j]];k+=j<6?1:j<12?3:9;}S.tr.push_back(a);S.z.push_back(h);S.sh.push_back(k);}
 for(auto&r:S.G)for(int&j:r)assert(fscanf(f,"%d",&j)==1);
}
void input(FILE*f){for(int i=0;i<343;i++)for(int j=0;j<343;j++){addv[i][j]=(i%7+j%7)%7+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);dotv[i][j]=(i%7*(j%7)+i/7%7*(j/7%7)+i/49*(j/49))%7;}for(int i=0;i<343;i++)for(int j=1;j<7;j++)mul[j][i]=addv[mul[j-1][i]][i];read(sideL,f);read(sideR,f);
 for(int i=0;i<18;i++)for(int j=0;j<18;j++){idX[i][j]=rows;rhs[rows++]=2-(i/6==j/6);}assert(rows<635);}

int adjacent[18][18];
vector<unsigned char> b0,lc,rc,ll,rrr,lr;
vector<Mask>left_masks,right_masks;struct Cand{int x,y;Mask z;};vector<Cand>cand;vector<int>ats[18];
void readgram(const char*g){
 int l=sideL.tr.size(),r=sideR.tr.size();b0.resize(1);lc.resize(l);rc.resize(r);ll.resize(l*l);rrr.resize(r*r);lr.resize(l*r);
 FILE*f=fopen(g,"rb");assert(f);for(auto p:{&b0,&lc,&rc,&ll,&rrr,&lr})assert(fread(p->data(),1,p->size(),f)==p->size());assert(fgetc(f)==EOF);fclose(f);
 for(auto t:sideL.tr)left_masks.push_back((1ULL<<t[0])|(1ULL<<t[1])|(1ULL<<t[2]));
 for(auto t:sideR.tr)right_masks.push_back((1ULL<<t[0])|(1ULL<<t[1])|(1ULL<<t[2]));
 for(int i=0;i<18;i++)for(int j=0;j<18;j++)adjacent[i][j]=sideL.G[i][j];
}
void init(int n,int u,int v){
 int a=n<49?1+49*(n%7):n<56?1+7*(n-49):7,b=n<49?7+49*(n/7):49;
 vector<int>r[27][49];for(int j=0;j<(int)sideR.tr.size();j++){int s=sideR.z[j];r[sideR.sh[j]][(7-dotv[u][s])%7+7*((7-dotv[v][s])%7)].push_back(j);}
 cand.clear();for(auto&x:ats)x.clear();
 for(int i=0;i<(int)sideL.tr.size();i++){int s=sideL.z[i];for(int j:r[26-sideL.sh[i]][dotv[a][s]+7*dotv[b][s]]){
  int k=cand.size();cand.push_back({i,j,left_masks[i]|(right_masks[j]<<18)});for(int z:sideL.tr[i])ats[z].push_back(k);
 }}
}
int single(int q,unsigned long long cap){
 B=q;nodes=solved=rankH=depN=geo=0;fill(rr,rr+11,0);bound=cap;auto&v=ats[q];N=v.size();assert(N<SZ*64);nw=(N+63)/64;
 for(int j=0;j<36;j++){need[j]=j/18==0?sideL.D[j%18][q]:2-(j%18/6==q/6);sites[j]={};}
 Rows all;for(int r=0;r<N;r++){
 auto&c=cand[v[r]];Mask bit=Mask(1)<<(r%64);int wr=r/64;all.a[wr]|=bit;m[r]=c.z&~(Mask(1)<<q);conf[r]={};
 for(Mask w=m[r];w;w&=w-1)sites[__builtin_ctzll(w)].a[wr]|=bit;
 int z=sideL.z[c.x];h[r][0]=z%7;h[r][1]=z/7%7;h[r][2]=z/49;h[r][3]=0;sig[r]=1;for(int i:sideL.tr[c.x])if(adjacent[q][i])sig[r]=0;
 }
 int kl=sideL.tr.size(),kr=sideR.tr.size();
 for(int i=0;i<N;i++){auto&a=cand[v[i]];for(int j=0;j<=i;j++){auto&b=cand[v[j]];
 int val=(i==j?0:4)-b0[0]-lc[a.x]-rc[a.y]-lc[b.x]-rc[b.y]-ll[a.x*kl+b.x]-rrr[a.y*kr+b.y]-lr[a.x*kr+b.y]-lr[b.x*kr+a.y];R[i][j]=R[j][i]=mod(val);
 if(pop(m[i]&m[j])>=2){conf[i].a[j/64]|=Mask(1)<<(j%64);conf[j].a[i/64]|=Mask(1)<<(i%64);}
 }}
 dfs(0,all);return solved?1:nodes==bound?-1:0;
}
int main(int ac,char**av){
 FILE*f=fopen(av[1],"r");assert(f);input(f);fclose(f);readgram(av[2]);f=fopen(av[3],"r");assert(f);int n,u,v,ct=0;auto cap=strtoull(av[4],0,10);int nroots=atoi(av[5]);
 while(fscanf(f," rep %d %d %d",&n,&u,&v)==3){init(n,u,v);vector<int>ids(18);iota(ids.begin(),ids.end(),0);stable_sort(ids.begin(),ids.end(),[](int x,int y){return ats[x].size()<ats[y].size();});
 if(ac>6)ids={atoi(av[6])};int empty=-1,last=0,t=0;unsigned long long steps=0;for(auto q:ids){if(t++>=nroots)break;last=single(q,cap);steps+=nodes;if(last==0){empty=q;break;}}
 printf("%d %d %d %d %d %d %llu\n",ct++,n,u,v,empty>=0?0:-1,empty,steps);fflush(stdout);
 }return 0;
}
