#include <bits/stdc++.h>
using namespace std;using M=uint64_t;using V=array<int,4>;int N,dr,W[36][36],Q[36][36],iv[]={0,1,4,5,2,3,6};struct Opt{array<int,6>x;V h;int base;array<int,36>p;M m=0,one=0,two=0;};vector<Opt>A;int mo(int x){return(x%7+7)%7;}int bit(M x){return __builtin_popcountll(x);}int gram(int i,int j){int s=A[i].base;for(int a:A[j].x)s+=A[i].p[a];return s%7;}bool el(int i,int j){return i!=j&&bit(A[i].m&A[j].m)<=1&&!(A[i].m&~A[j].one)&&!(A[j].m&~A[i].one);}
struct Bas{array<V,4>H{};array<array<int,12>,4>C{};array<array<int,12>,12>Z{};int nr=0;};int K[12][12],id[12],adj[12],center,maxfree;long long budget,nodes,complete=0,success=0;bool gaveup;
bool gramadd(Bas&b,int t,V h){
 array<int,12>v{};v[t]=1;for(int i=0;i<4;i++){int z=h[i];if(!z)continue;if(!b.H[i][i]){int s=iv[z];for(int j=i;j<4;j++)b.H[i][j]=h[j]*s%7;for(int j=0;j<=t;j++)b.C[i][j]=v[j]*s%7;return true;}for(int j=i;j<4;j++)h[j]=(49+h[j]-z*b.H[i][j])%7;for(int j=0;j<=t;j++)v[j]=(49+v[j]-z*b.C[i][j])%7;}
 int r[12];for(int i=0;i<=t;i++){int s=0;for(int j=0;j<=t;j++)s+=K[i][j]*v[j];r[i]=s%7;}
 for(int a=-1;a<b.nr;a++){int s=0;auto&u=a<0?v:b.Z[a];for(int i=0;i<=t;i++)s+=u[i]*r[i];if(s%7)return false;}b.Z[b.nr++]=v;return true;
}
int ddw[36];int sg;int lo[36],hi[36],use[36],pairs[36][36],sval[36];vector<int>pool;long long nodes1[7],posgood=0;long long cap0;bool stopped=false;const int NM=32;int nbw;struct Bit{array<M,NM>b{};};Bit site[36],over[1900];int cnt(const Bit&a){int s=0;for(int z=0;z<nbw;z++)s+=bit(a.b[z]);return s;}
inline int pairrank(int u,int v){return max(0,bit(A[u].m&A[v].m)-2);}

Bit mnloc[36];int mnb;vector<int>negative;long long join6=0,joinReal=0,joinRank=0;int needp[6],needn[6];

