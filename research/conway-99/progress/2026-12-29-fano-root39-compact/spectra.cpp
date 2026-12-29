#include <cstdio>
#include <cstdint>
#include <cassert>
#include <algorithm>
#include <map>
#include <tuple>
using namespace std;using I=__int128;using U=unsigned long long;
int Z[39][39],A[39][39],K[2][10][10],be[2],ec[10][10];void edge(int a,int b){A[a][b]=A[b][a]=1;}
void setup(U m){for(auto& row:A)fill(row,row+39,0);int e=0,t=0;for(int j=0;j<10;j++)for(int i=0;i<j;i++){int b=(m>>t++)&1;ec[i][j]=ec[j][i]=b;if(b){edge(14+e,29+i);edge(14+e,29+j);e++;}}assert(e==15);for(int i=0;i<7;i++)for(int j=0;j<7;j++){int d=(j-i+7)%7;if(d!=0&&d!=1&&d!=3)edge(i,7+j);}
 int bs[10]={2,4,5,6,0,0,1,1,3,3};for(int i=0;i<10;i++){edge(0,29+i);edge(7+bs[i],29+i);}edge(34,35);edge(36,37);edge(33,38);}
int spectrum(int h){I S[9][9];for(int i=0;i<10;i++){int sm=0;for(int j=0;j<10;j++){int y=K[h][i][j]+ec[i][j]*be[h];if(i<9&&j<9)S[i][j]=y;sm+=y;}assert(sm==0);}
 I p=1;for(int k=0;k<9;k++){int v=-1;for(int i=k;i<9;i++){if(S[i][i]<0)return -1;if(S[i][i]>0)v=i;}if(v<0){for(int i=k;i<9;i++)for(int j=k;j<9;j++)if(S[i][j])return -1;return k;}if(v!=k){for(int i=0;i<9;i++)swap(S[k][i],S[v][i]);for(int i=0;i<9;i++)swap(S[i][k],S[i][v]);}
 I q=S[k][k];for(int i=k+1;i<9;i++)for(int j=i;j<9;j++){I t=S[i][j]*q-S[i][k]*S[j][k];assert(t%p==0);S[i][j]=S[j][i]=t/p;}p=q;}return 9;}
int r7(){int inv[]={0,1,4,5,2,3,6};for(int i=0;i<39;i++)for(int j=0;j<39;j++)Z[i][j]=(27*(i==j)+15-9*A[i][j])%7;int r=0;for(int j=0;j<39;j++){int v=r;while(v<39&&!Z[v][j])++v;if(v==39)continue;if(v!=r)for(int l=j;l<39;l++)swap(Z[v][l],Z[r][l]);int a=inv[Z[r][j]];for(int i=r+1;i<39;i++)if(Z[i][j]){int c=7-(Z[i][j]*a)%7;for(int l=j+1;l<39;l++)Z[i][l]=(Z[i][l]+c*Z[r][l])%7;Z[i][j]=0;}r++;}return r;}
int main(){FILE*f=fopen("bases.txt","r");assert(f);for(int h=0;h<2;h++){int d=h?11:3;assert(fscanf(f,"%d",&be[h])==1&&be[h]%d==0);be[h]/=d;for(auto&r:K[h])for(auto&x:r){assert(fscanf(f,"%d",&x)==1&&x%d==0);x/=d;}}fclose(f);U m;map<tuple<int,int,int>,int>cts;while(scanf("%llu",&m)==1){setup(m);int x=spectrum(0),y=spectrum(1),z=r7();cts[{x,y,z}]++;printf("%llu %d %d %d\n",m,x,y,z);}for(auto &v:cts){int x,y,z;tie(x,y,z)=v.first;fprintf(stderr,"S %d %d %d count %d\n",x,y,z,v.second);}}

