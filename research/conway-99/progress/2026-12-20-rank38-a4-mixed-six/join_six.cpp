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

int EE=0, ownUsed=0, remNE,degF[12],wantF[12],oldOwn[12];unsigned EA[12];
bool joints(int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(bit(A[id[i]].m&A[id[j]].m)+bit(EA[i]&EA[j])+int(EA[i]>>j&1)>2)return false;return true;}
void neg(const Bas&b,int t,Bit avail,array<int,36> target,int Ps[6],int edges){
 if(t==12){joinRank++;if(edges!=remNE)return;for(int k=0;k<6;k++)if(Ps[k]!=needp[k]||degF[k+6]!=wantF[k+6])return;
 int cost=0;for(int i=0;i<36;i++)if(sval[i]==0){int a=use[i];for(int h=0;h<36;h++)if(W[i][h]&&sval[h]==sg)++a;cost+=(a-1)*(a-2)/2;}for(int i=0;i<36;i++)if(sval[i]){int a=sval[i]==sg?use[i]:use[i]-sg*ddw[i];cost+=a*(a-1)/2;}for(int i=0;i<12;i++){int a=degF[i]+oldOwn[i];cost+=a*(a-1)/2;}if(cost>15-5*EE)return;
 joinReal++;if(joinReal<=3){printf("TYPE %d",cost);for(int i=0;i<12;i++)printf(" %d",id[i]);for(int i=0;i<12;i++)printf(" %u",EA[i]);puts("");fflush(stdout);}return;}
 int top=12-t;Bit live=avail;int ax=-1,min0=99999,re=0;for(int j=0;j<36;j++)if(target[j]){
 if(target[j]>top)return;if(target[j]==top)for(int k=0;k<mnb;k++)live.b[k]&=mnloc[j].b[k];}
 for(int j=0;j<36;j++)if(target[j]){int ct=0;for(int k=0;k<mnb;k++)ct+=bit(live.b[k]&mnloc[j].b[k]);if(ct<target[j])return;if(ct-target[j]<min0){min0=ct-target[j];ax=j;re=target[j];}}
 if(ax<0)return;int still=min0+re;for(int k=0;k<mnb;k++){M z=live.b[k]&mnloc[ax].b[k];while(z){if(still--<re)return;int j=__builtin_ctzll(z);z&=z-1;live.b[k]&=~(1ULL<<j);int x=negative[64*k+j];auto&v=A[x];M okmask=0,reqmask=0;bool yes=true;int co=0,sa=0;for(int u:v.x){co+=sval[u]==sg;sa+=sval[u]==-sg;for(int h:v.x)if(u<h&&pairs[u][h]>=Q[u][h])yes=false;}for(int h=0;h<t;h++){int shared=bit(v.m&A[id[h]].m);if(shared>2)yes=false;int left=h<6?needp[h]-Ps[h]:wantF[h]-degF[h];
 if(left>0&&shared<2&&el(x,id[h]))okmask|=1u<<h;if(left==top)reqmask|=1u<<h;}
 if(!yes||(reqmask&~okmask))continue;auto tg=target;Bit n2=live;for(int u:v.x)if(--tg[u]==0)for(int h=0;h<mnb;h++)n2.b[h]&=~mnloc[u].b[h];for(int u:v.x)for(int h:v.x)if(u<h)pairs[u][h]++;
 id[t]=x;K[t][t]=mo(gram(x,x)+3);oldOwn[t]=sa;int ds[12];for(int h=0;h<t;h++)ds[h]=gram(x,id[h]);
 for(M m=okmask;;m=(m-1)&okmask){if((m&reqmask)==reqmask){int g=bit(m>>6),need=bit(m&63)+co-4-sa;if(g<=need&&need<=remNE&&need-g<=top-1&&edges+g<=remNE){
  EA[t]=m;for(int h=0;h<t;h++){int y=m>>h&1;K[h][t]=K[t][h]=mo(ds[h]-y);if(y)EA[h]|=1u<<t;if(h<6)Ps[h]+=y;else degF[h]+=y;}degF[t]=g;wantF[t]=need;
  if(joints(t+1)){Bas bb=b;if(gramadd(bb,t,v.h))neg(bb,t+1,n2,tg,Ps,edges+g);}
  for(int h=0;h<t;h++){int y=m>>h&1;EA[h]&=~(1u<<t);if(h<6)Ps[h]-=y;else degF[h]-=y;}EA[t]=0;}}
 if(!m)break;}
 for(int u:v.x)for(int h:v.x)if(u<h)pairs[u][h]--;
 }}}
