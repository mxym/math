#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <map>
#include <string>
#include <vector>
#include <array>
using namespace std;
int n,lim,adj[10][10],inv[7]={0,1,4,5,2,3,6};
vector<pair<int,int>> edges;long long cnt[20][11][2]={},tot[20]={};vector<array<int,3>> good;
int mod(int a){a%=7;return a<0?a+7:a;}
void inspect(int e){int a[10][10];for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=i==j?5:2-adj[i][j];
 int r=0,d=1;
 auto sw=[&](int i,int j){if(i!=j){for(int k=0;k<n;k++)swap(a[i][k],a[j][k]);for(int k=0;k<n;k++)swap(a[k][i],a[k][j]);}};
 for(;r<n;){int p=r;while(p<n&&!a[p][p])p++;
  if(p==n){int i,j;bool f=false;for(i=r;i<n&&!f;i++)for(j=i+1;j<n&&!f;j++)if(a[i][j])f=true;if(!f)break;i--;j--;
   // Congruence e_i<-e_i+e_j gives diagonal 2a_ij.
   for(int k=0;k<n;k++)a[k][i]=mod(a[k][i]+a[k][j]);for(int k=0;k<n;k++)a[i][k]=mod(a[i][k]+a[j][k]);p=i;}
  sw(r,p);int z=a[r][r];d=mod(d*z);
  for(int i=r+1;i<n;i++){int u=a[i][r]*inv[z]%7;if(u)for(int j=r+1;j<n;j++)a[i][j]=mod(a[i][j]-u*a[r][j]);}
  r++;}
 bool sq=d==1||d==2||d==4;cnt[e][r][sq]++;tot[e]++;
 if(n==6&&r<=4&&(r<4||!sq)){
  int perm[6]={0,1,2,3,4,5};bool found=false;
  do{bool ok=true;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){int pat=(i==0&&(j==1||j==2||j==3))||(i==1&&(j==4||j==5))||(i==2&&j==4)||(i==3&&j==5);if(adj[perm[i]][perm[j]]!=pat)ok=false;}if(ok){found=true;break;}}while(next_permutation(perm,perm+6));if(!found)exit(21);}

}
void rec(int p,int e){inspect(e);if(e==lim)return;for(int i=p;i<(int)edges.size();i++){auto[x,y]=edges[i];adj[x][y]=adj[y][x]=1;rec(i+1,e+1);adj[x][y]=adj[y][x]=0;}}
int main(int argc,char**argv){if(argc!=3)return 2;n=atoi(argv[1]);lim=atoi(argv[2]);if(!((n==8&&lim==7)||(n==7&&lim==11)||(n==6&&lim==15)))return 2;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)edges.emplace_back(i,j);
 rec(0,0);long long num=0,good=0;for(int e=0;e<=lim;e++){num+=tot[e];for(int r=0;r<=n;r++){if(n==8&&r<=6)good+=cnt[e][r][0]+cnt[e][r][1];if(n==7&&r<=4)good+=cnt[e][r][0]+cnt[e][r][1];if(n==6&&(r<=3||r==4))good+=cnt[e][r][0]+(r<4?cnt[e][r][1]:0);}}
 printf("%d %d %lld %lld\n",n,lim,num,good);if(n!=6&&good)return 1;if(n==6&&good!=180)return 1;
}
