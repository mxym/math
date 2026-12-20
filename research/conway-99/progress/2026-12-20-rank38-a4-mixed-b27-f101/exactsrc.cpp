#include <bits/stdc++.h>
using namespace std;constexpr int KS0=SIDE, NN0=2*SIDE;static_assert(SIDE>=4&&SIDE<=8);using M=uint64_t;using V=array<int,4>;int N,dr,W[36][36],Q[36][36],iv[]={0,1,4,5,2,3,6};struct Opt{array<int,6>x;V h;int base;array<int,36>p;M m=0,one=0,two=0;};vector<Opt>A;int mo(int x){return(x%7+7)%7;}int bit(M x){return __builtin_popcountll(x);}int gram(int i,int j){int s=A[i].base;for(int a:A[j].x)s+=A[i].p[a];return s%7;}bool el(int i,int j){return i!=j&&bit(A[i].m&A[j].m)<=1&&!(A[i].m&~A[j].one)&&!(A[j].m&~A[i].one);}
struct Bas{array<V,4>H{};array<array<int,NN0>,4>C{};array<array<int,NN0>,NN0>Z{};int nr=0;};int K[NN0][NN0],id[NN0],adj[NN0],center,maxfree;long long budget,nodes,complete=0,success=0;bool gaveup;
bool gramadd(Bas&b,int t,V h){
 array<int,NN0>v{};v[t]=1;for(int i=0;i<4;i++){int z=h[i];if(!z)continue;if(!b.H[i][i]){int s=iv[z];for(int j=i;j<4;j++)b.H[i][j]=h[j]*s%7;for(int j=0;j<=t;j++)b.C[i][j]=v[j]*s%7;return true;}for(int j=i;j<4;j++)h[j]=(49+h[j]-z*b.H[i][j])%7;for(int j=0;j<=t;j++)v[j]=(49+v[j]-z*b.C[i][j])%7;}
 int r[NN0];for(int i=0;i<=t;i++){int s=0;for(int j=0;j<=t;j++)s+=K[i][j]*v[j];r[i]=s%7;}
 for(int a=-1;a<b.nr;a++){int s=0;auto&u=a<0?v:b.Z[a];for(int i=0;i<=t;i++)s+=u[i]*r[i];if(s%7)return false;}b.Z[b.nr++]=v;return true;
}
int ddw[36];int sg;int lo[36],hi[36],use[36],pairs[36][36],sval[36];vector<int>pool;long long nodes1[7],posgood=0;long long cap0;bool stopped=false;const int NM=32;int nbw;struct Bit{array<M,NM>b{};};Bit site[36],over[1900];int cnt(const Bit&a){int s=0;for(int z=0;z<nbw;z++)s+=bit(a.b[z]);return s;}
inline int pairrank(int u,int v){return max(0,bit(A[u].m&A[v].m)-2);}

Bit mnloc[36];int mnb;vector<int>negative;long long join6=0,joinReal=0,joinRank=0;int needp[KS0],needn[KS0];

