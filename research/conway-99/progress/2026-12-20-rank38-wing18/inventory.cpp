#include <array>
#include <map>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <numeric>
#include <cassert>
using namespace std;
using P=array<int,6>;using T=array<int,4>;
int c[720][720],inv[720],mi[720],ip[15],conjugate_id[720][720];vector<P> ps;map<P,int> ids;
T tr(T v,int k){auto [a,b,f,p]=v;if(k==5)return {b,f,mi[conjugate_id[inv[p]][ip[a]]],p};if(k==6)return {a,mi[conjugate_id[p][ip[f]]],mi[conjugate_id[p][ip[b]]],inv[p]};P x=ps[0];swap(x[k],x[k+1]);int q=ids[x];return {mi[conjugate_id[q][ip[a]]],mi[conjugate_id[q][ip[b]]],mi[conjugate_id[q][ip[f]]],conjugate_id[q][p]};}
int enc(T v){return ((v[0]*15+v[1])*15+v[2])*720+v[3];}
int G[18],E[27][2]; int countbits(int x){return __builtin_popcount(x);}
bool conn(int e1=-1,int e2=-1){int seen=0,p=1;while(p){int u=__builtin_ctz(p);p^=1<<u; if(seen>>u&1)continue;seen|=1<<u;int x=G[u];for(int e :{e1,e2}) if(e>=0&& (E[e][0]==u||E[e][1]==u))x&=~(1<<(E[e][0]^E[e][1]^u));p|=x&~seen;}return countbits(seen)==18;}
int rank7(int m[18][18]){int k=0;int div[7]={0,1,4,5,2,3,6}; for(int j=0;j<18;j++){int r=k;while(r<18&&!m[r][j])r++;if(r==18)continue;for(int i=0;i<18;i++)swap(m[k][i],m[r][i]);int s=div[m[k][j]];for(int l=j;l<18;l++)m[k][l]=m[k][l]*s%7;for(int i=k+1;i<18;i++){int d=m[i][j];for(int l=j;l<18;l++)m[i][l]=(m[i][l]-d*m[k][l]+42)%7;}k++;}return k;}
int main(){P p; iota(p.begin(),p.end(),0);int nm=0;do{int id=ps.size();ids[p]=id;ps.push_back(p);bool yes=true;for(int i=0;i<6;i++)yes&=p[i]!=i&&p[p[i]]==i;if(yes){mi[id]=nm;ip[nm++]=id;}}while(next_permutation(p.begin(),p.end()));assert(nm==15);
for(int i=0;i<720;i++)for(int j=0;j<720;j++){P q;for(int s=0;s<6;s++)q[s]=ps[i][ps[j][s]];c[i][j]=ids[q];if(!c[i][j])inv[i]=j;}for(int i=0;i<720;i++)for(int j=0;j<720;j++)conjugate_id[i][j]=c[i][c[j][inv[i]]];
vector<bool> seen(15*15*15*720);for(int a=0;a<15;a++)for(int b=0;b<15;b++)for(int z=0;z<15;z++)for(int pi=0;pi<720;pi++){T v={a,b,z,pi};if(seen[enc(v)])continue;
vector<T>q={v};seen[enc(v)]=1;for(int k=0;k<int(q.size());k++)for(int j=0;j<7;j++){T h=tr(q[k],j);int id=enc(h);if(!seen[id]){seen[id]=1;q.push_back(h);}}
fill(G,G+18,0);auto Eadd=[&](int a,int b){G[a]|=1<<b;G[b]|=1<<a;};for(int i=0;i<6;i++){for(int h=0;h<3;h++)Eadd(h*6+i,h*6+ps[ip[v[h]]][i]);Eadd(i,6+i);Eadd(6+i,12+i);Eadd(12+i,ps[pi][i]);}
if(!conn())continue;bool ok=true;int ne=0;int L[18][18]={};for(int i=0;i<18;i++){L[i][i]=3;for(int j=0;j<i;j++){int e=(G[i]>>j)&1;ok&=countbits(G[i]&G[j])+(i/6==j/6)<=2-e;if(e){E[ne][0]=i;E[ne++][1]=j;L[i][j]=L[j][i]=6;}}}
if(!ok)continue;assert(ne==27);int cut=3;for(int i=0;i<27&&cut==3;i++)for(int j=0;j<i;j++)if(!conn(i,j)){cut=2;break;}
int fixed=0;for(int i=0;i<6;++i)fixed+=ps[pi][i]==i; int d=17-rank7(L);printf("%d %d %d %d %d %d %d %d ",a,b,z,pi,int(q.size()),cut,d,fixed);for(int i=0;i<18;i++)printf("%05x ",G[i]);puts("");}}
