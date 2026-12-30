#include <algorithm>
#include <cstdio>
#include <cassert>
#include <numeric>
using namespace std;using L=unsigned long long;using I=__int128_t;using U=__uint128_t;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int main(){L a,b;while(scanf("%llu%llu",&a,&b)==2){U g=U(a)<<64|b;int H[16][16],ind[16];I Z[16][16];iota(ind,ind+16,0);
 for(int i=0;i<16;i++)for(int j=0;j<16;j++)Z[i][j]=H[i][j]= i==j?22:(g>>pos(i,j)&1)?-5:4;
 I dd=1;int r=0;for(int i=0;i<16;i++){int j=i;while(j<16&&!Z[j][j])j++;if(j==16)break;assert(i<13);if(j!=i){for(int k=0;k<16;k++)swap(Z[k][j],Z[k][i]);for(int k=0;k<16;k++)swap(Z[i][k],Z[j][k]);swap(ind[j],ind[i]);}
 I p=Z[i][i];assert(p>0);for(int k=i+1;k<16;k++)for(int l=i+1;l<16;l++){I v=Z[k][l]*p-Z[k][i]*Z[i][l];assert(v%dd==0);Z[k][l]=v/dd;}dd=p;r++;}
 assert(r==13);I A[13][26]{};for(int j=0;j<13;j++)for(int k=0;k<13;k++){A[j][k]=H[ind[j]][ind[k]];A[j][k+13]=j==k;}dd=1;for(int j=0;j<13;j++){I p=A[j][j];for(int k=0;k<13;k++)if(k!=j){I z=A[k][j];for(int l=0;l<26;l++)if(l!=j){I v=A[k][l]*p-z*A[j][l];assert(v%dd==0);A[k][l]=v/dd;}A[k][j]=0;}dd=p;}
 static I V[8192][13];int hit=0;printf("%llu %llu",a,b);
 for(int m=0;m<8192;m++){I e=0;for(int k=0;k<13;k++){I w=0;if(!m)for(int l=0;l<13;l++)w-=5*A[k][l+13];else w=V[m&(m-1)][k]+9*A[k][__builtin_ctz(m)+13];V[m][k]=w;e+=w*((m>>k&1)?4:-5);}
 if(e!=22*dd)continue;bool good=true;int key=0;for(int j=0;j<16&&good;j++){I v=0;for(int k=0;k<13;k++)v+=V[m][k]*H[j][ind[k]];if(v==-5*dd)key|=1<<j;else if(v!=4*dd)good=false;}
 if(good){hit++;printf(" %d",key);}}
 printf("\n");}}