long long tested=0,basegood=0,posgraph=0;int EE=0, ownUsed=0, remNE,degF[NN0],wantF[NN0],oldOwn[NN0];unsigned EA[NN0];
bool joints(int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(bit(A[id[i]].m&A[id[j]].m)+bit(EA[i]&EA[j])+int(EA[i]>>j&1)>2)return false;return true;}
void neg(const Bas&b,int t,Bit avail,array<int,36> target,int Ps[KS0],int edges){
 if(t==NN0){joinRank++;if(edges!=remNE)return;for(int k=0;k<KS0;k++)if(Ps[k]!=needp[k]||degF[k+KS0]!=wantF[k+KS0])return;
 for(int i=0;i<NN0;i++)for(int a=0;a<36;a++){int c=int(A[id[i]].m>>a&1);for(int v:A[id[i]].x)c+=W[a][v];for(int h=0;h<NN0;h++)if((EA[i]>>h&1)&&(A[id[h]].m>>a&1))c++;if(c>2)return;}
 joinReal++;if(joinReal<=3){printf("LIVE");for(int i=0;i<NN0;i++)printf(" %d",id[i]);for(int i=0;i<NN0;i++)printf(" %u",EA[i]);puts("");fflush(stdout);}return;}
 int top=NN0-t;Bit live=avail;int ax=-1,min0=99999,re=0;for(int j=0;j<36;j++)if(target[j]){
 if(target[j]>top)return;if(target[j]==top)for(int k=0;k<mnb;k++)live.b[k]&=mnloc[j].b[k];}
 for(int j=0;j<36;j++)if(target[j]){int ct=0;for(int k=0;k<mnb;k++)ct+=bit(live.b[k]&mnloc[j].b[k]);if(ct<target[j])return;if(ct-target[j]<min0){min0=ct-target[j];ax=j;re=target[j];}}
 if(ax<0)return;int still=min0+re;for(int k=0;k<mnb;k++){M z=live.b[k]&mnloc[ax].b[k];while(z){if(still--<re)return;int j=__builtin_ctzll(z);z&=z-1;live.b[k]&=~(1ULL<<j);int x=negative[64*k+j];auto&v=A[x];M okmask=0,reqmask=0;bool yes=true;int co=0,sa=0;for(int u:v.x){co+=sg*sval[u];for(int h:v.x)if(u<h&&pairs[u][h]>=Q[u][h])yes=false;}for(int h=0;h<t;h++){int shared=bit(v.m&A[id[h]].m);if(shared>2)yes=false;int left=h<KS0?needp[h]-Ps[h]:wantF[h]-degF[h];
 if(left>0&&shared<2&&el(x,id[h]))okmask|=1u<<h;if(left==top)reqmask|=1u<<h;}
 if(!yes||(reqmask&~okmask))continue;auto tg=target;Bit n2=live;for(int u:v.x)if(--tg[u]==0)for(int h=0;h<mnb;h++)n2.b[h]&=~mnloc[u].b[h];for(int u:v.x)for(int h:v.x)if(u<h)pairs[u][h]++;
 id[t]=x;K[t][t]=mo(gram(x,x)+3);oldOwn[t]=sa;int ds[NN0];for(int h=0;h<t;h++)ds[h]=gram(x,id[h]);
 for(M m=okmask;;m=(m-1)&okmask){if((m&reqmask)==reqmask){int g=bit(m>>KS0),need=bit(m&((1u<<KS0)-1))+co-4-sa;if(g<=need&&need<=KS0-1&&need+bit(m&((1u<<KS0)-1))<=8&&need<=remNE&&need-g<=top-1&&edges+g<=remNE){
  EA[t]=m;for(int h=0;h<t;h++){int y=m>>h&1;K[h][t]=K[t][h]=mo(ds[h]-y);if(y)EA[h]|=1u<<t;if(h<KS0)Ps[h]+=y;else degF[h]+=y;}degF[t]=g;wantF[t]=need;
  if(joints(t+1)){Bas bb=b;if(gramadd(bb,t,v.h))neg(bb,t+1,n2,tg,Ps,edges+g);}
  for(int h=0;h<t;h++){int y=m>>h&1;EA[h]&=~(1u<<t);if(h<KS0)Ps[h]-=y;else degF[h]-=y;}EA[t]=0;}}
 if(!m)break;}
 for(int u:v.x)for(int h:v.x)if(u<h)pairs[u][h]--;
 }}}
