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
int v36[36],mcat[3][8]={{0,1,3,1,0,1,1,0},{0,1,2,1,0,1,2,0},{0,1,3,1,0,1,1,0}},extra[]={13,23,25};unsigned char gate610[1000][1000];int wordN[1000],idxN[10000],np;int cat1[1000][3],choosep[7];long long depth610[8],full610;
vector<int> sites610[60];long long limit610=LLONG_MAX;int loChunk=0,hiChunk=INT_MAX;unsigned char banned[10000];long long abanchor;
void typerec(int t,const vector<int>&opts,Bas bas){
 depth610[t]++;if(t==7){full610++;if(full610%100000==0){cerr<<"FULL "<<full610<<" posGraphs="<<posgraph<<" ends="<<joinReal<<endl;}
 array<int,36> tar;int delta=0;for(int a=0;a<36;a++){tar[a]=use[a]-ddw[a];if(tar[a]<0||tar[a]>7)return;delta+=sval[a]*(use[a]+tar[a]);}
 if(delta%2)return;int e=0;for(int i=0;i<7;i++)e+=bit(EA[i]);e/=2;remNE=e+delta/2;if(remNE<0||remNE>21)return;
 Bit mm;for(int i=0;i<(int)negative.size();i++)mm.b[i/64]|=1ULL<<(i%64);for(int a=0;a<36;a++){if(!tar[a])for(int b=0;b<mnb;b++)mm.b[b]&=~mnloc[a].b[b];if(tar[a]==7)for(int b=0;b<mnb;b++)mm.b[b]&=mnloc[a].b[b];}
 for(int a=0;a<36;a++){int cn=0;for(int b=0;b<mnb;b++)cn+=bit(mm.b[b]&mnloc[a].b[b]);if(cn<tar[a])return;
 for(int b=a+1;b<36;b++)if(tar[a]+tar[b]>7+Q[a][b]-pairs[a][b])return;}
 for(int i=0;i<7;i++){int x=id[i];degF[i]=bit(EA[i]);needp[i]=v36[0];int delta=4;for(int a:A[x].x)delta+=sval[a];needp[i]=degF[i]+delta;
 for(int a=0;a<36;a++){int cap=int(A[x].one>>a&1)+int(A[x].two>>a&1);for(unsigned z=EA[i];z;z&=z-1)cap-=int(A[id[__builtin_ctz(z)]].m>>a&1);if(cap<0||needp[i]+tar[a]>7+cap)return;}}
 posgraph++;int ps[7]{};neg(bas,7,mm,tar,ps,0);return;}
 int best=INT_MAX,need=0,anchor=-1;vector<int> block,bestO;vector<int> usable;int countB[60]{};
 int qNeed[60]{};for(int a=0;a<36;a++)qNeed[a]=max(0,ddw[a]-use[a]);for(int u=0;u<3;u++)for(int s=0;s<8;s++)qNeed[36+8*u+s]=mcat[u][s];
 int total=accumulate(qNeed,qNeed+36,0);if(total>6*(7-t))return;
 for(int v:opts){int x=wordN[v];if(!mcat[0][cat1[v][0]]||!mcat[1][cat1[v][1]]||!mcat[2][cat1[v][2]])continue;bool ok=true;for(int a:A[x].x)for(int b:A[x].x)if(a<b&&pairs[a][b]>=Q[a][b])ok=false;
 if(!ok)continue;int covers=0;for(int a:A[x].x)covers+=qNeed[a]>0;if(covers<total-6*(6-t))continue;
 usable.push_back(v);for(int a:A[x].x)countB[a]++;for(int j=0;j<3;j++)countB[36+8*j+cat1[v][j]]++;
 }
 for(int a=0;a<60;a++)if(qNeed[a]){int score=countB[a]-qNeed[a];if(score<0)return;if(score<best){best=score;anchor=a;need=qNeed[a];}}
 if(!t){anchor=36+3;need=1;}  // unique positive meeting both 1 and 5
 for(int v:usable)if(anchor<36?bool(A[wordN[v]].m>>anchor&1):cat1[v][(anchor-36)/8]==(anchor-36)%8)block.push_back(v);vector<char> past(np);
 for(int iii=0;iii<=(int)block.size()-need;iii++){int v=block[iii],x=wordN[v];past[v]=1;if(!t&&(abanchor++<loChunk||abanchor>hiChunk))continue;
 vector<int> next;for(int u:usable)if(!past[u]&&gate610[v][u])next.push_back(u);if((int)next.size()<6-t)continue;
 int possible=0,must=0,sgnd=4;for(int a:A[x].x)sgnd+=sval[a];for(int i=0;i<t;i++){int m=gate610[v][choosep[i]];assert(m);if(m&2)possible|=1<<i;if(!(m&1))must|=1<<i;}
 long long anchorBefore=full610,anchCross=posgraph;choosep[t]=v;id[t]=x;for(int j=0;j<3;j++)mcat[j][cat1[v][j]]--;for(int a:A[x].x){use[a]++;for(int b:A[x].x)if(a<b)pairs[a][b]++;}
 for(int h=possible;;h=(h-1)&possible){bool ok=(h&must)==must&&sgnd+bit(h)<=7&&sgnd+2*bit(h)<=8;
 if(ok){EA[t]=h;for(int i=0;i<t;i++)if(h>>i&1)EA[i]|=1<<t;
 int sumd[7]{};for(int i=0;i<=t&&ok;i++){int d=4+bit(EA[i]);for(int a:A[id[i]].x)d+=sval[a];if(d>7||d+bit(EA[i])>8){ok=false;break;}sumd[i]=max(d,0);
 for(int j=0;j<i;j++){int c=2-int(EA[i]>>j&1)-bit(A[id[i]].m&A[id[j]].m)-bit(EA[i]&EA[j]);if(c<0||sumd[i]+sumd[j]>7+c){ok=false;break;}}}
 if(ok){for(int j=0;j<t;j++)K[t][j]=K[j][t]=mo(gram(x,id[j])-int(h>>j&1));K[t][t]=mo(gram(x,x)+3);Bas nb=bas;if(gramadd(nb,t,A[x].h))typerec(t+1,next,nb);}
 for(int i=0;i<t;i++)if(h>>i&1)EA[i]^=1<<t;EA[t]=0;}
 if(!h)break;}
 for(int a:A[x].x){use[a]--;for(int b:A[x].x)if(a<b)pairs[a][b]--;}for(int j=0;j<3;j++)mcat[j][cat1[v][j]]++;if(!t){cerr<<"ANCHOR "<<abanchor-1<<" id="<<x<<" posgraph="<<full610-anchorBefore<<" entered="<<posgraph-anchCross<<" fullpair="<<joinRank<<" physical="<<joinReal<<endl;}}
}
void start610(const vector<int>&val,char**av,int ac){
 ifstream cuts(av[3]);assert(cuts);if(ac>6){loChunk=atoi(av[5]);hiChunk=atoi(av[6]);}
 string dfile=av[2];if(ac>7){ifstream dd(av[7]);int b;assert(dd);while(dd>>b)banned[b]=1;}
 vector<int> opts;fill(idxN,idxN+10000,-1);
 for(int x=0;x<N;x++)if(val[x]==1&&!banned[x]){int d=4;for(int a:A[x].x)d+=sval[a];if(d>7||d< -6)continue;bool yes=1;for(int j=0;j<3;j++){
 int m=(A[x].m>>1&1)|((A[x].m>>5&1)<<1)|((A[x].m>>extra[j]&1)<<2);cat1[np][j]=m;if(!mcat[j][m])yes=0;}
 if(yes){idxN[x]=np;wordN[np]=x;opts.push_back(np++);}}
 for(int i=0;i<np;i++)for(int j=0;j<i;j++){int x=wordN[i],y=wordN[j];bool ok=bit(A[x].m&A[y].m)<=2;for(int a:A[x].x)for(int b:A[x].x)if(a<b&&(A[y].m>>a&1)&&(A[y].m>>b&1)&&Q[a][b]<2)ok=false;int z=ok?1+2*el(x,y):0;gate610[i][j]=gate610[j][i]=z;}
 int a,b,e,s,t,v;U_INT_UNUSED:
 unsigned long long w;while(cuts>>a>>b>>e>>s>>t>>v>>w){int i=idxN[a],j=idxN[b];if(i<0||j<0)continue;gate610[i][j]&=~(1u<<e);gate610[j][i]=gate610[i][j];}
 Bas base{};typerec(0,opts,base);cerr<<"TYPED options "<<np<<" anchors "<<abanchor<<" nodes";for(auto v:depth610)cerr<<" "<<v;cerr<<" post "<<posgraph<<" terminal "<<joinRank<<" "<<joinReal<<endl;}