long long tested=0,basegood=0,posgraph=0;int EE=0, ownUsed=0, remNE,degF[12],wantF[12],oldOwn[12];unsigned EA[12];
bool joints(int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(bit(A[id[i]].m&A[id[j]].m)+bit(EA[i]&EA[j])+int(EA[i]>>j&1)>2)return false;return true;}
void neg(const Bas&b,int t,Bit avail,array<int,36> target,int Ps[6],int edges){
 if(t==12){joinRank++;if(edges!=remNE)return;for(int k=0;k<6;k++)if(Ps[k]!=needp[k]||degF[k+6]!=wantF[k+6])return;
 for(int i=0;i<12;i++)for(int a=0;a<36;a++){int c=int(A[id[i]].m>>a&1);for(int v:A[id[i]].x)c+=W[a][v];for(int h=0;h<12;h++)if((EA[i]>>h&1)&&(A[id[h]].m>>a&1))c++;if(c>2)return;}
 joinReal++;if(joinReal<=3){printf("LIVE");for(int i=0;i<12;i++)printf(" %d",id[i]);for(int i=0;i<12;i++)printf(" %u",EA[i]);puts("");fflush(stdout);}return;}
 int top=12-t;Bit live=avail;int ax=-1,min0=99999,re=0;for(int j=0;j<36;j++)if(target[j]){
 if(target[j]>top)return;if(target[j]==top)for(int k=0;k<mnb;k++)live.b[k]&=mnloc[j].b[k];}
 for(int j=0;j<36;j++)if(target[j]){int ct=0;for(int k=0;k<mnb;k++)ct+=bit(live.b[k]&mnloc[j].b[k]);if(ct<target[j])return;if(ct-target[j]<min0){min0=ct-target[j];ax=j;re=target[j];}}
 if(ax<0)return;int still=min0+re;for(int k=0;k<mnb;k++){M z=live.b[k]&mnloc[ax].b[k];while(z){if(still--<re)return;int j=__builtin_ctzll(z);z&=z-1;live.b[k]&=~(1ULL<<j);int x=negative[64*k+j];auto&v=A[x];M okmask=0,reqmask=0;bool yes=true;int co=0,sa=0;for(int u:v.x){co+=sg*sval[u];for(int h:v.x)if(u<h&&pairs[u][h]>=Q[u][h])yes=false;}for(int h=0;h<t;h++){int shared=bit(v.m&A[id[h]].m);if(shared>2)yes=false;int left=h<6?needp[h]-Ps[h]:wantF[h]-degF[h];
 if(left>0&&shared<2&&el(x,id[h]))okmask|=1u<<h;if(left==top)reqmask|=1u<<h;}
 if(!yes||(reqmask&~okmask))continue;auto tg=target;Bit n2=live;for(int u:v.x)if(--tg[u]==0)for(int h=0;h<mnb;h++)n2.b[h]&=~mnloc[u].b[h];for(int u:v.x)for(int h:v.x)if(u<h)pairs[u][h]++;
 id[t]=x;K[t][t]=mo(gram(x,x)+3);oldOwn[t]=sa;int ds[12];for(int h=0;h<t;h++)ds[h]=gram(x,id[h]);
 for(M m=okmask;;m=(m-1)&okmask){if((m&reqmask)==reqmask){int g=bit(m>>6),need=bit(m&63)+co-4-sa;if(g<=need&&need<=5&&need+bit(m&63)<=8&&need<=remNE&&need-g<=top-1&&edges+g<=remNE){
  EA[t]=m;for(int h=0;h<t;h++){int y=m>>h&1;K[h][t]=K[t][h]=mo(ds[h]-y);if(y)EA[h]|=1u<<t;if(h<6)Ps[h]+=y;else degF[h]+=y;}degF[t]=g;wantF[t]=need;
  if(joints(t+1)){Bas bb=b;if(gramadd(bb,t,v.h))neg(bb,t+1,n2,tg,Ps,edges+g);}
  for(int h=0;h<t;h++){int y=m>>h&1;EA[h]&=~(1u<<t);if(h<6)Ps[h]-=y;else degF[h]-=y;}EA[t]=0;}}
 if(!m)break;}
 for(int u:v.x)for(int h:v.x)if(u<h)pairs[u][h]--;
 }}}
