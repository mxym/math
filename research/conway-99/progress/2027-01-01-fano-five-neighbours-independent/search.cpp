#include<bits/stdc++.h>
using namespace std;using Z=long long;using Z2=__int128_t;long long wits=0;
Z conv(Z2 x){assert(x>=-((Z2)1<<54)&&x<=((Z2)1<<54));return (Z)x;}
// Floating pivoting only proposes a witness: only a negative INTEGER quadratic form rejects.
using Mat=Z[20][20];
bool confirm(Mat&T,int n,long double*a,long double*b=nullptr,int sg=1){
 long double x[20],r=0;for(int i=0;i<n;i++){x[i]=a[i]+(b?sg*b[i]:0.0L);r=max(r,fabsl(x[i]));}if(!(r>0))return false;
 for(int sc:{1000,1000000,100000000}){Z y[20];for(int i=0;i<n;i++){auto t=x[i]/r;if(!isfinite(t)||abs(t)>1.0000001L)return false;y[i]=llroundl(t*sc);assert(abs(y[i])<=sc);}Z2 h=0;for(int i=0;i<n;i++)if(y[i])for(int j=0;j<n;j++)h+=(Z2)y[i]*y[j]*T[i][j];if(h<0){wits++;return true;}}
 return false;
}
bool neg(Mat &T,int n,Z den,int mode=0){
 double A[20][20];long double U[20][20];if(mode)for(int i=0;i<n;i++)for(int j=0;j<n;j++)U[i][j]=i==j;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=(double)T[i][j]/den;
 for(int t=0;t<n;t++){int s=t;for(int i=t+1;i<n;i++)if(A[i][i]>A[s][s])s=i;
  if(A[s][s]<-1e-6){if(!mode)return neg(T,n,den,1);return confirm(T,n,U[s]);}
  if(A[s][s]<1.e-7){
   for(int i=t;i<n;i++)if(A[i][i]<-1e-6){if(!mode)return neg(T,n,den,1);if(confirm(T,n,U[i]))return true;}
   for(int i=t;i<n;i++)for(int j=i+1;j<n;j++)if(abs(A[i][j])>1.e-6){if(!mode)return neg(T,n,den,1);if(confirm(T,n,U[i],U[j],A[i][j]>0?-1:1))return true;}return false;}
  if(s!=t){for(int i=t;i<n;i++)swap(A[i][s],A[i][t]);for(int j=t;j<n;j++)swap(A[s][j],A[t][j]);if(mode)for(int k=0;k<n;k++)swap(U[s][k],U[t][k]);}
  for(int i=t+1;i<n;i++){double d=A[i][t]/A[t][t];for(int j=i;j<n;j++)A[i][j]=A[j][i]=A[i][j]-d*A[t][j];if(mode)for(int k=0;k<n;k++)U[i][k]-=d*U[t][k];}
 }return false;
}
int ar[24],R,pop[4][2][4][4],q4[]={1,-1,2,-2};long long dp,dq,invv[2][24][24],cnt=0,leaves=0,tests=0;
const int MX=512;
struct Row{int r[4],s;Z p[3][24],u[3][24];};Row a[MX];Z dots[MX][MX][5];
struct Shape{int l,c;vector<int> v[4];};vector<Shape> sh[2];int iidx[8],vals[8];int pc(int b){return __builtin_popcount(b);}
struct Pattern{int k[8][8]={},o[8][8]={};};vector<Pattern> pats[2][5][2][5];Pattern G;
void readroom(const char*f){
 ifstream in(f);for(auto&q:ar)in>>q;for(auto&a:pop)for(auto&b:a)for(auto&c:b)for(int&v:c)in>>v;
 in>>dp>>dq;for(auto&m:invv)for(auto&r:m)for(auto&z:r)in>>z;
 in>>R;assert(R>0&&R<MX&&dp>0&&dp<(1LL<<40)&&dq>0&&dq<(1LL<<40));
 for(int i=0;i<R;i++){Row&x=a[i];for(int&t:x.r)in>>t;x.s=x.r[0]|x.r[1];
 for(int j=0;j<24;j++){int b=(x.s>>j)&1,w=(x.r[2]>>j)&1;x.p[0][j]=63*(((x.r[0]>>j)&1)-((x.r[1]>>j)&1)); x.p[1][j]=-4+9*b+18*w;x.p[2][j]=594*b-54-198*w;}
 for(int d=0;d<3;d++)for(int j=0;j<24;j++){Z2 t=0;for(int h=0;h<24;h++)t+=(Z2)x.p[d][h]*invv[d==2][h][j];x.u[d][j]=conv(t);}}
 for(int i=0;i<R;i++)for(int j=0;j<R;j++){auto&C=dots[i][j];int d=-1;for(auto p:{pair<int,int>{0,0},{0,1},{1,0},{1,1},{2,2}}){Z2 t=0;for(int k=0;k<24;k++)t+=(Z2)a[i].p[p.first][k]*a[j].u[p.second][k];C[++d]=conv(t);}}
 for(auto&S:sh){int n;in>>n;for(int i=0;i<n;i++){Shape s;in>>s.l>>s.c;for(auto&v:s.v){int k;in>>k;while(k--){int h;in>>h;assert(h>=0&&h<R);v.push_back(h);}}S.push_back(s);}}
 assert(in.good());
}
void readp(const char*f){ifstream in(f);int l,c,r,d,m;while(in>>l>>c>>r>>d>>m){auto&hh=pats[l][c][r][d];for(int t=0;t<m;t++){Pattern h;for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){in>>h.k[i][j];h.k[j][i]=h.k[i][j];}for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){in>>h.o[i][j];h.o[j][i]=h.o[i][j]*(h.k[i][j]<0?-1:1);}hh.push_back(h);}}}
using B=bitset<MX>;B ok[4][3][MX];int choice[4][MX][MX];bool alive[MX];int code(int k){return (abs(k)==2)*2+(k<0);}
int integ(int n,int*ids,int*vs,const Pattern&g,int bound=6,bool pair=false){
 Mat P={},Q={};vector<tuple<int,int,int>> uh;
 for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int I=ids[i],J=ids[j],X=vs[i],Y=vs[j],k=i==j?14:g.k[I][J],c=i==j?70:abs(k)==1?7:-2;
 Z*xx=dots[X][Y];Q[i][j]=Q[j][i]=conv((Z2)dq*(693*abs(k)-1372-11*c)-xx[4]);P[2*i][2*j]=P[2*j][2*i]=conv((Z2)63*dp*k-xx[0]);P[2*i+1][2*j+1]=P[2*j+1][2*i+1]=conv((Z2)dp*c-xx[3]);int s=g.o[I][J];
 if(i!=j&&abs(k)==1&&!s){int b=choice[code(k)][X][Y];if(b==1)s=1;else if(b==2)s=-1;else if(b==3)uh.push_back({i,j,k});else return 0;}
 P[2*i][2*j+1]=P[2*j+1][2*i]=conv((Z2)63*dp*s-xx[1]);P[2*i+1][2*j]=P[2*j][2*i+1]=conv((Z2)63*dp*s*(k>0?1:-1)-xx[2]);}
 if(neg(Q,n,693*dq))return 0;
 if(!uh.size())return !neg(P,n*2,63*dp);
 for(int b=0;b<2;b++){Mat t;for(int i=0;i<n;i++)for(int j=0;j<n;j++)t[i][j]=P[2*i+b][2*j+b];if(neg(t,n,63*dp))return 0;}
 if((int)uh.size()>bound)return 1;
 auto rec=[&](auto&self,int d)->bool{if(d==(int)uh.size())return !neg(P,n*2,63*dp);auto [i,j,k]=uh[d];for(int s:{1,-1}){Z z=s*63*dp,w=z*(k<0?-1:1);P[2*i][2*j+1]+=z;P[2*j+1][2*i]+=z;P[2*i+1][2*j]+=w;P[2*j][2*i+1]+=w;bool y=self(self,d+1);P[2*i][2*j+1]-=z;P[2*j+1][2*i]-=z;P[2*i+1][2*j]-=w;P[2*j][2*i+1]-=w;if(y)return true;}return false;};return rec(rec,0);
}
void make(){int u[2]={0,1};Pattern g;for(int i=0;i<R;i++)alive[i]=integ(1,u,&i,g);
 for(int i=0;i<R;i++)if(alive[i])for(int j=0;j<R;j++)if(alive[j])for(int c=0;c<4;c++){int k=q4[c];int a0[2]={i,j};g.k[0][1]=g.k[1][0]=k;
 for(int b=0;b<1+(abs(k)==1);b++){bool y=true;for(int u=0;u<4;u++)for(int v=0;v<4;v++)if(pc(a[i].r[u]&a[j].r[v])>pop[c][b][u][v])y=false;
 if(!y)continue;if(abs(k)==2){int m=a[i].s&a[j].s;for(int h=m&a[i].r[0];h;h&=h-1)if((m&a[i].r[1])&~ar[__builtin_ctz((unsigned)h)])y=false;}if(!y)continue;
 int s=abs(k)==2?0:(b?-1:1);g.o[0][1]=s;g.o[1][0]=s*(k<0?-1:1);if(!integ(2,u,a0,g))continue;choice[c][i][j]|=1<<b;ok[c][0][i].set(j);ok[c][(s+3)/2][i].set(j);}
 }}
