// Zhang, Yongxian. Intermediate exact integer site test for a 9-dimensional residual.
#include <algorithm>
#include <cstdio>
#include <cassert>
#include <cmath>
#include <vector>
using namespace std;using ll=long long;using W=__int128_t;
int r,P[9],m,n,e,f,Q,v[9],o[9][15],sz[9];ll d[10],A[10][9][9],sf;
bool square(W w){assert(w>=0);W z=(ll)sqrtl((long double)w);while(z*z>w)--z;while((z+1)*(z+1)<=w)++z;return z*z==w;}
void go(int j){for(int i=0;i<sz[j];i++){v[j]=o[j][i];W t=(W)Q*d[j+1];for(int k=0;k<=j;k++)for(int s=0;s<=j;s++)t-=(W)v[k]*v[s]*A[j+1][k][s];if(t<0)continue;if(j+1<r){go(j+1);continue;}if((r==9||m==3&&n==3)&&t)continue;if(r==8&&!square(t*sf)&&!square(t*sf*7))continue;printf("%d %d %d %d",m,n,e,f);for(int k=0;k<r;k++)printf(" %d",v[k]);puts("");}}
int main(int argc,char**argv){assert(scanf("%d%lld",&r,&sf)==2);for(int j=0;j<r;j++)assert(scanf("%d",P+j)==1);for(int s=1;s<=r;s++){assert(scanf("%lld",&d[s])==1);for(int i=0;i<s;i++)for(int j=0;j<s;j++)assert(scanf("%lld",&A[s][i][j])==1);}for(m=0;m<=6;m++)for(n=0;n<=8;n++){Q=11200-1800*(m+n)+72*m*m+75*n*n;if(Q<0||argc>1&&(m!=3||n!=3))continue;for(e=-1;e<=1;e+=2)for(f=-1;f<=1;f+=2){for(int k=0;k<r;k++){int a=(P[k]&1)?-e:e,b=(P[k]&2)?-f:f;vector<int>O;for(int h=0;h<2;h++)for(int i=0;i<=min(3,m);i++)for(int j=0;j<=min(3,n);j++){if(h&&(a>0&&i||b>0&&j||i+j>4)||!h&&(a>0&&i>2||b>0&&j>2)||a>0&&b>0&&i*j)continue;int z=400-3600*h-1800*(a*i+b*j)+216*a*m+225*b*n;if((ll)z*z<=1723*Q)O.push_back(z);}sort(O.begin(),O.end());O.erase(unique(O.begin(),O.end()),O.end());assert(O.size()<15);sz[k]=O.size();copy(O.begin(),O.end(),o[k]);}go(0);}}}
