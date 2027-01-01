#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
const int p=101;int md(int x){return (x%p+p)%p;}
int main(int argc,char**argv){int n=25,k=atoi(argv[1]);int a[25][25];for(int i=0;i<n;i++)for(int j=0;j<n;j++){int q;if(scanf("%d",&q)!=1)return 2;a[i][j]=(i==j?(i==24?14:7):0)-q;}
vector<array<int,3>> L;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(k==2)L.push_back({j,i,0});else for(int h=0;h<j;h++)L.push_back({h,j,i});
int m=L.size();vector<vector<unsigned char>> b(m,vector<unsigned char>(m));
int zeros=0;
for(int i=0;i<m;i++)for(int j=0;j<=i;j++){
auto [u,v,w]=L[i];auto [x,y,z]=L[j];int t=a[u][x]*a[v][y]-a[u][y]*a[v][x];if(k==3)t=t*a[w][z]+a[u][y]*a[v][z]*a[w][x]+a[u][z]*a[v][x]*a[w][y]-a[u][x]*a[v][z]*a[w][y]-a[u][z]*a[v][y]*a[w][x];
if(t==0&&i==j)zeros++;
t=md(t);b[i][j]=b[j][i]=md(t*t);}
printf("comp%d %d zeros %d\n",k,m,zeros);fflush(stdout);
unsigned char tbl[p][p];for(int i=0;i<p;i++)for(int j=0;j<p;j++)tbl[i][j]=md(i*j);
vector<int> piv;int r=0;for(int j=0;j<m;j++){int h=r;while(h<m&&!b[h][j])h++;if(h==m)continue;piv.push_back(j);swap(b[h],b[r]);int iv=1;while(tbl[iv][b[r][j]]!=1)iv++;for(int i=r+1;i<m;i++)if(b[i][j]){auto*z=tbl[tbl[iv][b[i][j]]];for(int t=j;t<m;t++){int u=(int)b[i][t]-z[b[r][t]];b[i][t]=u<0?u+p:u;}}r++;}
printf("rank %d of %d\n",r,m);fflush(stdout);
vector<int> free,leading(m);for(int j:piv)leading[j]=1;for(int j=0;j<m;j++)if(!leading[j])free.push_back(j);
vector<vector<unsigned char>> Z(m,vector<unsigned char>(free.size()));
for(int i=0;i<free.size();i++)Z[free[i]][i]=1;
for(int i=r-1;i>=0;i--){int j=piv[i],iv=1;while(tbl[iv][b[i][j]]!=1)iv++;
 vector<int> acc(free.size());for(int l=j+1;l<m;l++)if(b[i][l])for(int t=0;t<free.size();t++)acc[t]+=b[i][l]*Z[l][t];
 for(int t=0;t<free.size();t++)Z[j][t]=md(-iv*md(acc[t]));}
FILE*f=fopen("C25-null3.bin","wb");for(auto &w:Z)fwrite(w.data(),1,w.size(),f);fclose(f);
f=fopen("C25-null3.txt","w");int co=0;for(int i=0;i<m;i++)if(!any_of(Z[i].begin(),Z[i].end(),[](unsigned char v){return v!=0;})){auto[a,b,c]=L[i];fprintf(f,"%d %d %d\n",a,b,c);co++;}fclose(f);printf("coloops %d of %d\n",co,m);}