void process(){
 ++tested;array<int,36> tar{};memset(use,0,sizeof use);memset(pairs,0,sizeof pairs);
 for(int i=0;i<KS0;i++)for(int a:A[id[i]].x){use[a]++;for(int b:A[id[i]].x)if(a<b)pairs[a][b]++;}
 Bit mm;for(int i=0;i<(int)negative.size();i++)mm.b[i/64]|=1ULL<<(i%64);int delta=0;
 for(int a=0;a<36;a++){tar[a]=use[a]-sg*ddw[a];if(tar[a]<0||tar[a]>KS0)return;delta+=sg*sval[a]*(use[a]+tar[a]);if(!tar[a])for(int b=0;b<mnb;b++)mm.b[b]&=~mnloc[a].b[b];if(tar[a]==KS0)for(int b=0;b<mnb;b++)mm.b[b]&=mnloc[a].b[b];}
 if(delta%2)return;delta/=2;
 for(int a=0;a<36;a++){int ct=0;for(int b=0;b<mnb;b++)ct+=bit(mm.b[b]&mnloc[a].b[b]);if(ct<tar[a])return;for(int b=a+1;b<36;b++)if(tar[a]+tar[b]>KS0+Q[a][b]-pairs[a][b])return;}basegood++;
 int off[KS0],bc[KS0][36],gb[KS0][KS0],share[KS0][KS0];vector<pair<int,int>>edges;
 for(int i=0;i<KS0;i++){off[i]=4;for(int a:A[id[i]].x)off[i]+=sg*sval[a];for(int a=0;a<36;a++){bc[i][a]=2-int(A[id[i]].m>>a&1);for(int b:A[id[i]].x)bc[i][a]-=W[a][b];}
 for(int h=0;h<=i;h++){gb[h][i]=gb[i][h]=mo(gram(id[i],id[h])+3*int(i==h));if(h<i){share[h][i]=share[i][h]=bit(A[id[i]].m&A[id[h]].m);if(el(id[i],id[h]))edges.emplace_back(i,h);}}}
 // Compute one current basis for the entire first shore, including possible rank below four.
 int piv[4]{},src[4]{},at[KS0]{},R[4][4]{},T[4][4]{},C[KS0][4]{},rk=0;vector<int>others;
 for(int i=0;i<KS0;i++){int w[4],y[4]{};copy(A[id[i]].h.begin(),A[id[i]].h.end(),w);for(int l=0;l<4;l++)if(piv[l]&&w[l]){int v=w[l];for(int m=l;m<4;m++)w[m]=mo(w[m]-v*R[l][m]);for(int m=0;m<4;m++)y[m]=mo(y[m]-v*T[l][m]);}int l=0;while(l<4&&!w[l])l++;
 if(l==4){others.push_back(i);continue;}int inv=iv[w[l]];piv[l]=1;src[rk]=i;at[i]=1;for(int m=l;m<4;m++)R[l][m]=w[m]*inv%7;for(int m=0;m<4;m++)T[l][m]=y[m]*inv%7;T[l][rk++]=inv;}
 for(int i=0;i<KS0;i++){int w[4];copy(A[id[i]].h.begin(),A[id[i]].h.end(),w);for(int l=0;l<4;l++){int v=w[l];if(!v)continue;assert(piv[l]);for(int m=l;m<4;m++)w[m]=mo(w[m]-v*R[l][m]);for(int m=0;m<rk;m++)C[i][m]=mo(C[i][m]+v*T[l][m]);}}
 vector<pair<int,int>>be;for(int a=0;a<rk;a++)for(int h=0;h<a;h++)if(el(id[src[a]],id[src[h]]))be.emplace_back(src[a],src[h]);int avail[KS0]{};
 for(int i=0;i<KS0;i++)for(int a=0;a<rk;a++)if(el(id[i],id[src[a]]))avail[i]|=1<<a;
 struct Opt0{unsigned mask;array<int,4> D{};};vector<Opt0>bank[KS0];array<int,4> dval[KS0];vector<int> ord;
 for(unsigned m=0;m<(1u<<be.size());m++){fill(EA,EA+NN0,0);for(unsigned z=m;z;z&=z-1){auto[i,j]=be[__builtin_ctz(z)];EA[i]|=1u<<j;EA[j]|=1u<<i;}
 int BB[4][4]{};for(int a=0;a<rk;a++)for(int h=0;h<rk;h++)BB[a][h]=mo(gb[src[a]][src[h]]-int(EA[src[a]]>>src[h]&1));
 bool ok=true;for(int i:others){auto&list=bank[i];list.clear();int dg=gb[i][i];for(int a=0;a<rk;a++)for(int h=0;h<rk;h++)dg+=C[i][a]*BB[a][h]*C[i][h];for(int h=avail[i];;h=(h-1)&avail[i]){int v=dg;Opt0 x{};for(int a=0;a<rk;a++){int e=h>>a&1;x.mask|=unsigned(e)<<src[a];x.D[a]=mo(gb[i][src[a]]-e);v-=2*C[i][a]*x.D[a];}if(!mo(v))list.push_back(x);if(!h)break;}if(list.empty()){ok=false;break;}}
 if(!ok)continue;ord=others;sort(ord.begin(),ord.end(),[&](int i,int j){return bank[i].size()<bank[j].size();});
 auto rec=[&](auto&&self,int i0)->void{if(i0==int(ord.size())){int e=0;for(int i=0;i<KS0;i++)e+=bit(EA[i]);e/=2;remNE=e+delta;if(remNE<0||remNE>KS0*(KS0-1)/2)return;
 for(int i=0;i<KS0;i++){degF[i]=bit(EA[i]);int r=needp[i]=degF[i]+off[i];if(r<0||r>KS0||r+degF[i]>8)return;
 for(int h=0;h<i;h++){int cap=2-int(EA[i]>>h&1)-share[i][h]-bit(EA[i]&EA[h]);if(cap<0||r+needp[h]>KS0+cap)return;}
 for(int a=0;a<36;a++){int cap=bc[i][a];for(unsigned z=EA[i];z;z&=z-1)cap-=int(A[id[__builtin_ctz(z)]].m>>a&1);if(cap<0||r+tar[a]>KS0+cap)return;}}
 Bas b{};for(int i=0;i<KS0;i++){for(int h=0;h<=i;h++)K[i][h]=K[h][i]=mo(gb[i][h]-int(EA[i]>>h&1));bool chk=gramadd(b,i,A[id[i]].h);assert(chk);}
 posgraph++;int ps[KS0]{};neg(b,KS0,mm,tar,ps,0);return;}
 int i=ord[i0];for(auto&x:bank[i]){unsigned row=x.mask;bool yes=true;for(int j0=0;j0<i0;j0++){int j=ord[j0],v=gb[i][j];for(int a=0;a<rk;a++){v-=C[i][a]*dval[j][a]+C[j][a]*x.D[a];for(int h=0;h<rk;h++)v+=C[i][a]*BB[a][h]*C[j][h];}int e=mo(v);if(e>1||(e&&!el(id[i],id[j]))){yes=false;break;}row|=unsigned(e)<<j;}
 if(!yes||bit(row)+off[i]>KS0||2*bit(row)+off[i]>8)continue;bool gd=true;for(unsigned z=row;z;z&=z-1){int j=__builtin_ctz(z);int d=bit(EA[j])+1;if(d+off[j]>KS0||2*d+off[j]>8)gd=false;}if(!gd)continue;EA[i]=row;for(unsigned z=row;z;z&=z-1)EA[__builtin_ctz(z)]|=1u<<i;dval[i]=x.D;self(self,i0+1);for(unsigned z=row;z;z&=z-1)EA[__builtin_ctz(z)]&=~(1u<<i);EA[i]=0;}}
 ;rec(rec,0);}

}
struct Exact{array<M,20>b{};int num=0,remain=0,sz=0;};
vector<Exact> ex;int nw;long long sexnodes[9]; long long maxcount=LLONG_MAX;vector<int>sourceX;
using MM=array<M,20>;MM eban[1250];int eidx[12000];
int ecnt(const MM&b){int cnt=0;for(int j=0;j<nw;j++)cnt+=bit(b[j]);return cnt;}
void sex(int t,MM avail){if(tested>=maxcount)return;sexnodes[t]++;int left=KS0-t;
 if(!left){for(auto &r:ex)if(r.remain)return;process();return;}
 for(auto&r:ex){if(r.remain<0||r.remain>left)return;if(!r.remain)for(int k=0;k<nw;k++)avail[k]&=~r.b[k];if(r.remain==left)for(int k=0;k<nw;k++)avail[k]&=r.b[k];}
 int is=ecnt(avail);if(is<left)return;int best=is-left,idx=-1,need=left;
 for(int a=0;a<(int)ex.size();a++){auto&r=ex[a];if(!r.remain)continue;int ct=0;for(int k=0;k<nw;k++)ct+=bit(r.b[k]&avail[k]);if(ct<r.remain)return;if(ct-r.remain<best){best=ct-r.remain;idx=a;need=r.remain;}}
 int z=best+need;for(int k=0;k<nw;k++)for(M w=avail[k]&(idx<0?~0ull:ex[idx].b[k]);w;w&=w-1){if(z--<need)return;int m=__builtin_ctzll(w),j=64*k+m;id[t]=sourceX[j];avail[k]&=~(1ull<<m);MM ns=avail;
 for(int a=0;a<nw;a++)ns[a]&=~eban[j][a];for(auto&r:ex)r.remain-=r.b[k]>>m&1;sex(t+1,ns);for(auto&r:ex)r.remain+=r.b[k]>>m&1;}
}
void xstart(vector<int>&val,char**av,int ac){ifstream cut(av[3]);string defs=av[5];ifstream tf(defs);assert(tf);ifstream dead(defs+".dead");assert(dead);set<int>bads;int z;while(dead>>z)bads.insert(z);
 MM all{};fill(eidx,eidx+12000,-1);for(int i=0;i<N;i++)if(val[i]==1&&!bads.count(i)){int of=4;for(int a:A[i].x)of+=sval[a];if(of>KS0||of<1-KS0)continue;
 int j=sourceX.size();assert(j<1250);sourceX.push_back(i);eidx[i]=j;all[j/64]|=1ull<<(j%64);}
 nw=(sourceX.size()+63)/64;int a,b,c,npro;map<MM,int> eq;
 while(tf>>a>>b>>c>>npro){int l[8],h[8];for(int&k:l)tf>>k;for(int&k:h)tf>>k;
 for(int ka=1;ka<=7;ka++)for(int pat=0;pat<8;pat++)if((pat&ka)==pat){
 int low=0,high=0,low2=0,high2=0;for(int m=0;m<8;m++)if((m&ka)==pat){low+=l[m];high+=h[m];}else{low2+=l[m];high2+=h[m];}
 low=max(low,KS0-high2);high=min(high,KS0-low2);if(low!=high||!low||low==KS0)continue;
 MM v{};for(int i=0;i<(int)sourceX.size();i++){M word=A[sourceX[i]].m;int m=(word>>a&1)|((word>>b&1)<<1)|((word>>c&1)<<2);if((m&ka)==pat)v[i/64]|=1ull<<(i%64);}
 int cnt=ecnt(v);if(cnt>(int)sourceX.size()/2){low=KS0-low;for(int u=0;u<nw;u++)v[u]^=all[u];}if(!low||low==KS0)continue;
 if(eq.count(v))assert(eq[v]==low);else eq[v]=low;}}
 for(auto&kv:eq){Exact v;v.b=kv.first;v.sz=ecnt(v.b);v.remain=v.num=kv.second;ex.push_back(v);}
 sort(ex.begin(),ex.end(),[](auto&a,auto&b){return (a.sz-a.num)*b.num<(b.sz-b.num)*a.num;});
 int cap=atoi(av[6]);if(cap&&int(ex.size())>cap)ex.resize(cap);cerr<<"exact bank="<<eq.size()<<" used="<<ex.size()<<" options="<<sourceX.size()<<" first="<<ex[0].sz<<"/"<<ex[0].num<<endl;
 int n=sourceX.size();vector<vector<unsigned char>> gate(n,vector<unsigned char>(n,0));for(int i=0;i<n;i++)for(int j=0;j<i;j++){int x=sourceX[i],y=sourceX[j];bool ok=bit(A[x].m&A[y].m)<=2;for(int a:A[x].x)for(int b:A[x].x)if(a<b&&(A[y].m>>a&1)&&(A[y].m>>b&1)&&Q[a][b]<2)ok=false;gate[i][j]=ok?1+2*el(x,y):0;}
 int e,s,t,v;M m;while(cut>>a>>b>>e>>s>>t>>v>>m){int i=eidx[a],j=eidx[b];if(i<0||j<0)continue;gate[max(i,j)][min(i,j)]&=~(1<<e);}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(!gate[i][j]){eban[i][j/64]|=1ULL<<(j%64);eban[j][i/64]|=1ULL<<(i%64);}
 if(ac>7)maxcount=atoll(av[7]);sex(0,all);cerr<<"terms "<<tested<<" base "<<basegood<<" pos "<<posgraph<<" full "<<joinRank<<" phys "<<joinReal<<" nodes";for(int j=0;j<=KS0;j++)cerr<<" "<<sexnodes[j];cerr<<endl;}

