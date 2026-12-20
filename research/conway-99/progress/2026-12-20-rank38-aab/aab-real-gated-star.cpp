#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <numeric>
using std::llround;
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
using namespace std;
const int L=10,M=2400; int n,singleMask,capg[2],limFirst=-1,limSecond=-1; unsigned long long cap=0,nodes=0,depth[11]{},good=0,geom=0; bool truncated=false;
struct Word{int id,g,x,need;array<int,4>a;}; vector<Word>D;vector<int> group[L]; vector<unsigned char>E,H;
inline int mod(int x){int t=x%7;return t<0?t+7:t;}
inline int G(int i,int j){return H[(size_t)i*n+j];} inline int edge(int i,int j){return E[(size_t)i*n+j];}
int Rden=0;std::vector<int>RG;std::vector<unsigned char>RB; inline int rg(int x,int y,int e=0){return RG[(size_t)x*n+y]-(e?Rden:0);}
int inv[]={0,1,4,5,2,3,6},sq[]={0,-1,-1,1,-1,2,3};
struct State{int realrank=0,rr[10]{};double lu[10][10]{},diag[10]{};
int k=0,r=0,nd=0,seen=0,inc1=0,inc2=0,ux=0,un=0,t0=-1;
 int sel[L]{},B[4]{},dep[L]{},mat[L]{},G[L][L]{},v[L]{},coef[L][4]{},piv[4]{},red[4][8]{},rem[L][4]{},pivMask=0;
};
struct Option{int x,j,t;bool in;int c[4]{};int h[4]{},rem[4]{};};
struct Candidate{int x=0,a[4]{},r=0;bool in=false;};
inline void reducer(State&s){int d=s.r;for(int i=0;i<d;i++)for(int j=0;j<4+d;j++)s.red[i][j]=j<4?D[s.sel[s.B[i]]].a[j]:((j-4)==i);
 s.pivMask=0;int row=0;for(int j=0;j<4&&row<d;j++){int v=row;while(v<d&&!s.red[v][j])++v;if(v==d)continue;for(int h=0;h<4+d;h++)swap(s.red[v][h],s.red[row][h]);int f=inv[s.red[row][j]];for(int h=0;h<4+d;h++)s.red[row][h]=mod(s.red[row][h]*f);for(int i=0;i<d;i++)if(i!=row){f=s.red[i][j];if(f)for(int h=0;h<4+d;h++)s.red[i][h]=mod(s.red[i][h]-f*s.red[row][h]);}s.piv[row++]=j;s.pivMask|=1<<j;}assert(row==d);}
inline int dot(const int*a,const int*b,int d){switch(d){case 4:return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];case 3:return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];case 2:return a[0]*b[0]+a[1]*b[1];case 1:return a[0]*b[0];default:return 0;}}
inline Candidate project(const State&s,int x){Candidate c;c.x=x;c.r=s.r;auto &v=D[x].a;int a[4]{};
 for(int i=0;i<s.r;i++){a[i]=v[s.piv[i]];for(int j=0;j<s.r;j++)c.a[j]+=a[i]*s.red[i][4+j];}
 c.in=true;for(int j=0;j<4;j++)if(!(s.pivMask>>j&1)){int g=v[j];for(int i=0;i<s.r;i++)g-=a[i]*s.red[i][j];if(mod(g)){c.in=false;return c;}}for(int j=0;j<s.r;j++)c.a[j]=mod(c.a[j]);return c;}
