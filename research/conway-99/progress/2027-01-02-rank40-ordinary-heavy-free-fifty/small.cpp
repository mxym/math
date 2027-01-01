#include <cstdio>
#include <iostream>
#include <sstream>
#include <fstream>
#include <vector>
#include <array>
#include <map>
#include <cassert>
#include <algorithm>
using namespace std;int extra;int p=101;using M=array<array<int,25>,25>;M N; int md(int x){return (x%101+101)%101;}int inv[101];int cf(int i,int w){return md((i==24?1-w:2-w)*inv[i==24?2*(w+1):w+2]);}
int rk(M a,int n,int cap=25){int r=0;for(int j=0;j<n;j++){int h=r;while(h<n&&!md(a[h][j]))h++;if(h==n)continue;swap(a[h],a[r]);int q=inv[md(a[r][j])];for(int i=r+1;i<n;i++)if(md(a[i][j])){int v=md(q*a[i][j]);for(int l=j;l<n;l++)a[i][l]=md(a[i][l]-v*a[r][l]);}if(++r==cap)break;}return r;}
vector<int> J;int sa,sb,wa,wb,rankJ,wt[25];long long nodes=0,checks=0,passed=0;
void pop(int t,int rem,int np,int nn){int m=J.size();if(rem<0||np+m-t<rankJ||nn+m-t+2<rankJ)return;
if(t==m){if(rem)return;checks++;M a{};for(int i=0;i<m;i++)for(int j=0;j<=i;j++){int s=0;for(int k=0;k<m;k++)s+=cf(J[k],wt[k])*N[J[i]][J[k]]*N[J[k]][J[j]];a[i][j]=a[j][i]=md(s);}if(rk(a,m,3)<=2){passed++;printf("keep ");for(int i=0;i<m;i++)printf("%d:%d ",J[i],wt[i]);puts("");}return;}
int i=J[t],base=i==24?1:2;
int lo=i==sa?wa:i==sb?wb:0,hi=i==sa?wa:i==sb?wb:31;
for(int w=lo;w<=min(hi,rem);w++)if(w!=base){wt[t]=w;pop(t+1,rem-w,np+(w<base),nn+(w>base));}}
void run(int a,int b,int live,int x,int y){
 sa=a;sb=b;wa=x;wb=y;int v=live;
 while(true){int m=(__builtin_popcount((unsigned)v)+2);
 J={a,b};for(int k=0;k<25;k++)if((v>>k)&1)J.push_back(k);M n{};
 for(int i=0;i<m;i++)for(int j=0;j<m;j++)n[i][j]=N[J[i]][J[j]];
 rankJ=rk(n,m);if(2*rankJ-m<=2){nodes++;int target=extra;for(int w:J)target+=(w==24?1:2);pop(0,target,0,0);}
 if(!v)break;v=(v-1)&live;}}
int main(int argc,char**argv){assert(argc==2);extra=atoi(argv[1]);assert(extra==1||extra==2);for(int i=1;i<101;i++)for(int j=1;j<101;j++)if((i*j)%101==1)inv[i]=j;for(int i=0;i<25;i++)for(int j=0;j<25;j++){int x;assert(scanf("%d",&x)==1);N[i][j]=(i==j?(i==24?14:7):0)-x;}
map<array<int,3>,int> dx;ifstream f("patch.log");string l;while(getline(f,l)){istringstream ss(l);int a,b,r,dim,n;ss>>a>>b>>r>>dim>>n;int v=0,k;while(ss>>k)v|=1<<k;assert(__builtin_popcount((unsigned)v)==n);dx[{a,b,r}]=v;}
for(int b:{1,2,4,7,18})for(int u:{0,1})for(int w=3;w<=31;w++){int r=md(cf(b,w)*inv[cf(0,u)]);if(r==100)continue;int live=dx.at({0,b,r})&((1<<24)-1);assert(__builtin_popcount((unsigned)live)<=8);run(0,b,live,u,w);}
for(int a:{0,24}){int b=24-a;for(int u=0;u<(a==24?1:2);u++)for(int w=(b==24?2:3);w<=31;w++)run(a,b,(1<<7)|(1<<18),u,w);}
printf("nodes %lld tested %lld kept %lld\n",nodes,checks,passed);}
