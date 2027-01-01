#include<cstdio>
#include<cstdlib>
#include<cstdint>
#include<array>
#include<vector>
#include<algorithm>
#include<cmath>
#include<cassert>
using namespace std;using L=long;
const int vi[]={1,-1,-1,1,2,-2,4,-4},R[8][4]={{10,6,6,3},{6,10,3,6},{6,3,10,6},{3,6,6,10},{5,4,4,5},{4,5,5,4},{9,7,7,9},{7,9,9,7}};
int n,cyc,r,ix[8],res[8],target,M[8][8],deg[8],Qtypes[8][8]; L Q[16][16],den;
struct St{int b,e,m,r[6],c[6],a[8],X[16][2];L Y[16][2],own[2][2];};
vector<St> st; vector<int> byb[6561];unsigned long long ct[8],initial,leaves,ps[8];int series[8],gdeg[8],unused;
L H[16][16];int typ[8][8];
int mod(int x,int p){int a=x%p;return a<0?a+p:a;}
bool negw(int n,const double *v){
 double m=0;for(int i=0;i<n;i++)m=max(m,fabs(v[i]));if(!isfinite(m)||m==0)return false;
 for(long s: {100L,10000L,1000000L,100000000L,1000000000L}){
  long q[16];for(int i=0;i<n;i++){q[i]=lround(s*(v[i]/m));assert(labs(q[i])<=1000000001L);}
  __int128 z=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)z+=(__int128)q[i]*H[i][j]*q[j];
  if(z<0)return true;}
 return false;}
bool psdexact(int n){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)assert(labs(H[i][j])<1000000000000L);
 for(int i=0;i<n;i++){if(H[i][i]<0)return false;for(int j=0;j<i;j++)
 if((__int128)H[i][i]*H[j][j]<(__int128)H[i][j]*H[i][j])return false;}
 double A[16][16],B[16][16]{};double scale=0;for(int i=0;i<n;i++){B[i][i]=1.;for(int j=0;j<n;j++){A[i][j]=H[i][j];scale=max(scale,fabs(A[i][j]));}}
 for(int i=0;i<n;i++){
 int p=i;for(int j=i;j<n;j++){if(A[j][j]<-1.e-10&&negw(n,B[j]))return false;if(A[j][j]>A[p][p])p=j;}
 if(p!=i){swap(A[i],A[p]);swap(B[i],B[p]);for(int j=0;j<n;j++)swap(A[j][i],A[j][p]);}
 double d=A[i][i];
 if(d<=1e-14*scale){
  for(int j=i;j<n;j++)for(int k=i;k<j;k++){double u[16];for(int a=0;a<n;a++)u[a]=B[j][a]-(A[j][k]>=0?1:-1)*B[k][a];if(negw(n,u))return false;}break;}
 for(int j=i+1;j<n;j++){double t=A[j][i]/d;for(int k=i+1;k<n;k++)A[j][k]-=t*A[i][k];for(int k=0;k<n;k++)B[j][k]-=t*B[i][k];}
 }
 return true;}

int mode,lim1,lim2;
vector<array<int,3>> trip;
L covar(int i,int j,int u,int v){L z=0;for(int x=0;x<2*n;x++)z+=st[i].X[x][u]*st[j].Y[x][v];return z;}
void put(int a,int b,int i,int j,int type,int pin){
 for(int u=0;u<2;u++)for(int v=0;v<2;v++){
 L z=den*(3*R[type][2*u+v]-17-7*(pin&&u==1&&v==0))-covar(i,j,u,v);
 H[2*a+u][2*b+v]=H[2*b+v][2*a+u]=z;}}