void process(){
 ++tested;array<int,36> tar{};memset(use,0,sizeof use);memset(pairs,0,sizeof pairs);
 for(int i=0;i<6;i++)for(int a:A[id[i]].x){use[a]++;for(int b:A[id[i]].x)if(a<b)pairs[a][b]++;}
 Bit mm;for(int i=0;i<(int)negative.size();i++)mm.b[i/64]|=1ULL<<(i%64);int delta=0;
 for(int a=0;a<36;a++){tar[a]=use[a]-sg*ddw[a];if(tar[a]<0||tar[a]>6)return;delta+=sg*sval[a]*(use[a]+tar[a]);if(!tar[a])for(int b=0;b<mnb;b++)mm.b[b]&=~mnloc[a].b[b];if(tar[a]==6)for(int b=0;b<mnb;b++)mm.b[b]&=mnloc[a].b[b];}
 if(delta%2)return;delta/=2;
 for(int a=0;a<36;a++){int ct=0;for(int b=0;b<mnb;b++)ct+=bit(mm.b[b]&mnloc[a].b[b]);if(ct<tar[a])return;for(int b=a+1;b<36;b++)if(tar[a]+tar[b]>6+Q[a][b]-pairs[a][b])return;}basegood++;
 int off[6],bc[6][36],gb[6][6],share[6][6];vector<pair<int,int>>edges;
 for(int i=0;i<6;i++){off[i]=4;for(int a:A[id[i]].x)off[i]+=sg*sval[a];for(int a=0;a<36;a++){bc[i][a]=2-int(A[id[i]].m>>a&1);for(int b:A[id[i]].x)bc[i][a]-=W[a][b];}
 for(int h=0;h<=i;h++){gb[h][i]=gb[i][h]=mo(gram(id[i],id[h])+3*int(i==h));if(h<i){share[h][i]=share[i][h]=bit(A[id[i]].m&A[id[h]].m);if(el(id[i],id[h]))edges.emplace_back(i,h);}}}
 for(unsigned m=0;m<(1u<<int(edges.size()));m++){int e=bit(m);remNE=e+delta;if(remNE<0||remNE>15)continue;fill(EA,EA+12,0);for(unsigned b=m;b;b&=b-1){auto[i,h]=edges[__builtin_ctz(b)];EA[i]|=1u<<h;EA[h]|=1u<<i;}bool yes=true;
 for(int i=0;i<6&&yes;i++){degF[i]=bit(EA[i]);int r=needp[i]=degF[i]+off[i];if(r<0||r>6||r+degF[i]>8){yes=false;break;}
 for(int h=0;h<i;h++){int cap=2-int(EA[i]>>h&1)-share[i][h]-bit(EA[i]&EA[h]);if(cap<0||r+needp[h]>6+cap){yes=false;break;}}
 for(int a=0;a<36&&yes;a++){int cap=bc[i][a];for(unsigned b=EA[i];b;b&=b-1)cap-=int(A[id[__builtin_ctz(b)]].m>>a&1);if(cap<0||r+tar[a]>6+cap)yes=false;}}
 if(!yes)continue;Bas b{};for(int i=0;i<6&&yes;i++){for(int h=0;h<=i;h++)K[i][h]=K[h][i]=mo(gb[i][h]-int(EA[i]>>h&1));yes=gramadd(b,i,A[id[i]].h);}if(!yes)continue;posgraph++;
 int ps[6]{};neg(b,6,mm,tar,ps,0);}
}
int main(int argc,char**argv){FILE*f=fopen(argv[1],"r");fscanf(f,"%d%d",&N,&dr);A.resize(N);for(auto&z:A){for(int&x:z.x){fscanf(f,"%d",&x);z.m|=1ULL<<x;}for(int&x:z.h)fscanf(f,"%d",&x);fscanf(f,"%d",&z.base);for(int&x:z.p)fscanf(f,"%d",&x);}for(auto&z:W)for(int&x:z)fscanf(f,"%d",&x);for(auto&z:Q)for(int&x:z)fscanf(f,"%d",&x);fclose(f);
 for(auto&z:A){for(int i=0;i<36;i++){int p=2-int(z.m>>i&1);for(int j:z.x)p-=W[i][j];assert(p>=0&&p<=2);if(p>0)z.one|=1ULL<<i;if(p>1)z.two|=1ULL<<i;}}

int dh[36],nv,nn;FILE*p=fopen(argv[2],"r");fscanf(p,"%d%d",&nv,&nn);assert(nv==N);for(int&z:dh)fscanf(p,"%d",&z);for(int&z:sval)fscanf(p,"%d",&z);vector<int>val(N);for(int&z:val)fscanf(p,"%d",&z);sg=atoi(argv[4]);assert(sg==1||sg==-1);for(int a=0;a<36;a++)ddw[a]=dh[a];
 for(int i=0;i<N;i++)if(val[i]==-sg){auto &w=A[i];int delta=4;for(int a:w.x)delta-=sg*sval[a];if(delta< -5||delta>6)continue;int k=negative.size();negative.push_back(i);assert(k<NM*64);for(int u:A[i].x)mnloc[u].b[k/64]|=1ULL<<(k%64);}mnb=(negative.size()+63)/64;
 int f0=argc>5?atoi(argv[5]):0,last=argc>6?atoi(argv[6]):INT_MAX;FILE*lst=!strcmp(argv[3],"-")?stdin:fopen(argv[3],"r");assert(lst);long long n=0;while(fscanf(lst,"%d",id)==1){for(int k=1;k<6;k++)assert(fscanf(lst,"%d",id+k)==1);if(n>=last)break;if(n++<f0)continue;for(int k=0;k<6;k++)assert(val[id[k]]==sg);process();}printf("KS6 %lld %lld %lld %lld %lld from=%d to=%d read=%lld\n",tested,basegood,posgraph,joinRank,joinReal,f0,last,n);}