int main(int argc,char**argv){FILE*f=fopen(argv[1],"r");fscanf(f,"%d%d",&N,&dr);A.resize(N);for(auto&z:A){for(int&x:z.x){fscanf(f,"%d",&x);z.m|=1ULL<<x;}for(int&x:z.h)fscanf(f,"%d",&x);fscanf(f,"%d",&z.base);for(int&x:z.p)fscanf(f,"%d",&x);}for(auto&z:W)for(int&x:z)fscanf(f,"%d",&x);for(auto&z:Q)for(int&x:z)fscanf(f,"%d",&x);fclose(f);
 for(auto&z:A){for(int i=0;i<36;i++){int p=2-int(z.m>>i&1);for(int j:z.x)p-=W[i][j];assert(p>=0&&p<=2);if(p>0)z.one|=1ULL<<i;if(p>1)z.two|=1ULL<<i;}}

int dh[36],nv,nn;FILE*p=fopen(argv[2],"r");fscanf(p,"%d%d",&nv,&nn);assert(nv==N);for(int&z:dh)fscanf(p,"%d",&z);for(int&z:sval)fscanf(p,"%d",&z);vector<int>val(N);for(int&z:val)fscanf(p,"%d",&z);sg=atoi(argv[4]);assert(sg==1||sg==-1);for(int a=0;a<36;a++)ddw[a]=dh[a];
 for(int i=0;i<N;i++)if(val[i]==-sg){auto &w=A[i];int delta=4;for(int a:w.x)delta-=sg*sval[a];if(delta< -(KS0-1)||delta>KS0)continue;int k=negative.size();negative.push_back(i);assert(k<NM*64);for(int u:A[i].x)mnloc[u].b[k/64]|=1ULL<<(k%64);}mnb=(negative.size()+63)/64;
 xstart(val,argv,argc);}