unsigned long long ops[6];
bool posminor(int x,int y){return H[x][x]>=0&&H[y][y]>=0&&(__int128)H[x][x]*H[y][y]>=(__int128)H[x][y]*H[x][y];}
void twocheck(array<int,3>a,array<int,3>b){
 int m1=0,m2=0;int dd[6];
 for(int i=0;i<6;i++){int k=i<3?a[i]:b[i-3];m2|=m1&st[k].m;m1|=st[k].m;dd[i]=__builtin_popcount((unsigned)st[k].m)+(i%3==1?2:1);}
 if(m2&lim1)return;
 int zz[3][3];
 for(int i=0;i<3;i++)for(int j=0;j<3;j++){int v=0;for(int l=0;l<6;l++)v+=st[a[i]].r[l]*st[b[j]].c[l];v%=7;zz[i][j]=v;
 if(!v)return;if((v==3||v==4)&&(++dd[i]>3||++dd[j+3]>3))return;}
 ops[0]++;
 for(int k=0;k<6;k++){
 auto &p=k<3?a:b;int t=k%3;
 for(int u=0;u<2;u++)for(int v=0;v<2;v++)H[2*k+u][2*k+v]=st[p[t]].own[u][v];
 for(int j=0;j<t;j++)put(k-t+j,k,p[j],p[t],t-j==1?7:1,t-j==1);}
 int tt[9],ways[9],opts[9][2];
 for(int i=0;i<9;i++){
  ways[i]=0;int u=i/3,v=i%3;
  for(int k=0;k<8;k++)if(mod(vi[k],7)==zz[u][v]){
    put(u,3+v,a[u],b[v],k,0);
    bool ok=true;for(int x=0;x<2;x++)for(int y=0;y<2;y++)if(!posminor(2*u+x,6+2*v+y))ok=false;
    if(ok)opts[i][ways[i]++]=k;
  }
  if(!ways[i])return;
 }
 ops[1]++;
 auto go=[&](auto &&self,int i)->void{
 if(i==9){ops[2]++;if(psdexact(12))ops[3]++;return;}
 int u=i/3,v=i%3;
 for(int k=0;k<ways[i];k++){int v0=tt[i]=opts[i][k];
 if(u&&v&&(R[v0][0]+R[tt[i-4]][3]-R[tt[i-3]][2]-R[tt[i-1]][1]-2)%3)continue;
 put(u,3+v,a[u],b[v],v0,0);self(self,i+1);}};
 go(go,0);
}
void types(St &s,int at,int *row){
 if(at<n){
 for(int i=0;i<8;i++)if(mod(vi[i],7)==row[at]){s.a[at]=i;types(s,at+1,row);}return;}
 initial++;int b=0,e=0,exp=1;
 for(int i=cyc?0:1;i<n;i++){int j=(i+n-1)%n;const int*x=R[s.a[i]],*y=R[s.a[j]];
 b+=exp*mod(x[0]-y[2],3);e+=exp*mod(x[1]-y[3]+2,3);exp*=3;}
 s.b=b;s.e=e;
 for(int i=0;i<2*n;i++)for(int v=0;v<2;v++)s.X[i][v]=3*R[s.a[i/2]][2*(i%2)+v]-17;
 for(int i=0;i<2*n;i++)for(int v=0;v<2;v++){
 L z=0;for(int j=0;j<2*n;j++)z+=Q[i][j]*s.X[j][v];s.Y[i][v]=z;}
 for(int u=0;u<2;u++)for(int v=0;v<2;v++){
 L z=den*(u==v?42:28);for(int j=0;j<2*n;j++)z-=s.X[j][u]*s.Y[j][v];s.own[u][v]=z;}
 if(s.own[0][0]<0||s.own[1][1]<0||(__int128)s.own[0][0]*s.own[1][1]<(__int128)s.own[0][1]*s.own[0][1])return;
 byb[b].push_back(st.size());st.push_back(s);
}
void gendomain(){
 for(int w=0;w<117649;w++){St s;int x=w;
 for(int j=0;j<6;j++){s.c[j]=x%7;x/=7;}
 int row[8]={};bool ok=true;int m=0,count=0;
 for(int j=0;j<n;j++){int z=0;for(int i=0;i<r;i++)z+=s.c[i]*M[ix[i]][j];row[j]=z%7;
 if(!row[j]){ok=false;break;}
 if(row[j]==3||row[j]==4){if(!deg[j]){ok=false;break;}m|=1<<j;count++;}}
 if(!ok||count>2)continue;
 for(int j=0;j<r;j++)s.r[j]=row[ix[j]];
 for(int j=r;j<6;j++)s.r[j]=res[j-r]*s.c[j]%7;
 int val=0;for(int j=0;j<6;j++)val+=s.c[j]*s.r[j];if(val%7)continue;
 s.m=m;types(s,0,row);}
}
void dfs(int m,int j,int m1,int m2,int m3);
void orient(int t,int m,int j,int m1,int m2,int m3){
 if(t<m){
  int i=series[t],z=0;for(int k=0;k<6;k++)z+=st[i].c[k]*st[j].r[k];z%=7;
  int dist=m-t;
  for(int x=0;x<8;x++){
   if(mod(vi[x],7)!=z)continue;
   if(dist==1&&x!=7||dist==2&&x!=1||dist==3&&x!=2&&x!=4)continue;
   typ[t][m]=x;
   if(t&&m>t+1){
   int p=R[x][0]+R[typ[t-1][m-1]][3]-R[typ[t-1][m]][2]-R[typ[t][m-1]][1]-2;
   if(p%3)continue;}
   orient(t+1,m,j,m1,m2,m3);
  }
  return;}
 const auto& y=st[j];
 for(int t=0;t<m;t++){const auto &a=st[series[t]];for(int u=0;u<2;u++)for(int v=0;v<2;v++){
 L z=den*(3*R[typ[t][m]][2*u+v]-17-7*(t+1==m&&u==1&&v==0));
 for(int k=0;k<2*n;k++)z-=a.X[k][u]*y.Y[k][v];H[2*t+u][2*m+v]=H[2*m+v][2*t+u]=z;}}
 for(int u=0;u<2;u++)for(int v=0;v<2;v++)H[2*m+u][2*m+v]=y.own[u][v];
 ct[m+1]++;
 if(!psdexact(2*m+2))return;
 series[m]=j;ps[m+1]++;if(m+1==target){if(mode)trip.push_back({series[0],series[1],series[2]});return;}
 if(m&&__builtin_popcount((unsigned)y.m)>1)return;
 int v1=m1|y.m,v2=m2|(m1&y.m),v3=m3|(m2&y.m);
 for(int k:byb[y.e])dfs(m+1,k,v1,v2,v3);
}
void dfs(int m,int j,int m1,int m2,int m3){
 if(st[j].m&((lim1&m1)|(lim2&m2)|m3))return;orient(0,m,j,m1,m2,m3);}