const B&adj(int p,int q,int x){int k=G.k[p][q],s=G.o[p][q];return ok[code(k)][s?(s+3)/2:0][x];}
long long budget;int go(array<B,8>&D,int mask,int used){
 if(++cnt>budget)return -1;if(!mask){leaves++;return 1;}bool mod;do{mod=false;for(int i=0;i<8;i++)if(mask>>i&1)for(int j=0;j<8;j++)if(i!=j&&(mask>>j&1)){for(int t=D[i]._Find_first();t<R;t=D[i]._Find_next(t))if((D[j]&adj(i,j,t)).none()){D[i].reset(t);mod=true;}if(D[i].none())return 0;}}while(mod);
 int b=-1;for(int i=0;i<8;i++)if((mask>>i&1)&&(b==-1||D[i].count()<D[b].count()))b=i;mask^=1<<b;iidx[used]=b;
 for(int v=D[b]._Find_first();v<R;v=D[b]._Find_next(v)){vals[used]=v;if(!integ(used+1,iidx,vals,G))continue;auto E=D;for(int j=0;j<8;j++)if(mask>>j&1)E[j]&=adj(b,j,v);int r=go(E,mask,used+1);if(r)return r;}return 0;
}
int main(int ac,char**av){readp(av[1]);readroom(av[2]);make();int hit[2][2]={},cens[2][2]={},inc=0;long long tot=0,mx=0;budget=100000;
 for(int si=0;si<30;si++)for(int ti=0;ti<30;ti++){auto&s=sh[0][si];auto&t=sh[1][ti];auto&pp=pats[s.l][s.c][t.l][t.c];for(int h=0;h<(int)pp.size();h++){
 G=pp[h];array<B,8>D;bool skip=false;for(int i=0;i<8;i++){for(int v:(i<4?s.v[i]:t.v[i-4]))if(alive[v])D[i].set(v);if(D[i].none())skip=true;}
 if(skip)continue;cens[s.l][t.l]++;cnt=0;int z=go(D,255,0);if(z){cout<<si<<' '<<ti<<' '<<h<<' '<<z<<'\n';hit[s.l][t.l]++;inc+=z==-1;}tot+=cnt;mx=max(mx,cnt);
 }}
 cerr<<av[2]<<' '<<R<<' '<<cens[0][0]<<' '<<cens[0][1]<<' '<<cens[1][0]<<' '<<cens[1][1]<<"  H "<<hit[0][0]<<' '<<hit[0][1]<<' '<<hit[1][0]<<' '<<hit[1][1]<<" inc "<<inc<<" nodes "<<tot<<' '<<mx<<" wits "<<wits<<'\n';
}