bool rgate(const State&,int,int);
inline bool can(const State&s,const Candidate&c,int j,Option&o){if(!rgate(s,c.x,j))return false;int x=c.x;o.x=x;o.j=j;o.in=c.in;o.t=0;memcpy(o.c,c.a,sizeof o.c);if(!c.in)return true;
 int d=s.r,q[4],z=-G(x,x);
 for(int a=0;a<d;a++){int b=s.B[a],v=4-G(x,s.sel[b])-(j==b);q[a]=v;int f=v;for(int t=0;t<d;t++)f-=c.a[t]*s.G[s.B[t]][b];
  o.rem[a]=mod(f);z-=c.a[a]*(v+f);o.h[a]=mod(4*(v+f));}z=mod(z);if(sq[z]<0)return false;
 auto cross=[&](int i){return 4-G(x,s.sel[i])-(i==j)-dot(c.a,s.rem[i],d)-dot(q,s.coef[i],d);};
 int t=sq[z];if(s.t0>=0){int f=s.t0;t=mod(cross(f)*inv[3*s.v[f]%7]);if(3*t*t%7!=z)return false;}
 for(int g=0;g<s.nd;g++){int i=s.dep[g];if(i!=s.t0&&mod(cross(i)-3*t*s.v[i]))return false;}o.t=t;return true;}
inline State append(const State&s,const Option&o){State q=s;int x=o.x,k=q.k++;q.sel[k]=x;q.seen|=1<<D[x].g;
 q.inc2|=q.inc1&D[x].x;q.inc1|=D[x].x;int gg=D[x].need;if(gg){q.ux++;if(o.j>=0)q.un^=1<<o.j;else q.un|=1<<k;}
 q.mat[k]=o.j; if(o.j>=0)q.mat[o.j]=k;
 for(int j=0;j<k;j++)q.G[k][j]=q.G[j][k]=mod(4-G(x,q.sel[j])-(j==o.j));q.G[k][k]=mod(-G(x,x));
 if(o.in){q.dep[q.nd++]=k;memcpy(q.coef[k],o.c,sizeof o.c);memcpy(q.rem[k],o.rem,sizeof o.rem);q.v[k]=o.t;if(q.t0<0&&o.t)q.t0=k;}else{for(int g=0;g<q.nd;g++){int i=q.dep[g],h=q.G[i][k];for(int a=0;a<q.r;a++)h-=q.coef[i][a]*q.G[q.B[a]][k];q.rem[i][q.r]=mod(h);}q.B[q.r++]=k;reducer(q);}
 return q;}
// Fast floating proposal, every rejection backed by exact quadratic evaluation.
bool rgate(const State&s,int x,int j){int d=s.k;int cross[10];long long a=rg(x,x);for(int i=0;i<d;i++){
 int wi=s.sel[i],e=i==j;if(!(RB[x*n+wi]&(1<<e)))return false;cross[i]=rg(x,wi,e);}
 if(d<2)return true;for(int i=0;i<d;i++){long long b=rg(s.sel[i],s.sel[i]),u=cross[i];
 for(int k=0;k<i;k++){long long c=rg(s.sel[k],s.sel[k]),v=cross[k],w=rg(s.sel[i],s.sel[k],s.mat[i]==k);if(a*b*c+2*u*v*w<a*w*w+b*v*v+c*u*u)return false;}}
 return true;}
bool realappend(State&q){int k=q.k-1,x=q.sel[k],d=q.realrank;double v[10]{},b[10]{};int rhs[10]{};for(int i=0;i<d;i++){int a=q.rr[i];rhs[i]=rg(x,q.sel[a],q.mat[k]==a);double z=rhs[i];for(int j=0;j<i;j++)z-=q.lu[i][j]*b[j];b[i]=z;v[i]=z/q.diag[i];}
 double alpha=rg(x,x);for(int i=0;i<d;i++)alpha-=v[i]*b[i];
 if(alpha < -0.00001){long long a[10];double h[10]{};for(int i=d-1;i>=0;i--){double z=v[i];for(int j=i+1;j<d;j++)z-=q.lu[j][i]*h[j];h[i]=z;if(std::fabs(z)>1e7)return true;a[i]=llround(z*1024);}
 __int128 z=(__int128)1024*1024*rg(x,x);for(int i=0;i<d;i++){int ii=q.rr[i];z-=2*(__int128)a[i]*1024*rhs[i];for(int j=0;j<d;j++){int jj=q.rr[j];z+=(__int128)a[i]*a[j]*rg(q.sel[ii],q.sel[jj],q.mat[ii]==jj&&ii!=jj);}}if(z<0)return false;}
 if(alpha>0.01){q.rr[d]=k;q.diag[d]=alpha;for(int j=0;j<d;j++)q.lu[d][j]=v[j];q.realrank++;}
 return true;}
