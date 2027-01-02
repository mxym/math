// Zhang, Yongxian. Seven actual dimensions left by the labelled 99-vertex graph.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <set>
#include <vector>
#include <climits>
using namespace std;
bool robust=false;
using I=long long;using X=__int128;using V=vector<int>;const int N=37;const I D=1<<17,DD=D*D;
int pc(int x){return __builtin_popcount(x);} int lo(int x){return __builtin_ctz(x);}
int S[12],G[12][12],V0[N][N];long long H[N][N],W[N][N],B0[N];int M[2][12],oldf[25][12],key[78],E[2][12],S3[12][3],rk[12][13];vector<array<int,12>> mm;
int narrow128(X x){assert(x>=INT_MIN&&x<=INT_MAX);return int(x);}
I small(X x){assert(x>=LLONG_MIN&&x<=LLONG_MAX);return I(x);}
void genm(int a,array<int,12>m){if(!a){mm.push_back(m);return;}int u=lo(a);a^=1<<u;for(int v=u+1;v<12;v++)if(a>>v&1){bool ok=true;for(int s:S)if((s>>u&1)&&(s>>v&1))ok=false;if(ok){m[u]=v;m[v]=u;genm(a^(1<<v),m);}}}
void init(int d){FILE*q=fopen("input.txt","r"),*f=fopen("mats.txt","r");assert(q&&f);int idx;char st[100];for(int i=0;i<=d;i++)assert(fscanf(f,"%d%90s",&idx,st)==2);for(int s=0;s<=idx;s++)for(int&i:S)assert(fscanf(q,"%d",&i)==1);fclose(q);fclose(f);int j=0;for(int i=0;i<12;i++){G[i][i]=16;for(int k=0;k<i;k++)G[i][k]=G[k][i]=st[j++]-'0';for(int a=S[i],k=0;a;a&=a-1)S3[i][k++]=lo(a);for(int k=0;k<3;k++)rk[i][S3[i][k]]=1<<k;}
 j=0;for(int i=0;i<12;i++)for(int k=i+1;k<12;k++)key[j++]=1<<i|1<<k;for(int i=0;i<12;i++)key[j++]=1<<i|1<<12;assert(j==78);genm(4095,{});
 for(int i=0;i<12;i++)for(int h=0;h<12;h++){oldf[1+i][h]=-(S[h]>>i&1);oldf[13+i][h]=-oldf[1+i][h];}
}
bool exactnegsite(const long double*v,int n,const I *a,int stride){
 long double z=0;for(int i=0;i<n;i++)z=max(z,fabsl(v[i]));if(z==0||!isfinite(z))return false;
 I w[40];for(int i=0;i<n;i++)w[i]=llround(1e6L*v[i]/z);
 X s=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)s+=X(w[i])*w[j]*a[i*stride+j];return s<0;
}
bool neg(const I *a,int n,int stride){
 long double b[40][40]={},v[40][40]={};long double maxdiag=0;
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)b[i][j]=a[i*stride+j];v[i][i]=1;maxdiag=max(maxdiag,fabsl(b[i][i]));}
 for(int i=0;i<n;i++){
  if(b[i][i]<0&&exactnegsite(v[i],n,a,stride))return true;
  if(fabsl(b[i][i])<=maxdiag*1e-13L)continue;
  for(int j=i+1;j<n;j++){
   long double t=b[j][i]/b[i][i];
   for(int l=0;l<n;l++)v[j][l]-=t*v[i][l];
   for(int l=i+1;l<n;l++)b[j][l]-=t*b[i][l];
  }
 }return false;
}
int mklin(int ma,int mb){
 for(int j=0;j<12;j++)M[0][j]=mm[ma][j],M[1][j]=mm[mb][j];
 int adj[25][25]={};for(int j=0;j<12;j++)adj[1+j][13+j]=adj[13+j][1+j]=adj[1+j][1+M[0][j]]=adj[13+j][13+M[1][j]]=1;
 I Vmat[N][N];long double v[N][2*N]={};
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  if(i<25&&j<25)V0[i][j]=27*(i==j)-9*adj[i][j]+1;else if(i>=25&&j>=25)V0[i][j]=63*G[i-25][j-25];else V0[i][j]=63*oldf[min(i,j)][max(i,j)-25];
  Vmat[i][j]=V0[i][j];v[i][j]=Vmat[i][j];v[i][N+j]=(i==j);
 }
 if(neg(&Vmat[0][0],N,N))return 0;
 if(robust)for(int i=0;i<N;i++)v[i][i]+=1.L/512; // small regularization to propose a valid integer Gram bound on singular V.
 for(int i=0;i<N;i++){
  int z=i;for(int j=i+1;j<N;j++)if(fabsl(v[j][i])>fabsl(v[z][i]))z=j;
  if(fabsl(v[z][i])<1e-10L)return -1;
  if(z!=i)for(int k=0;k<2*N;k++)swap(v[i][k],v[z][k]);
  long double q=v[i][i];for(int k=0;k<2*N;k++)v[i][k]/=q;
  for(int j=0;j<N;j++)if(i!=j){q=v[j][i];for(int k=0;k<2*N;k++)v[j][k]-=q*v[i][k];}
 }
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){auto s=v[i][N+j]*D;if(fabsl(s)>1e9L)return -1;H[i][j]=llround(s);}
 // No use of an approximate inverse in a rejection: W = D(H+H^T) - H V H^T.
 I T[N][N]={};for(int i=0;i<N;i++)for(int j=0;j<N;j++){X s=0;for(int k=0;k<N;k++)s+=X(H[i][k])*Vmat[k][j];T[i][j]=small(s);}
 for(int i=0;i<N;i++){B0[i]=0;for(int j=0;j<N;j++){X s=X(D)*(H[i][j]+H[j][i]);for(int k=0;k<N;k++)s-=X(T[i][k])*H[j][k];W[i][j]=small(s);if(j<25)B0[i]=small(X(B0[i])+s);}}
 return 1;
}
struct C{int key[2],own[2],ix[8],val[8],nn;I U[N],base,diag;};
vector<C>cs;V col[2][12];
I dot(const C&a,const C&b){
 X z=a.base;for(int i=0;i<b.nn;i++)z+=X(a.U[b.ix[i]])*b.val[i];return small(z);
}
int only=-1;
void mkcol(){
 cs.clear();for(auto&ss:col)for(auto&b:ss)b.clear();
 for(int ka=0;ka<78;ka++)for(int kb=0;kb<78;kb++){
  int kk[]={key[ka],key[kb]};if((kk[0]^kk[1])>>12)continue;bool good=true;
  for(int t=0;t<2;t++){int i=lo(kk[t]);if(kk[t]>>M[t][i]&1)good=false;}if(!good)continue;
  if(robust)for(int z=kk[0]&4095;z;z&=z-1){int i=lo(z),j=M[0][i];if(M[1][i]==j&&(kk[1]>>j&1))good=false;}if(!good)continue;
  int owner[2]={};for(int j=0;j<12;j++)for(int t=0;t<2;t++)if((kk[t]&S[j])&&!(kk[1-t]&S[j]))owner[t]|=1<<j;
  if(only>=0&&!((owner[0]|owner[1])>>only&1))continue;
  C base{};base.key[0]=kk[0];base.key[1]=kk[1];
  if(kk[0]>>12){base.ix[base.nn]=0;base.val[base.nn++]=-9;}
  for(int t=0;t<2;t++)for(int v=kk[t]&4095;v;v&=v-1){base.ix[base.nn]=1+12*t+lo(v);base.val[base.nn++]=-9;}
  for(int u=0;u<N;u++){X q=B0[u];for(int l=0;l<base.nn;l++)q-=9*X(W[u][base.ix[l]]);base.U[u]=small(q);if(u<25)base.base=small(X(base.base)+q);}
  I d0=dot(base,base);
  for(int i=-1;i<12;i++){if(i>=0&&!(owner[0]>>i&1))continue;for(int j=-1;j<12;j++){if(j>=0&&!(owner[1]>>j&1))continue;if(only>=0&&i!=only&&j!=only)continue;if(i>=0&&j>=0&&G[i][j]>=2)continue;
   int a=25+i,b=25+j;X d=d0;if(i>=0)d+=126*X(base.U[a])+3969*X(W[a][a]);if(j>=0)d-=126*X(base.U[b])-3969*X(W[b][b]);if(i>=0&&j>=0)d-=7938*X(W[a][b]);
   I diag=small(28*X(DD)-d);if(diag<0)continue;assert(diag<1000000*DD);
   C c=base;c.diag=diag;c.own[0]=i;c.own[1]=j;
   if(i>=0){c.ix[c.nn]=a;c.val[c.nn++]=63;c.base=small(X(c.base)+63*X(B0[a]));}
   if(j>=0){c.ix[c.nn]=b;c.val[c.nn++]=-63;c.base=small(X(c.base)-63*X(B0[b]));}
   for(int u=0;u<N;u++)c.U[u]=small(X(c.U[u])+(i>=0?63*X(W[u][a]):0)-(j>=0?63*X(W[u][b]):0));
   for(int t=0;t<2;t++)if(c.own[t]>=0)col[t][c.own[t]].push_back(cs.size());cs.push_back(c);
  }}
 }
}

