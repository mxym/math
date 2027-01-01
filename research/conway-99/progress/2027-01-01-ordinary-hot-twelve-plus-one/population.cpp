#include<cstdio>
#include<stdlib.h>
#include<vector>
#include<algorithm>
#include<array>
using namespace std;struct T{int id,e,g,a,b,c,one,two,four,five;};
vector<T>v[2];using V=array<int,8>;V target;T q[12];int m,s,O,amin;long long tot,cut,rH[13][13];
const int K=22;
int w[K][8]={{1,0,0,0,0,0,0,0},{0,1,0,0,0,0,0,0},{0,0,1,0,0,0,0,0},{0,0,0,1,0,0,0,0},{0,0,0,0,1,0,0,0},{0,0,0,0,0,1,0,0},{0,0,0,0,0,0,1,0},{0,0,0,0,0,0,0,1},{1,-1,0,0,0,0,0,0},{1,1,0,0,0,0,0,0},{1,0,-1,0,0,0,0,0},{-2,0,3,0,0,0,0,0},{-1,0,1,0,0,1,0,0},{-2,0,3,0,0,-1,0,0},{0,1,1,0,0,0,0,0},{0,1,-1,0,0,0,0,0},{1,0,0,0,0,1,0,0},{2,0,0,0,0,-1,0,0},{1,0,0,0,0,0,-1,0},{0,0,1,0,0,0,-1,0},{0,1,0,0,0,1,0,0},{0,1,0,0,0,0,1,0}};int low[3000][K],big[3000][K];
void prep(){auto &s=v[1];for(int j=s.size()-1;j>=0;j--){
 auto t=s[j];V u={t.a,t.b,t.c,t.g,t.one,t.two,t.four,t.five};for(int i=0;i<K;i++){int z=0;for(int k=0;k<8;k++)z+=w[i][k]*u[k];low[j][i]=j+1<s.size()?min(z,low[j+1][i]):z;big[j][i]=j+1<s.size()?max(z,big[j+1][i]):z;}}}
void rec(int ix,int st,V rem){for(auto n:rem)if(n<0)return;if(rem[2]<2*(12-ix))return;
 if(ix>=2&&ix<12){int cnt=12-ix;for(int i=0;i<K;i++){int z=0;for(int k=0;k<8;k++)z+=w[i][k]*rem[k];if(z<cnt*low[st][i]||z>cnt*big[st][i])return;}}if(ix==12){for(int n:rem)if(n)return;if(q[0].a+q[1].a<2*m+O-48)return;int out=0,l=0,h=0;for(auto t:q){out+=min(t.b,1+t.e);l+=(t.a==6&&t.b==6&&t.c==4);h+=(t.c>=7);}if(out<O)return;tot++;
  if(l&&h<4)return;int free=m-6*l+l*(l-1)/2,sp=0,mx=0;for(auto t:q)if(t.c<7&&!(t.a==6&&t.b==6&&t.c==4)){sp+=t.a-t.b;mx=max(mx,t.a-t.b);}
  if(free<0||sp>2*free||mx>free)return;cut++;rH[l][h]++;for(auto t:q)printf("%d ",t.id);puts("");return;}
 auto&z=v[ix>=2];for(int j=st;j<(int)z.size();j++){auto t=z[j];q[ix]=t;V d={t.a,t.b,t.c,t.g,t.one,t.two,t.four,t.five},r2=rem;for(int w=0;w<8;w++)r2[w]-=d[w];rec(ix==11?12:ix+1,ix==1?0:j,r2);}}
int main(int ac,char**av){m=atoi(av[1]);s=atoi(av[2]);O=atoi(av[3]);target={4*m,2*m,2*s,2*(61-s-m),2*atoi(av[4]),2*atoi(av[5]),2*atoi(av[6]),2*atoi(av[7])};T t;
while(scanf("%d%d%d%d%d%d%d%d%d%d",&t.id,&t.e,&t.g,&t.a,&t.b,&t.c,&t.one,&t.two,&t.four,&t.five)==10)v[t.e].push_back(t);
prep();rec(0,0,target);fprintf(stderr,"pops %lld %lld\n",tot,cut);for(int i=0;i<=12;i++)for(int j=0;j<=12;j++)if(rH[i][j])fprintf(stderr,"%d %d: %lld\n",i,j,rH[i][j]);}