int main(int argc,char**argv){FILE*f=fopen(argv[1],"r");fscanf(f,"%d%d",&N,&dr);A.resize(N);for(auto&z:A){for(int&x:z.x){fscanf(f,"%d",&x);z.m|=1ULL<<x;}for(int&x:z.h)fscanf(f,"%d",&x);fscanf(f,"%d",&z.base);for(int&x:z.p)fscanf(f,"%d",&x);}for(auto&z:W)for(int&x:z)fscanf(f,"%d",&x);for(auto&z:Q)for(int&x:z)fscanf(f,"%d",&x);fclose(f);
 for(auto&z:A){for(int i=0;i<36;i++){int p=2-int(z.m>>i&1);for(int j:z.x)p-=W[i][j];assert(p>=0&&p<=2);if(p>0)z.one|=1ULL<<i;if(p>1)z.two|=1ULL<<i;}}

int dh[36],nv,nn;FILE*p=fopen(argv[2],"r");fscanf(p,"%d%d",&nv,&nn);assert(nv==N);for(int&z:dh)fscanf(p,"%d",&z);for(int&z:sval)fscanf(p,"%d",&z);vector<int>val(N);for(int&z:val)fscanf(p,"%d",&z);sg=atoi(argv[4]);assert(sg==1||sg==-1);for(int a=0;a<36;a++)ddw[a]=dh[a];
 for(int i=0;i<N;i++)if(val[i]==-sg){auto &w=A[i];int delta=4;for(int a:w.x)delta-=sg*sval[a];if(delta< -(KS0-1)||delta>KS0)continue;int k=negative.size();negative.push_back(i);assert(k<NM*64);for(int u:A[i].x)mnloc[u].b[k/64]|=1ULL<<(k%64);}mnb=(negative.size()+63)/64;
 start610(val,argv,argc);}
