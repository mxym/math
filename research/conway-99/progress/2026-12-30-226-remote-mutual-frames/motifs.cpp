#include <cstdio>
#include <cstring>
#include <algorithm>
#include <vector>
using namespace std;
int main(){int n=7;int p[21],q[21],zz=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)p[zz]=i,q[zz++]=j;
int mi[22][12];for(auto&row:mi)for(int&k:row)k=10000;
for(int m=0;m<(1<<21);++m){int w=__builtin_popcount((unsigned)m);int a[7]={};for(int j=0;j<21;j++)if(~m>>j&1){a[p[j]]|=1<<q[j];a[q[j]]|=1<<p[j];}
int tr=0,dia=0,b3=0,ac2=0,ac3=0,u7=0,fan=0,book=0,co=0;
for(int i=0;i<7;i++)for(int j=i+1;j<7;j++){int k=__builtin_popcount((unsigned)(a[i]&a[j]));if((a[i]>>j)&1){tr+=k;dia+=k*(k-1)/2;b3+=k*(k-1)*(k-2)/6;book=max(book,k);}ac2+=k*(k-1)/2;ac3+=k*(k-1)*(k-2)/6;co=max(co,k);}
int am[8]={};for(int s=0;s<128;s++){int k=__builtin_popcount((unsigned)s);int e=0;for(int i=0;i<7;i++)if(s>>i&1)e+=__builtin_popcount((unsigned)(a[i]&s));am[k]=max(am[k],e/2);}
int x[12]={tr/3,dia,b3,book,ac3,co,am[4],am[5],am[6],0,0,0};for(int k=0;k<9;k++)mi[w][k]=min(mi[w][k],x[k]);}
for(int j=0;j<22;j++){printf("%d",j);for(int k=0;k<9;k++)printf(" %d",mi[j][k]);puts("");}}