using T4=array<int,4>;using Row=array<int,8>;struct Pk{T4 id;int outer,own,dub,kind;};
using Pis=map<int,vector<Pk>>;const int prs[]={101,103,107};int invi[3][N][N];bool okpr[3];
int normp(int n,int p){n%=p;return n<0?n+p:n;}
int ivp(int n,int p){int z=1;while(z*n%p!=1)z++;return z;}
void primeinvs(){
 for(int k=0;k<3;k++){int p=prs[k],v[N][2*N]={};for(int i=0;i<N;i++){for(int j=0;j<N;j++)v[i][j]=normp(V0[i][j],p);v[i][N+i]=1;}
  okpr[k]=true;for(int i=0;i<N;i++){int z=i;while(z<N&&!v[z][i])z++;if(z==N){okpr[k]=false;break;}if(z!=i)for(int j=0;j<2*N;j++)swap(v[z][j],v[i][j]);int t=ivp(v[i][i],p);for(int j=0;j<2*N;j++)v[i][j]=v[i][j]*t%p;for(int l=0;l<N;l++)if(i!=l&&v[l][i]){t=p-v[l][i];for(int j=0;j<2*N;j++)v[l][j]=(v[l][j]+t*v[i][j])%p;}}
  if(okpr[k])for(int i=0;i<N;i++)for(int j=0;j<N;j++)invi[k][i][j]=v[i][N+j];
 }
}
bool rankbad(const Row&rr,const int K[8][8]){
 for(int k=0;k<3;k++)if(okpr[k]){int p=prs[k];int X0[8][N]={},A[8][8]={},Y[8][N]={};
  for(int i=0;i<8;i++){auto&c=cs[rr[i]];for(int j=0;j<25;j++)X0[i][j]=1;for(int j=0;j<c.nn;j++)X0[i][c.ix[j]]+=c.val[j];}
  for(int i=0;i<8;i++)for(int j=0;j<N;j++){int zz=0;for(int l=0;l<N;l++)zz+=X0[i][l]*invi[k][l][j];Y[i][j]=normp(zz,p);}
  for(int i=0;i<8;i++)for(int j=0;j<8;j++){int zz=K[i][j];for(int l=0;l<N;l++)zz-=Y[i][l]*X0[j][l];A[i][j]=normp(zz,p);}
  bool full=true;for(int i=0;i<8;i++){int z=i;while(z<8&&!A[z][i])z++;if(z==8){full=false;break;}if(z!=i)for(int j=i;j<8;j++)swap(A[z][j],A[i][j]);int inv=ivp(A[i][i],p);for(int l=i+1;l<8;l++)if(A[l][i]){int mu=(p-A[l][i])*inv%p;for(int j=i;j<8;j++)A[l][j]=(A[l][j]+mu*A[i][j])%p;}}
  if(full)return true;
 }return false;
}
struct Gr{V map;vector<I> t;int n;Gr(int h){map=col[0][h];map.insert(map.end(),col[1][h].begin(),col[1][h].end());n=map.size();t.assign(n*n,0);for(int i=0;i<n;i++)for(int j=0;j<i;j++)t[i*n+j]=t[j*n+i]=dot(cs[map[i]],cs[map[j]]);}
 const C&get(int u)const{return cs[map[u]];}I val(int i,int j,int e)const{return i==j?get(i).diag:small(DD*X(1-9*e)-t[i*n+j]);}
 bool pair(int i,int j,int e)const{const C&a=get(i),&b=get(j);if(a.key[0]==b.key[0]||a.key[1]==b.key[1])return false;
 if(robust&&pc(a.key[0]&b.key[0])+pc(a.key[1]&b.key[1]&4095)>2-e)return false;I z=val(i,j,e);return X(z)*z<=X(a.diag)*b.diag;}
};
long long visited[8];int lim=2000000;bool overflow;
Pis calc(int h,int t,const Gr&A){
 int B=S[h],ext=4095^B;for(int i:S3[h])ext&=~(1<<M[1-t][i]);assert(pc(ext)==6);
 
 V list[8];for(int i=0;i<A.n;i++)if(A.get(i).own[t]==h){int m=0;for(int a=A.get(i).key[t]&B;a;a&=a-1)m|=rk[h][lo(a)];list[m].push_back(i);}
 Pis out;for(int z=0;z<3;z++){
  int x=(z+1)%3,y=(z+2)%3;
  int aa=(1<<z)|(1<<x),bb=(1<<z)|(1<<y),xx=1<<x,yy=1<<y;int kind=aa|(bb<<3)|(xx<<6)|(yy<<9);
  for(int i:list[aa])for(int j:list[bb])if(A.pair(i,j,0))for(int l:list[xx])if(A.pair(i,l,0)&&A.pair(j,l,0))for(int m:list[yy])if(A.pair(i,m,0)&&A.pair(j,m,0)&&A.pair(l,m,0)){
   if(++visited[0]>lim){overflow=true;return {};}
   T4 ids{i,j,l,m};int u=A.get(l).key[t]&A.get(m).key[t];if(u)continue;
   int ex1=(A.get(l).key[t]|A.get(m).key[t])&~B,seen=0,dub=0,own=0,dubown=0;bool ok=true;
   for(int v:ids){auto&c=A.get(v);int o=c.own[1-t];if(o>=0){if(own>>o&1){if(G[h][o]!=0||(dubown>>o&1))ok=false;dubown|=1<<o;}own|=1<<o;}
    int k=c.key[1-t];if(k&dub)ok=false;dub|=seen&k;seen|=k;}
   if(!ok||(ext&~seen)||(dub&~ext))continue;
   int ex2=(seen&~ext)|dub;if(pc(ex1)!=2||pc(ex2)!=2)continue;
   I r[4][4];for(int u=0;u<4;u++)for(int v=0;v<4;v++)r[u][v]=A.val(ids[u],ids[v],0);
   if(neg(r[0],4,4))continue;
   int tag=t?ex1|(ex2<<13):ex2|(ex1<<13);out[tag].push_back({ids,ex2,own,dubown,kind});
  }
 }return out;
}
int tr[3][2];map<pair<int,int>,vector<T4>> alltip;
const vector<T4>&tmpl(int p,int n){
 auto key=make_pair(p,n);if(alltip.count(key))return alltip[key];
 auto&out=alltip[key];T4 top,btm;
 for(int i=0;i<4;i++){top[i]=(p>>(3*i))&7;btm[i]=(n>>(3*i))&7;}
 for(int a=0;a<16;a++)if(pc(a)==2)for(int b=0;b<16;b++)if(pc(b)==2)for(int c=0;c<16;c++)if(pc(c)==3)for(int d=0;d<16;d++)if(pc(d)==3){
  T4 rows{a,b,c,d};int K[8]={15,3,5,9,0,0,0,0};
  for(int j=0;j<4;j++){for(int k=0;k<3;k++)if(btm[j]>>k&1)K[1+k]|=1<<(4+j);K[4+j]=(top[j]<<1)|(rows[j]<<4);}
  int Ct[8]={};for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(K[i]>>j&1)Ct[j]|=1<<i;
  bool ok=true;
  for(int i=0;i<8;i++){if(pc(Ct[i])!=4||pc(K[i])!=4)ok=false;for(int j=0;j<i;j++)if(pc(Ct[i]&Ct[j])>2||pc(K[i]&K[j])>2)ok=false;}
  if(ok)out.push_back(rows);
 }
 return out;
}
bool lacks(int h){
 for(auto&v:visited)v=0;overflow=false;if(col[0][h].size()<4||col[1][h].size()<4)return true;
 Gr A(h);Pis P=calc(h,0,A);if(overflow)return false;if(P.empty())return true;Pis Q=calc(h,1,A);if(overflow)return false;
 int req1=0,req2=0;for(int j=0;j<12;j++){if(G[h][j]==1)req1|=1<<j;if(G[h][j]==0)req2|=1<<j;}
 for(auto&[tag,ls]:P)if(Q.count(tag))for(auto&g:ls)for(auto&f:Q[tag]){
  if(++visited[1]>lim){overflow=true;return false;}
  if((req1&(g.own^f.own))!=req1)continue; if((g.dub&f.own)||(f.dub&g.own)||((g.dub|f.dub|(g.own&f.own))!=req2))continue;
  Row u;for(int i=0;i<4;i++){u[i]=g.id[i];u[4+i]=f.id[i];}
  for(auto&adj:tmpl(g.kind,f.kind)){
   int K[8][8]={};I R[8][8];bool ok=true;for(int i=0;i<8;i++)for(int j=0;j<=i;j++){
    int e=(j<4&&i>=4)?(adj[j]>>(i-4)&1):0;
    if(i!=j&&!A.pair(u[i],u[j],e)){ok=false;break;}
    K[i][j]=K[j][i]=(i==j?28:1-9*e);R[i][j]=R[j][i]=A.val(u[i],u[j],e);
   }
   if(!ok||neg(R[0],8,8))continue;visited[2]++;Row z;for(int i=0;i<8;i++)z[i]=A.map[u[i]];
   if(!rankbad(z,K)){visited[3]++;return false;}
  }
 }return true;
}
int main(int ac,char**av){assert(ac>=2);int d=atoi(av[1]);init(d);int cnt=0,l=ac>2?atoi(av[2]):0,r=ac>3?atoi(av[3]):INT_MAX;int restrict=ac>4?atoi(av[4]):-1;
 for(int a=0;a<int(mm.size());a++)for(int b=a;b<int(mm.size());b++,cnt++){
  if(cnt<l||cnt>=r||(restrict>=0&&restrict!=b))continue;
  int d_input,i_input,h_input,r_input;assert(scanf("%d%d%d%d",&d_input,&i_input,&h_input,&r_input)==4&&d_input==d&&i_input==cnt&&(r_input==0||r_input==1));robust=r_input;only=h_input;assert(only==20||(only>=0&&only<12));
  int v=mklin(a,b),res=-1;long long ev=0,steps=0;
  if(!v)res=20;
  else if(v>0&&only!=20){
   mkcol();primeinvs();
   bool ok=lacks(only);ev+=visited[0];steps+=visited[1];if(ok)res=only;
  }
  printf("%d %d %d %d %d %lld %lld\n",d,cnt,a,b,res,ev,steps);fflush(stdout);
 }
}

