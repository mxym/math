#include <bits/stdc++.h>
using namespace std; using B=bitset<768>; struct Row{int k[2],r[4],s;long long p[3][24],u[3][24];}; Row a[768],anc[2];int ar[24],pop[4][4][4],R,k0[4]={2,-2,4,-4},I[12],M[12][12],iidx[10],v[10],n0,n1;B ok[4][768];using Z=long long;using Z2=__int128_t; Z dots[768][768][5],dp,dq,invv[2][24][24];long long calls,cap,leaves,stats[13],checks,wits;
int code(int k){return (abs(k)==4)*2+(k<0);}int pc(int b){return __builtin_popcount(b);}int supp(int i){return a[i].s;}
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
bool kernel(const int*vs,const int*is,int n,int forced=0){
 checks++;Mat P={},Q={};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){int k=i==j?14:forced?forced:M[is[i]][is[j]],c=i==j?70:abs(k)==4?16:-2;auto w=dots[vs[i]][vs[j]];P[2*i][2*j]=conv((Z2)63*dp*k-w[0]);P[2*i+1][2*j+1]=conv((Z2)dp*c-w[3]);P[2*i][2*j+1]=-w[1];P[2*i+1][2*j]=-w[2];Q[i][j]=conv((Z2)dq*(693*abs(k)-1372-11*c)-w[4]);}
 return !neg(Q,n,693*dq)&&!neg(P,2*n,63*dp);
}
bool residual(int n){return kernel(v,iidx,n);}
bool basic(int i,int j,int z){int k=k0[z];auto&x=a[i];auto&y=a[j];for(int b=0;b<4;b++)for(int c=0;c<4;c++)if(pc(x.r[b]&y.r[c])>pop[z][b][c])return false;int s=x.s&y.s,p=s&x.r[0],q=s&x.r[1];while(p){int b=__builtin_ctz(p);p&=p-1;if(q&~ar[b])return false;}for(auto&t:anc)if(pc(t.s&s)>1)return false;if((anc[0].s&anc[1].s&s)&&((x.k[0]==4)+(abs(x.k[1])==4)+(y.k[0]==4)+(abs(y.k[1])==4)+(abs(k)==4)>0))return false;
 int v[2]={i,j},u[2]={0,1};return kernel(v,u,2,k);}
bool sib(int n,int j,int x){int Y[12]={anc[0].s,anc[1].s},idx[12]={n0,n1};for(int i=0;i<n;i++)Y[2+i]=supp(v[i]),idx[2+i]=iidx[i];int four=0;for(int h=0;h<n+2;h++)for(int t=0;t<h;t++){int S=supp(x)&Y[h]&Y[t];if(pc(S)>1)return false;if(!S)continue;for(int r=0;r<t;r++){int d=S&Y[r];if(!d)continue;if(four&d)return false;four|=d;int k=0;int U[4]={idx[h],idx[t],idx[r],j};for(int k1=0;k1<4;k1++)for(int k2=0;k2<k1;k2++)k+=abs(M[U[k1]][U[k2]])==4;if(k>1)return false;}}return true;}
bool ac(array<B,12>&D,int mask){bool change;do{change=false;for(int i=0;i<12;i++)if(mask>>i&1){for(int j=0;j<12;j++)if(i!=j&&(mask>>j&1)){int q=code(M[i][j]);for(int t=D[i]._Find_first();t<R;t=D[i]._Find_next(t))if((ok[q][t]&D[j]).none()){D[i].reset(t);change=true;}if(D[i].none())return false;}}}while(change);return true;}
int go(int n,array<B,12>D,int mask){calls++;stats[n]++;if(calls>cap)return -1;if(!mask){leaves++;return 1;}if(!ac(D,mask))return 0;int j=-1;for(int i=0;i<12;i++)if(mask>>i&1)if(j==-1||D[i].count()<D[j].count())j=i;mask^=1<<j;iidx[n]=j;for(int t=D[j]._Find_first();t<R;t=D[j]._Find_next(t)){v[n]=t;if(!sib(n,j,t)||!residual(n+1))continue;auto q=D;for(int i=0;i<12;i++)if(mask>>i&1)q[i]&=ok[code(M[j][i])][t];int r=go(n+1,q,mask);if(r)return r;}return 0;}
int main(int argc,char**argv){if(argc<3)return 3;ifstream in(argv[1]);for(auto&q:ar)in>>q;for(auto&a0:pop)for(auto&a1:a0)for(int&q:a1)in>>q;for(auto&t:anc){for(int&q:t.r)in>>q;t.s=t.r[0]|t.r[1];}in>>dp>>dq;assert(dp>0&&dq>0&&dp<(1LL<<40)&&dq<(1LL<<40));for(auto&mt:invv)for(auto&row:mt)for(Z&v:row){in>>v;assert(abs(v)<(1LL<<46));}
 in>>R;assert(R>0&&R<768);for(int i=0;i<R;i++){auto&x=a[i];in>>x.k[0]>>x.k[1];for(int&q:x.r)in>>q;x.s=x.r[0]|x.r[1];for(int j=0;j<24;j++){int b=(x.s>>j)&1,w=(x.r[2]>>j)&1;x.p[0][j]=63*(((x.r[0]>>j)&1)-((x.r[1]>>j)&1));x.p[1][j]=-4+9*b+18*w;x.p[2][j]=594*b-54-198*w;}
 for(int d=0;d<3;d++)for(int j=0;j<24;j++){Z2 t=0;for(int h=0;h<24;h++)t+=(Z2)x.p[d][h]*invv[d==2][h][j];x.u[d][j]=conv(t);}}
 assert(bool(in));for(int i=0;i<R;i++)for(int j=0;j<R;j++){auto&C=dots[i][j];int d=-1;for(auto p:{pair<int,int>{0,0},{0,1},{1,0},{1,1},{2,2}}){Z2 t=0;for(int k=0;k<24;k++)t+=(Z2)a[i].p[p.first][k]*a[j].u[p.second][k];C[++d]=conv(t);}}
 bool alive[768];for(int i=0;i<R;i++){int u=0;alive[i]=kernel(&i,&u,1);}
 for(int h=0;h<4;h++)for(int i=0;i<R;i++)for(int j=i;j<R;j++)if(alive[i]&&alive[j]&&basic(i,j,h))ok[h][i].set(j),ok[h][j].set(i);
 int it;string s;cap=atoll(argv[2]);while(cin>>it>>s>>n0>>n1){for(int i=0;i<12;i++){M[i][i]=14;for(int j=0;j<i;j++)M[i][j]=M[j][i]=2*(s[i*(i-1)/2+j]-67);}int sg[12];for(int i=0;i<12;i++)sg[i]=M[n0][i]>0?1:-1;for(int i=0;i<12;i++)for(int j=0;j<12;j++)M[i][j]*=sg[i]*sg[j];array<B,12> D;int mask=4095^(1<<n0)^(1<<n1);for(int i=0;i<12;i++)if(mask>>i&1)for(int j=0;j<R;j++)if(alive[j]&&a[j].k[0]==M[n0][i]&&a[j].k[1]==M[n1][i])D[i].set(j);calls=leaves=0;memset(stats,0,sizeof(stats));int y=go(0,D,mask);cout<<it<<" "<<n0<<" "<<n1<<" "<<y<<" "<<calls<<" "<<(find(stats,stats+12,0)-stats)<<" "<<wits<<"\n";}}