bool simultaneous(const State&s,const Option&u,const Option&v){
 int x=u.x,y=v.x;if(!edge(x,y))return false;
 int inter=D[x].x&D[y].x, forbidden=s.inc1|singleMask;
 if(inter&forbidden)return false;
 if(u.j>=0&&u.j==v.j)return false;
 if(!u.in||!v.in)return true;
 int rb=s.r,T=0;for(int a=0;a<rb;a++)T+=u.c[a]*v.h[a]+v.c[a]*u.h[a];
 int C=4-G(x,y)-T;
 auto allowed=[&](int z){if(z>1||!(edge(x,y)&(1<<z)))return false;
  if(z&&(!D[x].need||!D[y].need||u.j>=0||v.j>=0))return false;
  return true;};
 if(allowed(mod(C-3*u.t*v.t)))return true;
 return s.t0<0&&u.t&&v.t&&allowed(mod(C+3*u.t*v.t));
}
bool walk(const State&s){nodes++;depth[s.k]++;if(cap&&nodes>cap){truncated=true;return true;}if(s.k==10){assert(!s.un&&s.inc1==0xffffff&&s.inc2==(0xffffff^singleMask));good++;
 printf("WIT");for(int i=0;i<10;i++)printf(" %d:%d",D[s.sel[i]].id,s.mat[i]);puts("");fflush(stdout);return false;}
 int invm=s.inc2|(singleMask&s.inc1),f=8-s.ux,gu=0,tw=0,need0=__builtin_popcount((unsigned)s.un),best=100000;
 vector<Option>bestOpt;int gbest=-1;array<vector<Option>,10>all;int alive[10],gn=0;
 for(int g=0;g<10;g++){if(s.seen>>g&1)continue;if(s.k<2&&limFirst>=0&&g!=capg[s.k])continue;
 vector<Option> opts;int go=0;for(int x:group[g]){if((s.k==0&&limFirst>=0&&x!=limFirst)||(s.k==1&&limSecond>=0&&x!=limSecond))continue;
 if(D[x].x&invm)continue;bool ok=true;for(int i=0;i<s.k;i++)if(!edge(x,s.sel[i])){ok=false;break;}if(!ok)continue;
 auto c=project(s,x);int size=opts.size();Option y;
 if(need0+D[x].need<=f-D[x].need&&can(s,c,-1,y))opts.push_back(y);
 if(D[x].need){int m=s.un;while(m){int j=__builtin_ctz((unsigned)m);m&=m-1;if(edge(x,s.sel[j])==3&&can(s,c,j,y))opts.push_back(y);}}
 if(size!=(int)opts.size())go|=D[x].x;
 }
 if(opts.empty())return false;alive[gn++]=g;all[g].swap(opts);tw|=gu&go;gu|=go;
 }
 if((s.k>=2||limFirst<0)&&(((~s.inc1)&0xffffff&~gu)||(((~s.inc1)&0xffffff&~singleMask)&~tw)||((s.inc1&~s.inc2&~singleMask)&~gu)))return false;

 if((s.k>=2||limFirst<0)){
 int dm2=(~s.inc1)&(~singleMask)&0xffffff,dm1=((~s.inc1)&singleMask)|(s.inc1&~s.inc2&~singleMask);
 bool changed=true;while(changed){changed=false;int u1=0,u2=0,u3=0,v1=0,v2=0,v3=0,may[10],must[10];
 for(int k=0;k<gn;k++){int g=alive[k],mm=0,nn=0xffffff;for(auto&o:all[g]){int xx=D[o.x].x;mm|=xx;nn&=xx;}may[g]=mm;must[g]=nn;u3|=u2&mm;u2|=u1&mm;u1|=mm;v3|=v2&nn;v2|=v1&nn;v1|=nn;}
 if((dm2&~u2)||(dm1&~u1)||(dm1&v2)||(dm2&v3))return false;int cover=(dm1&u1&~u2)|(dm2&u2&~u3),stop=(dm1&v1)|(dm2&v2);
 for(int k=0;k<gn;k++){int g=alive[k],need=(cover&may[g])&~must[g],ban=(stop&~must[g])&may[g];if(!(need|ban))continue;
 auto&t=all[g];auto end=remove_if(t.begin(),t.end(),[&](auto&o){int x=D[o.x].x;return ((x&need)!=need)||(x&ban);});if(end!=t.end()){t.erase(end,t.end());if(t.empty())return false;changed=true;}}}
 }
 for(int k=0;k<gn;k++){int g=alive[k];if((int)all[g].size()<best){best=all[g].size();gbest=g;}}
 int siteBest=-1;
 if(s.k>=2||limFirst<0){
  int n1=((~s.inc1)&singleMask)|(s.inc1&~s.inc2&~singleMask);n1&=0xffffff;int cnt[24]{};
  for(int k=0;k<gn;k++)for(const auto &op:all[alive[k]]){unsigned y=D[op.x].x&n1;while(y){int a=__builtin_ctz(y);y&=y-1;cnt[a]++;}}
  while(n1){int a=__builtin_ctz((unsigned)n1);n1&=n1-1;if(cnt[a]<best){siteBest=a;best=cnt[a];}}
 }
 if(siteBest<0)bestOpt.swap(all[gbest]);else{for(int k=0;k<gn;k++)for(auto&op:all[alive[k]])if((D[op.x].x>>siteBest)&1)bestOpt.push_back(op);}

 if(s.r>=3&&gn>1&&s.k>=4){
  auto it=remove_if(bestOpt.begin(),bestOpt.end(),[&](auto& o){
   for(int k=0;k<gn;k++){int g=alive[k];if(g==D[o.x].g)continue;
    bool support=false;for(auto&v:all[g])if(simultaneous(s,o,v)){support=true;break;}if(!support)return true;}
    return false;
  });bestOpt.erase(it,bestOpt.end());
 }
 for(auto&o:bestOpt){State t=append(s,o);if(realappend(t)&&walk(t))return true;}return false;}
