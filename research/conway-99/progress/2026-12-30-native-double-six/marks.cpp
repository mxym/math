#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;using L=unsigned long long;using Z=__int128_t;
using BIG=__uint128_t;int pp(BIG x){return __builtin_popcountll((L)x)+__builtin_popcountll((L)(x>>64));} const int N=12,S=1<<N;int pc(int a){return __builtin_popcount(a);}int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
BIG cuts[S];L masks[S][13][64];
bool valid(int k,int h,int v){for(int c=-1;c<=2;c++)for(int t=-3;t<=3;t++){
 int q=h-9*c,y=v-c+3*t,e=k-22*c*h+99*c*c+t*t*23+2*t*(7*(v-c)-2*q);q-=t;
 if(e<y*y+abs(11*q-y)||(!q&&e&&e<28)||(abs(q)==1&&e<21))return false;}return true;}
int main(){for(int u=0;u<S;u++){for(int b=0;b<S;b++)if(!(pc(b)&1)){int v=pc(b&u)-pc(b)/2;masks[u][v+6][b/64]|=1ull<<(b%64);}for(int j=1;j<N;j++)for(int i=0;i<j;i++)if((u>>i^u>>j)&1)cuts[u]|=BIG(1)<<pos(i,j);}
 L hi,lo;while(scanf("%llu%llu",&hi,&lo)==2){BIG g=(BIG(hi)<<64)|lo;int m=pp(g);L good[64]{};for(int b=0;b<S;b++)if(!(pc(b)&1))good[b/64]|=1ull<<(b%64);
 for(int u=0;u<S;u++){int h=2*pc(u)-N;if(h<0)continue;int k=(7*N+4*h*h-7*m+14*pp(cuts[u]&g))/2;for(int v=-6;v<=6;v++)if(!valid(k,h,v))for(int j=0;j<64;j++)good[j]&=~masks[u][v+6][j];}
 int H[N][N],idx[N];Z T[N][N];for(int i=0;i<N;i++){idx[i]=i;for(int j=0;j<N;j++)T[i][j]=H[i][j]=i==j?22:(g>>pos(i,j)&1)?-5:4;}
 Z d=1;int r=0;bool ok=true;
 for(int i=0;i<N;i++){int j=i;for(int k=i;k<N;k++)if(T[k][k]<0)ok=false;if(!ok)break;while(j<N&&!T[j][j])j++;if(j==N){for(int k=i;k<N;k++)for(int l=i;l<N;l++)if(T[k][l])ok=false;break;}
 if(j!=i){swap(idx[i],idx[j]);for(int k=0;k<N;k++)swap(T[i][k],T[j][k]);for(int k=0;k<N;k++)swap(T[k][i],T[k][j]);}
 Z p=T[i][i];for(int k=i+1;k<N;k++)for(int l=i+1;l<N;l++){Z x=T[k][l]*p-T[i][l]*T[k][i];assert(x%d==0);T[k][l]=x/d;}d=p;r++;}
 if(!ok){printf("%llu %llu NONPSD\n",hi,lo);continue;}Z A[N][2*N]{};for(int i=0;i<r;i++)for(int j=0;j<r;j++){A[i][j]=H[idx[i]][idx[j]];A[i][r+j]=i==j;}
 d=1;for(int i=0;i<r;i++){Z p=A[i][i];for(int j=0;j<r;j++)if(i!=j){Z u=A[j][i];for(int l=0;l<2*r;l++)if(i!=l){Z x=p*A[j][l]-u*A[i][l];assert(x%d==0);A[j][l]=x/d;}A[j][i]=0;}d=p;}
 printf("%llu %llu",hi,lo);for(int b=0;b<S;b++)if((good[b/64]>>(b%64)&1) && pc(b&7)==pc((b>>3)&7) && pc((b>>6)&7)==pc((b>>9)&7)){Z y[N]{},v[N]{},e=0;for(int i=0;i<r;i++)y[i]=9*(b>>idx[i]&1)-2;for(int i=0;i<r;i++)for(int j=0;j<r;j++)v[i]+=A[i][j+r]*y[j];bool good=true;for(int i=r;i<N;i++){Z x=0;for(int j=0;j<r;j++)x+=H[idx[i]][idx[j]]*v[j];if(x!=(9*(b>>idx[i]&1)-2)*d)good=false;}for(int i=0;i<r;i++)e+=y[i]*v[i];if(!good||e>28*d)continue;
 int ub=e<=d?99:(int)min(Z(99),27*d/(e-d));if(ub)printf(" %d:0:%d",b,ub);}puts("");}}

