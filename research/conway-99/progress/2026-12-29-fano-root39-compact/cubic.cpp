#include <cstdio>
#include <vector>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cassert>
using namespace std;
using U=uint64_t;
int idx[10][10],perm[24][10],pg,forb[10],deg[10],H[7],JH[7];
U table[24][5][512],NS;int n,nrep;
bool in(int i,int j){int k=(j-i+7)%7;return k!=0&&k!=1&&k!=3;}
int f0(int w){return (w<4?-1:(w^1));}
int f1(int w){if (w<4)return -1;int x=w-4;return 4+((x%2?x+1:x+5)%6);}
int B[10]={2,4,5,6,0,0,1,1,3,3};
void setup(){
 int u=0;for(int j=0;j<10;j++)for(int i=0;i<j;i++)idx[i][j]=idx[j][i]=u++;
 for(int i=0;i<10;i++){forb[i]=1<<i;if(i>=4){forb[i]|=1<<f0(i);forb[i]|=1<<f1(i);}}
 array<int,7> pi={0,1,2,3,4,5,6};do{
  bool ok=true;
  for(int i=0;i<7;i++){int c=0;for(int j=0;j<7;j++){bool y=true;for(int k=0;k<7;k++)if(in(i,k)!=in(j,pi[k]))y=false;if(y && (i!=0||j==0))c++;} if(c!=1){ok=false;break;}}
  if(!ok)continue;
  for(int i=0;i<10;i++){int j=-1;for(int t=0;t<10;t++)if((i<4)==(t<4)&&B[t]==pi[B[i]]&&(i<4||B[f1(t)]==pi[B[f1(i)]]))j=t;assert(j>=0);perm[pg][i]=j;}
  pg++;
 }while(next_permutation(pi.begin(),pi.end()));assert(pg==24);
 for(int g=0;g<pg;g++)for(int k=0;k<5;k++)for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)if(idx[i][j]/9==k)for(int x=0;x<512;x++)if(x&(1<<(idx[i][j]%9)))table[g][k][x]|=1ull<<idx[perm[g][i]][perm[g][j]];
 for(int i=0;i<4;i++)for(int j=0;j<i;j++)NS|=1ull<<idx[i][j];
}
void accept(U m){n++;int M=__builtin_popcountll(m&NS);H[M]++;for(int g=1;g<pg;g++){U w=0,q=m;for(int k=0;k<5;k++,q>>=9)w|=table[g][k][q&511];if(w<m)return;}printf("%llu\n",(unsigned long long)m);nrep++;JH[M]++;}
void rec(int i,U m);
void pick(int i,int start,int need,U m){if(!need){rec(i+1,m);return;}for(int j=start;j<=10-need;j++)if(deg[j]<3&& !(forb[i]&(1<<j))){deg[j]++;pick(i,j+1,need-1,m|(1ull<<idx[i][j]));deg[j]--;}}
void rec(int i,U m){if(i==10){accept(m);return;}pick(i,i+1,3-deg[i],m);}
int main(){setup();rec(0,0);fprintf(stderr,"labels %d quotient %d\n",n,nrep);for(int i=0;i<=6;i++)fprintf(stderr,"M%d %d %d\n",i,H[i],JH[i]);}

