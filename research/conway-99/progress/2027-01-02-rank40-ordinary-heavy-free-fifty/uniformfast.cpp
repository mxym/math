#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <cassert>
using namespace std;
int extra;using A=array<int,9>;int N[25][25],cols[9],v[25],mask25=(1<<24)-1;int part[24][9],cnt[25],suc[25];long long signc;
int rank2(A u){int p=0,q=0;for(int a:u)if(a&&a!=p&&a!=q&&a!=(p^q)){if(!p)p=a;else if(!q)q=a;else return 3;}return !!p+!!q;}
int rk(int a[9][9],int p){int r=0;for(int j=0;j<9;j++){int h=r;while(h<9&&!(a[h][j]%p))h++;if(h==9)continue;for(int k=j;k<9;k++)swap(a[r][k],a[h][k]);for(int i=r+1;i<9;i++){int w=a[i][j];for(int k=j;k<9;k++)a[i][k]=(a[r][j]*a[i][k]-w*a[r][k])%p;}if(++r>=3)return r;}return r;}
using L=array<int,6>;L prod[24];int det(L a){return a[0]*(a[3]*a[5]-a[4]*a[4])-a[1]*(a[1]*a[5]-a[4]*a[2])+a[2]*(a[1]*a[4]-a[3]*a[2]);}
void nextsigns(int m,int left,int j,int n,L A){
 if(!n){signc++;if(det(A))return;
 for(int p:{101,3,5,11}){int a[9][9]{};for(int i=0;i<24;i++)if(m>>i&1)for(int k=0;k<9;k++)for(int l=0;l<9;l++)a[k][l]+=((j>>i&1)?-1:1)*N[i][cols[k]]*N[i][cols[l]];if(rk(a,p)>2)return;}
 int nm=__builtin_popcount((unsigned)m),np=nm-__builtin_popcount((unsigned)j);assert(np<min(nm,3));suc[nm]++;return;}
 while(__builtin_popcount((unsigned)left)>=n){int b=__builtin_ctz((unsigned)left);left^=1<<b;L w=A;for(int k=0;k<6;k++)w[k]-=2*prod[b][k];nextsigns(m,left,j|1<<b,n-1,w);}}
void signs(int m,int dummy,int q){L v{};for(int i=0;i<24;i++)if(m>>i&1)for(int k=0;k<6;k++)v[k]+=prod[i][k]; nextsigns(m,m,0,q,v);}
int main(int argc,char**argv){assert(argc==2);extra=atoi(argv[1]);assert(extra==1||extra==2);for(int i=0;i<25;i++)for(int j=0;j<25;j++){int x;assert(scanf("%d",&x)==1);N[i][j]=(i==j?(i==24?14:7):0)-x;}int basis[25]{},r=0;for(int j=0;j<25;j++){int x=0;for(int i=0;i<25;i++)if(N[i][j]&1)x|=1<<i;int u=x;for(int k=0;k<25;k++)if((u>>k)&1){if(basis[k])u^=basis[k];else{basis[k]=u;cols[r++]=j;break;}}}assert(r==9);
for(int i=0;i<24;i++){int a=0;for(int k=0;k<9;k++)if(N[i][cols[k]]&1)a|=1<<k;v[i]=a;for(int k=0;k<9;k++)part[i][k]=(a>>k&1)?a:0;}
for(int i=0;i<24;i++){int t=0;for(int k=0;k<3;k++)for(int l=k;l<3;l++)prod[i][t++]=N[i][cols[k]]*N[i][cols[l]];}A w{};int prev=0;for(int i=1;i<(1<<24);i++){int m=i^(i>>1),b=__builtin_ctz((unsigned)(m^prev));prev=m;for(int k=0;k<9;k++)w[k]^=part[b][k];int l=__builtin_popcount((unsigned)m);if((l+extra)%3||l<2)continue;if(rank2(w)<=2){cnt[l]++;signs(m,0,(l+extra)/3);}}for(int l=0;l<=24;l++)if(cnt[l])printf("%d:%d/%d ",l,cnt[l],suc[l]);printf("marked %lld\n",signc);}
