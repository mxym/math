#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <cmath>
#include <chrono>
typedef uint64_t U;
using namespace std;
int K,perm[576][8],can[34][8]; U G0[34],pairmask[3][576][34];
inline bool bad(U* g) {
 for(int i=0;i<34;i++)for(int j=0;j<i;++j)if(__builtin_popcountll(g[i]&g[j])+((g[i]>>j)&1)>2)return true;
 return false;
}
void readperm(int &k,int pm[][8]){
 scanf("%d",&k);for(int i=0;i<k;++i)for(int h=0;h<8;h++)scanf("%d",&pm[i][h]);
}
int main(int argc,char**argv){
 int n,m;for(auto&a:G0){unsigned long long v;scanf("%llu",&v);a=v;}readperm(n,can);readperm(m,perm);
 int fg[3][2]={{0,1},{0,2},{1,2}};
 for(int t=0;t<3;t++)for(int u=0;u<(t?m:n);u++){auto x=t?perm[u]:can[u];for(int j=0;j<8;j++){
 int i=4+10*fg[t][0]+5*(j/4)+j%4,k=4+10*fg[t][1]+5*(j/4)+x[j];
 pairmask[t][u][i]|=1ull<<k;pairmask[t][u][k]|=1ull<<i;}}
 U g[34],g1[34];
 for(int a=0;a<n;a++)for(int b=0;b<m;b++){
  for(int j=0;j<34;j++)g1[j]=G0[j]|pairmask[0][a][j]|pairmask[1][b][j];
  for(int c=0;c<m;c++){
   for(int j=0;j<34;j++)g[j]=g1[j]|pairmask[2][c][j];
   if(!bad(g))printf("v %d %d %d\n",a,b,c);
  }
 }
}