void join(const Bas&b){int en=0;for(int i=0;i<36;i++)if(sval[i]==-sg)en+=use[i]-ddw[i]*sg;if(en<0||en>EE)return;remNE=EE-en;Bit mm;for(int i=0;i<(int)negative.size();i++)mm.b[i/64]|=1ULL<<(i%64);array<int,36>target;for(int j=0;j<36;j++){
 target[j]=use[j]-ddw[j]*sg;if(target[j]<0||target[j]>6)return;if(!target[j])for(int u=0;u<mnb;u++)mm.b[u]&=~mnloc[j].b[u];}
 for(int i=0;i<36;i++)if(target[i]){int u=0;for(int k=0;k<mnb;k++)u+=bit(mm.b[k]&mnloc[i].b[k]);if(u<target[i])return;}join6++;
 int us[6]{};for(int h=0;h<6;h++){int z=0;for(int u:A[id[h]].x)z+=sval[u]==-sg;needp[h]=4+degF[h]+oldOwn[h]-z;if(needp[h]<0)return;}
 neg(b,6,mm,target,us,0);}
void dfs(Bas b,int t,Bit avail,int least){
 if(stopped)return;if(++nodes1[t]>cap0){stopped=true;return;}
 if(t==6){if(ownUsed!=EE)return;for(int j=0;j<36;j++)if(use[j]<lo[j])return;posgood++;join(b);if(posgood<=2){printf("WIT %d",t);for(int j=0;j<t;j++)printf(" %d",id[j]);puts("");fflush(stdout);}return;}
 int free=6-t,req=0,ax=-1,min0=200000;int tot=0,rr[36],na=0;M any=0;for(int v=0;v<36;v++)if(use[v]<lo[v]){int u=lo[v]-use[v];if(u>free)return;rr[na++]=v;tot+=u;any|=1ULL<<v;if(u==free)for(int g=0;g<nbw;g++)avail.b[g]&=site[v].b[g];}if(tot>6*free||cnt(avail)<free)return;
 if(t>=2){for(int i=0;i<na;i++)for(int j=0;j<i;j++){int u=rr[j],v=rr[i];if(lo[u]-use[u]+lo[v]-use[v]>free+Q[u][v]-pairs[u][v])return;}
 if(t>=3){int need=tot-6*(free-1);if(need>=2){for(int k=0;k<nbw;k++){M zz=avail.b[k];while(zz){int j=__builtin_ctzll(zz);zz&=zz-1;if(bit(A[pool[k*64+j]].m&any)<need)avail.b[k]&=~(1ULL<<j);}}if(cnt(avail)<free)return;}}}
 for(int j=0;j<36;j++)if(use[j]<lo[j]){int need=lo[j]-use[j];if(need>free)return;int n=0;for(int g=0;g<nbw;g++)n+=bit(avail.b[g]&site[j].b[g]);if(n<need)return;if(n-need<min0){min0=n-need;req=need;ax=j;}}
 int deficit=0;for(int j=0;j<36;j++)if(sval[j]==-sg)deficit+=lo[j]-use[j];if(deficit>6*free)return;
 Bit live=avail;int still=min0+req;for(int k=0;k<nbw;k++){M zz=live.b[k]&(ax<0?~0ULL:site[ax].b[k]);while(zz){if(ax>=0&&still--<req)return;int l=__builtin_ctzll(zz);zz&=zz-1;int a=k*64+l;int x=pool[a];live.b[k]&=~(1ULL<<l);auto &v=A[x];id[t]=x;K[t][t]=mo(gram(x,x)+3);for(int h=0;h<t;h++)K[t][h]=K[h][t]=gram(x,id[h]);int baseCurr[6],own=0,opp=0;for(int h=0;h<t;h++)baseCurr[h]=K[t][h];for(int u:v.x){own+=sval[u]==sg;opp+=sval[u]==-sg;}
 if(ownUsed+own>EE||opp>4+EE)continue;
 bool ok=true;for(int u:v.x)for(int w:v.x)if(u<w&&pairs[u][w]>=Q[u][w])ok=false;if(!ok)continue;Bit next;for(int h=0;h<nbw;h++)next.b[h]=live.b[h]&~over[a].b[h];for(int u:v.x)if(++use[u]>=hi[u])for(int h=0;h<nbw;h++)next.b[h]&=~site[u].b[h];for(int u:v.x)for(int w:v.x)if(u<w)pairs[u][w]++;
 int ex=0;for(int u=0;u<36;u++)if(sval[u]==-sg)ex+=max(0,use[u]-lo[u]);if(ex<=EE){
 unsigned good=0;if(ownUsed+own<EE)for(int h=0;h<t;h++)if(el(x,id[h]))good|=1u<<h;
 for(unsigned m=good;;m=(m-1)&good){int g=bit(m);if(ownUsed+own+g<=EE){
 EA[t]=m;degF[t]=g;oldOwn[t]=own;for(int h=0;h<t;h++){int y=m>>h&1;if(y)EA[h]|=1u<<t;degF[h]+=y;K[t][h]=K[h][t]=mo(baseCurr[h]-y);}
 Bas bb=b;if(joints(t+1)&&gramadd(bb,t,v.h)){ownUsed+=own+g;dfs(bb,t+1,next,least);ownUsed-=own+g;}
 for(int h=0;h<t;h++){EA[h]&=~(1u<<t);degF[h]-=int(m>>h&1);}EA[t]=0;}
 if(!m||stopped)break;}}
 for(int u:v.x)use[u]--;for(int u:v.x)for(int w:v.x)if(u<w)pairs[u][w]--;if(stopped)return;
 }}
}
int main(int argc,char**argv){FILE*f=fopen(argv[1],"r");fscanf(f,"%d%d",&N,&dr);A.resize(N);for(auto&z:A){for(int&x:z.x){fscanf(f,"%d",&x);z.m|=1ULL<<x;}for(int&x:z.h)fscanf(f,"%d",&x);fscanf(f,"%d",&z.base);for(int&x:z.p)fscanf(f,"%d",&x);}for(auto&z:W)for(int&x:z)fscanf(f,"%d",&x);for(auto&z:Q)for(int&x:z)fscanf(f,"%d",&x);fclose(f);
 for(auto&z:A){for(int i=0;i<36;i++){int p=2-int(z.m>>i&1);for(int j:z.x)p-=W[i][j];assert(p>=0&&p<=2);if(p>0)z.one|=1ULL<<i;if(p>1)z.two|=1ULL<<i;}}

int dh[36],nv,nn;FILE*p=fopen(argv[2],"r");fscanf(p,"%d%d",&nv,&nn);assert(nv==N);for(int&z:dh)fscanf(p,"%d",&z);for(int&z:sval)fscanf(p,"%d",&z);vector<int>val(N);for(int&z:val)fscanf(p,"%d",&z);cap0=atoll(argv[3]);if(cap0==0)cap0=LLONG_MAX;sg=atoi(argv[4]);EE=atoi(argv[5]);assert(EE>=0&&EE<=3);for(int u=0;u<36;u++)ddw[u]=dh[u];for(int u=0;u<36;u++){lo[u]=max(0,dh[u]*sg);hi[u]=(sval[u]==sg?EE:sval[u]==-sg?lo[u]+EE:6);}
 for(int i=0;i<N;i++)if(val[i]==sg){bool yh=true;for(int u:A[i].x)if(!hi[u])yh=false;if(yh)pool.push_back(i);}for(int i=0;i<N;i++)if(val[i]==-sg){bool ok=true;for(int u:A[i].x)if(EE==0&&sval[u]==-sg)ok=false;if(ok){int k=negative.size();negative.push_back(i);for(int u:A[i].x)mnloc[u].b[k/64]|=1ULL<<(k%64);}}mnb=(negative.size()+63)/64;assert(mnb<=NM);
 nbw=(pool.size()+63)/64;assert(nbw<=NM);Bit all;for(int k=0;k<(int)pool.size();k++){int x=pool[k];all.b[k/64]|=1ULL<<(k%64);for(int u:A[x].x)site[u].b[k/64]|=1ULL<<(k%64);for(int l=0;l<(int)pool.size();l++)if(pairrank(x,pool[l]))over[k].b[l/64]|=1ULL<<(l%64);}
 Bas base{};dfs(base,0,all,0);printf("END sign=%d pool=%zu stopped=%d pass=%lld join6=%lld joined=%lld cross=%lld nodes=",sg,pool.size(),stopped,posgood,join6,joinReal,joinRank);for(auto q:nodes1)printf(" %lld",q);puts("");}
