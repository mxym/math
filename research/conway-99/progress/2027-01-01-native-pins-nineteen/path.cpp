#include<cstdio>
#include<cstdlib>
#include<cstdint>
#include<algorithm>
using namespace std;
int t[8][4]={{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1},{2,1,1,2},{1,2,2,1},{0,1,1,0},{1,0,0,1}};
int val[8]={1,-1,-1,1,2,-2,4,-4};
int G[32][32],A[32][32],ext[32],mx,L;long long stage[32],cyc[32];
int v(int i,int j,int s,int u){if(i>j){swap(i,j);swap(s,u);}return i==j?s==u:t[G[i][j]][2*s+u];}
int mod7(int x){int a=x%7;return a<0?a+7:a;}
bool checkrank(int x,int y){
 if(y-x<5)return true;int B[32][32],n=y-x+1;for(int i=0;i<n;i++)for(int j=0;j<n;j++)B[i][j]=A[i+x][j+x];
 static int inv[]={0,1,4,5,2,3,6};
 int r=0,d=1;
 for(int j=0;j<n;j++){int k=r;while(k<n&&!B[k][j])k++;if(k==n)continue;
 if(k!=r){for(int i=j;i<n;i++)swap(B[k][i],B[r][i]);d=7-d;}
 int z=B[r][j];d=d*z%7;for(k=r+1;k<n;k++){int coeff=B[k][j]*inv[z]%7;if(coeff){for(int a=j+1;a<n;a++)B[k][a]=mod7(B[k][a]-coeff*B[r][a]);}}
 if(++r==7)return false;
 }
 return !(n==6&&r==6&&(d==3||d==5||d==6));
}
void col(int i,int j);
void go(int n){stage[n]++;if(n>=5 && L&&n==L){
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int h=(i+n-1)%n,k=(j+n-1)%n;
 if((v(i,j,0,0)+v(h,k,1,1)-v(h,j,1,0)-v(i,k,0,1)-2)%3)return;}
 cyc[n]++;printf("M ");for(int x=0;x<n;x++)for(int y=0;y<x;y++)printf("%d",G[y][x]);puts("");return;}if(n>=mx){printf("W ");for(int x=0;x<n;x++)for(int y=0;y<x;y++)printf("%d",G[y][x]);puts("");return;}col(n-1,n);}
void col(int i,int j){
 if(i<0){go(j+1);return;}
 int d=j-i,rv=L?L-d:100,nbr=min(d,rv);int allowed=(nbr==1?128:nbr==2?(1<<(d==2?1:2)):nbr==3?(16|(1<<(d==3?2:1))):255);
 if(L&&d==rv){if(d==3)allowed=16;if(d==2)allowed=0;}
 for(int c=0;c<8;c++)if((allowed>>c)&1){
  if(c>=6&&nbr!=1){
   if((L||i!=0)&&ext[i]||(L||j+1!=mx)&&ext[j])continue;
   bool ok=true;
   // current known strong i/j-neighbours; reject paths with two or three strong edges
   for(int a=0;a<j&&ok;a++)if(a!=i&&G[min(i,a)][max(i,a)]>=6){
    for(int b=i+1;b<j;b++)if(G[b][j]>=6&&(b==a||G[min(a,b)][max(a,b)]>=6)){ok=false;break;}}
   if(!ok)continue;
  }
  G[i][j]=c;A[i][j]=A[j][i]=mod7(val[c]);
  if(i+1<j && (v(i+1,j,0,0)+v(i,j-1,1,1)-v(i,j,1,0)-v(i+1,j-1,0,1)-2)%3)continue;
  if(!checkrank(i,j))continue;
  int e=c>=6&&nbr!=1;ext[i]+=e;ext[j]+=e;col(i-1,j);ext[i]-=e;ext[j]-=e;
 }
}
int main(int ac,char**av){mx=atoi(av[1]);L=ac==3?mx:0;go(1);
 for(int i=1;i<=mx;i++)printf("%d %lld %lld\n",i,stage[i],cyc[i]);}
