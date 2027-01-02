#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <bitset>
#include <cassert>
using namespace std;
int X[9], O[9]; int first[][2]={{0,1},{1,2},{3,4},{4,5},{6,7}}, second[][2]={{0,1},{1,2},{3,4},{5,6},{7,8}};
int v1[8],v2[9],P[8],N[9];
int a;
int cnt(int v){return __builtin_popcount((unsigned)v);}
long long totals[3][8][8];
bool step(int n,int m,int* self,int *other,int *row,int cross){
 int i=cross-(4*n+10-4*(14-m));
 if(i<0)return false;
 for(int x=0;x<n;x++){
  int deg=cnt(self[x]), j=4+deg-cnt(row[x]);if(j<0||j>14-m)return false;
  int lim=2*(n-1)-deg-max(0,3*j-i);
  for(int y=0;y<n;y++)if(y!=x)lim-=cnt(self[x]&self[y])+cnt(row[x]&row[y]);
  if(lim<0)return false;
 }
 return true;
}
void assess(){
 int g[17]={},cross=0;
 for(int k=0;k<9;k++){g[8+k]=(N[k]<<8)|X[k];cross+=cnt(X[k]);v2[k]=X[k];}
 for(int k=0;k<8;k++){int r=0;for(int i=0;i<9;i++)r|=((X[i]>>k)&1)<<i;v1[k]=r;g[k]=P[k]|(r<<8);}
 for(int x=0;x<17;x++)for(int y=0;y<x;y++)if(cnt(g[x]&g[y])>2-((g[x]>>y)&1))return;
 int holes[10]={};
 for(int k=0;k<5;k++){
  int m=(1<<first[k][0])|(1<<first[k][1]);
  for(int j=0;j<5;j++){
   int c=cnt(X[second[j][0]]&m)+cnt(X[second[j][1]]&m);
   if(c>2)return;
   if(!c){holes[k]++;holes[5+j]++;}
  }
 }
 for(int h:holes)if(h<1||h>2)return;
 int d=count(holes,holes+5,1);assert(d==count(holes+5,holes+10,1));
 totals[0][a][d]++;
 if(!step(8,9,P,N,v1,cross)||!step(9,8,N,P,v2,cross))return;
 totals[1][a][d]++;
 for(int y=0;y<9;y++)printf("%d ",X[y]);printf("%d %d\n",a,d);
}
void rec(int j){if(j==3){assess();return;}
 int x=3+2*j;
 for(int m=0;m<16;m++)if(cnt(m)<=2){X[x]=O[x]|((m&3)<<6);X[x+1]=O[x+1]|((m>>2)<<6);rec(j+1);}
}
int main(){
 for(auto &ab:first){P[ab[0]]|=1<<ab[1];P[ab[1]]|=1<<ab[0];}
 for(auto &ab:second){N[ab[0]]|=1<<ab[1];N[ab[1]]|=1<<ab[0];}
 long long read=0;
 while(scanf("%d",O)==1){for(int i=1;i<9;i++)assert(scanf("%d",O+i)==1);assert(scanf("%d",&a)==1);
  for(int i=0;i<9;i++)X[i]=O[i];rec(0);read++;}
 fprintf(stderr,"seeds %lld\n",read);
 for(int s=0;s<2;s++)for(int a=0;a<8;a++)for(int d=0;d<8;d++)if(totals[s][a][d])fprintf(stderr,"%d %d %d %lld\n",s,a,d,totals[s][a][d]);
}

