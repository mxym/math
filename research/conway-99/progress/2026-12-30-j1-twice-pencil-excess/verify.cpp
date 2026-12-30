#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
int G[14][14],n,limit,inf,hit,total,nn[4][4],mins[4][4];
vector<pair<int,int>> es;
int rank7(){int b[14][14];for(int i=0;i<14;i++)copy(G[i],G[i]+14,b[i]);int r=0;const int inv[]={0,1,4,5,2,3,6};for(int j=0;j<n;j++){int i=r;while(i<n&&!b[i][j])i++;if(i>=n)continue;swap(b[r],b[i]);int z=inv[b[r][j]];for(int l=r+1;l<n;l++)if(b[l][j]){int h=b[l][j]*z%7;for(int k=j;k<n;k++)b[l][k]=(b[l][k]+49-h*b[r][k])%7;}r++;}return r;}
void rec(int st,int i,int j){int r=rank7();nn[i][j]++;mins[i][j]=min(mins[i][j],r);inf=min(inf,r);total++;hit+=r<=6;if(i+2*j==limit)return;
 for(int k=st;k<(int)es.size();k++){auto[a,b]=es[k];G[a][b]=G[b][a]=3;rec(k+1,i+1,j);if(i+2*j+2<=limit){G[a][b]=G[b][a]=2;rec(k+1,i,j+1);}G[a][b]=G[b][a]=4;}
}
int main(){for(int N:{12,13}){n=N;es.clear();int h=N==12?3:5;limit=N==12?1:3;inf=99;hit=total=0;for(int i=0;i<4;i++){fill(nn[i],nn[i]+4,0);fill(mins[i],mins[i]+4,99);};for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=4;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if(i%2==0&&j==i+1&&i<2*h)G[i][j]=G[j][i]=0;else es.push_back({i,j});}rec(0,0,0);for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(nn[i][j])printf("%d %d %d %d %d\n",n,i,j,nn[i][j],mins[i][j]);printf("n %d marked %d total %d minrank %d passingleq6 %d\n",n,h,total,inf,hit);if(hit)return 1;}}

