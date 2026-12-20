#include <algorithm>
#include <array>
#include <cassert>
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
int inv[]={0,1,4,5,2,3,6},sq[]={0,-1,-1,1,-1,2,3};
struct State{int k=0,r=0,nd=0,seen=0,inc1=0,inc2=0,ux=0,un=0,t0=-1;
 int sel[L]{},B[4]{},dep[L]{},mat[L]{},G[L][L]{},v[L]{},coef[L][4]{},piv[4]{},red[4][8]{};
};
struct Option{int x,j,t;bool in;int c[4]{};};
struct Candidate{int x=0,a[4]{},r=0;bool in=false;};
inline void reducer(State&s){int d=s.r;for(int i=0;i<d;i++)for(int j=0;j<4+d;j++)s.red[i][j]=j<4?D[s.sel[s.B[i]]].a[j]:((j-4)==i);
 int row=0;for(int j=0;j<4&&row<d;j++){int v=row;while(v<d&&!s.red[v][j])++v;if(v==d)continue;for(int h=0;h<4+d;h++)swap(s.red[v][h],s.red[row][h]);int f=inv[s.red[row][j]];for(int h=0;h<4+d;h++)s.red[row][h]=mod(s.red[row][h]*f);for(int i=0;i<d;i++)if(i!=row){f=s.red[i][j];if(f)for(int h=0;h<4+d;h++)s.red[i][h]=mod(s.red[i][h]-f*s.red[row][h]);}s.piv[row++]=j;}assert(row==d);}
inline Candidate project(const State&s,int x){Candidate c;c.x=x;c.r=s.r;int a[4];for(int j=0;j<4;j++)a[j]=D[x].a[j];
 for(int i=0;i<s.r;i++){int f=a[s.piv[i]];if(f){for(int j=0;j<s.r;j++)c.a[j]+=f*s.red[i][4+j];for(int j=0;j<4;j++)a[j]=mod(a[j]-f*s.red[i][j]);}}
 for(int j=0;j<s.r;j++)c.a[j]=mod(c.a[j]);c.in=!(a[0]|a[1]|a[2]|a[3]);return c;}
inline bool can(const State&s,const Candidate&c,int j,Option&o){int x=c.x;o.x=x;o.j=j;o.in=c.in;o.t=0;memcpy(o.c,c.a,sizeof o.c);if(!c.in)return true;
 int d=s.r,k=s.k,q[10],h[10];for(int i=0;i<k;i++){int z=4-G(x,s.sel[i])-(i==j);q[i]=z;for(int f=0;f<d;f++)z-=c.a[f]*s.G[s.B[f]][i];h[i]=mod(z);}
 int z=-G(x,x);for(int f=0;f<d;f++)z-=c.a[f]*(q[s.B[f]]+h[s.B[f]]);z=mod(z);if(sq[z]<0)return false;
 int t=sq[z];if(s.t0>=0){int f=s.t0,v=h[f];for(int l=0;l<d;l++)v-=s.coef[f][l]*h[s.B[l]];t=mod(v*inv[3*s.v[f]%7]);if(3*t*t%7!=z)return false;}
 for(int g=0;g<s.nd;g++){int i=s.dep[g],v=h[i]-3*t*s.v[i];for(int l=0;l<d;l++)v-=s.coef[i][l]*h[s.B[l]];if(mod(v))return false;}o.t=t;return true;}
inline State append(const State&s,const Option&o){State q=s;int x=o.x,k=q.k++;q.sel[k]=x;q.seen|=1<<D[x].g;
 q.inc2|=q.inc1&D[x].x;q.inc1|=D[x].x;int gg=D[x].need;if(gg){q.ux++;if(o.j>=0)q.un^=1<<o.j;else q.un|=1<<k;}
 q.mat[k]=o.j; if(o.j>=0)q.mat[o.j]=k;
 for(int j=0;j<k;j++)q.G[k][j]=q.G[j][k]=mod(4-G(x,q.sel[j])-(j==o.j));q.G[k][k]=mod(-G(x,x));
 if(o.in){q.dep[q.nd++]=k;memcpy(q.coef[k],o.c,sizeof o.c);q.v[k]=o.t;if(q.t0<0&&o.t)q.t0=k;}else{q.B[q.r++]=k;reducer(q);}
 return q;}
bool walk(const State&s){nodes++;depth[s.k]++;if(cap&&nodes>cap){truncated=true;return true;}if(s.k==10){assert(!s.un&&s.inc1==0xffffff&&s.inc2==(0xffffff^singleMask));good++;
 printf("WIT");for(int i=0;i<10;i++)printf(" %d:%d",D[s.sel[i]].id,s.mat[i]);puts("");fflush(stdout);return true;}
 int invm=s.inc2|(singleMask&s.inc1),f=8-s.ux,gu=0,tw=0,need0=__builtin_popcount((unsigned)s.un),best=100000;
 vector<Option>bestOpt;int gbest=-1;
 for(int g=0;g<10;g++){if(s.seen>>g&1)continue;if(s.k<2&&g!=capg[s.k])continue;
 vector<Option> opts;int go=0;for(int x:group[g]){if((s.k==0&&limFirst>=0&&x!=limFirst)||(s.k==1&&limSecond>=0&&x!=limSecond))continue;
 if(D[x].x&invm)continue;bool ok=true;for(int i=0;i<s.k;i++)if(!edge(x,s.sel[i])){ok=false;break;}if(!ok)continue;
 auto c=project(s,x);int size=opts.size();Option y;
 if(need0+D[x].need<=f-D[x].need&&can(s,c,-1,y))opts.push_back(y);
 if(D[x].need){int m=s.un;while(m){int j=__builtin_ctz((unsigned)m);m&=m-1;if(edge(x,s.sel[j])==3&&can(s,c,j,y))opts.push_back(y);}}
 if(size!=(int)opts.size())go|=D[x].x;
 }
 if(opts.empty())return false;if((int)opts.size()<best){best=opts.size();bestOpt.swap(opts);gbest=g;}tw|=gu&go;gu|=go;
 }
 if(s.k>=2&&(((~s.inc1)&0xffffff&~gu)||(((~s.inc1)&0xffffff&~singleMask)&~tw)||((s.inc1&~s.inc2&~singleMask)&~gu)))return false;
 for(auto&o:bestOpt)if(walk(append(s,o)))return true;return false;}
int main(int argc,char**argv){int rows;assert(scanf("%d%d%d%d",&n,&singleMask,&capg[0],&capg[1])==4&&n<M);
 D.resize(n);for(int i=0;i<n;i++){auto&w=D[i];assert(scanf("%d%d%d%d%d%d%d%d",&w.id,&w.g,&w.x,&w.need,&w.a[0],&w.a[1],&w.a[2],&w.a[3])==8);group[w.g].push_back(i);}
 E.resize(n*n);H.resize(n*n);for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int z;assert(scanf("%d",&z)==1);E[i*n+j]=E[j*n+i]=z%4;H[i*n+j]=H[j*n+i]=z/4;}
 int a=argc>1?atoi(argv[1]):-1,b=argc>2?atoi(argv[2]):-1;if(argc>3)cap=strtoull(argv[3],NULL,10);if(a>=0)limFirst=group[capg[0]].at(a);if(b>=0)limSecond=group[capg[1]].at(b);
 State s;walk(s);printf("RESULT %d %d %zu %zu %llu %llu %d",a,b,group[capg[0]].size(),group[capg[1]].size(),nodes,good,(int)truncated);for(auto d:depth)printf(" %llu",d);puts("");}