// A choice only for the first exterior vector when there is no two-chain comparison.
// The isometries fix every anchor vector, act on the anisotropic complement and preserve all incidence tables.
bool firstrep(const St &s){
 if(r==6)return true;
 if(r==5)return s.c[5]<=(7-s.c[5])%7;
 assert(r==4&&res[0]==1&&res[1]==1);
 int x=s.c[4],y=s.c[5];
 for(int a=0;a<7;a++)for(int b=0;b<7;b++)if((a*a+b*b)%7==1)for(int h:{1,-1}){
  int x1=mod(a*x+b*y,7),y1=mod(h*(a*y-b*x),7);
  if(x1<x||(x1==x&&y1<y))return false;}
 return true;}
int main(int ac,char**av){static_assert(sizeof(long)>=8,"requires 64-bit long");

 scanf("%d%d%d%d%d",&n,&cyc,&r,&target,&mode);for(int j=0;j<r;j++)scanf("%d",&ix[j]);for(int j=0;j<6-r;j++)scanf("%d",&res[j]);
 for(int i=0;i<n;i++){deg[i]=3;for(int j=0;j<n;j++){scanf("%d",&M[i][j]);deg[i]-=(M[i][j]==3||M[i][j]==4);}if(deg[i]==1)lim1|=1<<i;if(deg[i]==2)lim2|=1<<i;}
 scanf("%ld",&den);for(int i=0;i<2*n;i++)for(int j=0;j<2*n;j++)scanf("%ld",&Q[i][j]);
 gendomain();for(int i=0;i<(int)st.size();i++)if(mode||firstrep(st[i]))dfs(0,i,0,0,0);
 if(mode){for(int i=0;i<(int)trip.size();i++)for(int j=0;j<i;j++)twocheck(trip[i],trip[j]);printf("P %zu %llu %llu %llu %llu | ",trip.size(),ops[0],ops[1],ops[2],ops[3]);}
 printf("%d %d %llu %zu :",n,cyc,initial,st.size());for(int i=1;i<=target;i++)printf(" %llu/%llu",ct[i],ps[i]);puts("");
}