int main(int argc,char**argv){int rows;assert(scanf("%d%d%d%d",&n,&singleMask,&capg[0],&capg[1])==4&&n<M);
 D.resize(n);for(int i=0;i<n;i++){auto&w=D[i];assert(scanf("%d%d%d%d%d%d%d%d",&w.id,&w.g,&w.x,&w.need,&w.a[0],&w.a[1],&w.a[2],&w.a[3])==8);group[w.g].push_back(i);}
 E.resize(n*n);H.resize(n*n);for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int z;assert(scanf("%d",&z)==1);E[i*n+j]=E[j*n+i]=z%4;H[i*n+j]=H[j*n+i]=z/4;}
 assert(scanf("%d",&Rden)==1);RG.resize(n*n);for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int z;assert(scanf("%d",&z)==1);RG[i*n+j]=RG[j*n+i]=z;}
 int common=Rden;for(auto v:RG)common=std::gcd(common,v);Rden/=common;for(auto&v:RG)v/=common;assert(Rden<100000);RB.resize(n*n);
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){int h=E[i*n+j];if(!h)continue;long long a=rg(i,i),b=rg(j,j),z=rg(i,j),t=z-Rden;RB[i*n+j]=RB[j*n+i]=int(a*b>=z*z)+2*int(a*b>=t*t);if(a*b<t*t)h&=~2;if(h==1&&a*b<z*z)h=0;E[i*n+j]=E[j*n+i]=h;}
 int a=argc>1?atoi(argv[1]):-1,b=argc>2?atoi(argv[2]):-1;if(argc>3)cap=strtoull(argv[3],NULL,10);if(a>=0)limFirst=group[capg[0]].at(a);if(b>=0)limSecond=group[capg[1]].at(b);
 State s;walk(s);printf("RESULT %d %d %zu %zu %llu %llu %d",a,b,group[capg[0]].size(),group[capg[1]].size(),nodes,good,(int)truncated);for(auto d:depth)printf(" %llu",d);puts("");}
