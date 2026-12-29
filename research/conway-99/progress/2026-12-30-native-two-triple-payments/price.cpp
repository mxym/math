#include <algorithm>
#include <string>
#include <vector>
#include <cstdio>
#include <set>
#include <array>
#include <cstdint>
#include <cstring>
#include <functional>
using U=uint64_t;
#include <cassert>
using namespace std;using A=array<int,6>;int m7(int x){return (x%7+7)%7;}
 vector<pair<int,int>> O[117649];int ad[343][343],nrm[117649],invv[]={0,1,4,5,2,3,6},pw[]={1,7,49,343,2401,16807,117649};U masks[117649];inline int add6(int a,int b){return ad[a%343][b%343]+343*ad[a/343][b/343];}
int main(int ac,char**av){for(int i=0;i<343;i++)for(int j=0;j<343;j++)for(int t=0;t<3;t++)ad[i][j]+=(i/pw[t]%7+j/pw[t]%7)%7*pw[t];for(int i=1;i<117649;i++){int e=0;while(!(i/pw[e]%7))e++;int m=invv[i/pw[e]%7];for(int t=0;t<6;t++)nrm[i]+=m*(i/pw[t]%7)%7*pw[t];}
 bool tier10=string(av[1])=="r10";int board=-1;FILE*fg=fopen("cubic14.tsv","r"),*fm=fopen("pin14r10.tsv","r");vector<array<int,14>>gs;array<int,14>gg;while(fscanf(fg,"%d",&gg[0])==1){for(int i=1;i<14;i++)fscanf(fg,"%d",&gg[i]);gs.push_back(gg);}int ix,M[14],hist[5]={};while(fscanf(fm,"%d",&ix)==1){for(auto&x:M)fscanf(fm,"%d",&x);auto g=gs[ix];int B[14][14],P[14],rr=0;vector<pair<int,int>>H,Q;for(int i=0;i<14;i++)for(int j=0;j<14;j++){int h=g[i]>>(13-j)&1;B[i][j]=i==j?6:M[i]==j?4:h?6:0;if(i<j){if(h)H.emplace_back(i,j);else if(M[i]!=j)Q.emplace_back(i,j);}}
 for(int j=0;j<14;j++){int i=rr;while(i<14&&!B[i][j])i++;if(i==14)continue;for(int k=0;k<14;k++)swap(B[i][k],B[rr][k]);int inv=1;while(B[rr][j]*inv%7!=1)inv++;for(int k=0;k<14;k++)B[rr][k]=B[rr][k]*inv%7;for(int t=0;t<14;t++)if(t!=rr&&B[t][j]){int a=7-B[t][j];for(int k=0;k<14;k++)B[t][k]=(B[t][k]+a*B[rr][k])%7;}P[rr++]=j;}
 board++;if(tier10?rr!=10:board!=atoi(av[1]))continue;int K[6][14]{},D=0;for(int i=0;i<14;i++){bool piv=find(P,P+rr,i)!=P+rr;if(!piv){K[D][i]=1;for(int j=0;j<rr;j++)K[D][P[j]]=m7(-B[j][i]);D++;}}A e[21],u{};for(int j=0;j<D;j++){for(int i=0;i<14;i++)u[j]+=K[j][i];for(int i=0;i<21;i++)e[i][j]=K[j][H[i].first]+K[j][H[i].second];}

 for(auto&v:O)v.clear();memset(masks,0,sizeof(masks));vector<pair<int,int>> options[63];int idx[63],forb[63];A target[63];for(int t=0;t<63;t++){auto [i,j]=Q[t];for(int f=0;f<D;f++)target[t][f]=m7(u[f]-3*(K[f][i]+K[f][j]));forb[t]=(1<<i)|(1<<j)|(1<<M[i])|(1<<M[j]);}
 for(int a=0;a<21;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++){int ons=0,du=0;bool good=true;for(int l:{a,b,c,d}){int mask=(1<<H[l].first)|(1<<H[l].second);if(du&mask){good=false;break;}du|=ons&mask;ons|=mask;}if(!good)continue;A sig{};for(int j=0;j<D;j++)sig[j]=(e[a][j]+e[b][j]+e[c][j]+e[d][j])%7;
 for(int t=0;t<63;t++)if(!(du&forb[t])){int z=0;for(int j=D-1;j>=0;j--)z=7*z+m7(target[t][j]-sig[j]);if(tier10&&z)continue;z=nrm[z];int su=0;for(int j=0;j<D;j++)su+=z/pw[j]%7;assert(su%7==0);int F=(1<<a)|(1<<b)|(1<<c)|(1<<d);O[z].push_back({t,F});masks[z]|=1ULL<<t;}}
int a=0,b=0,once=0;while(tier10?once++==0:scanf("%d%d",&a,&b)==2){vector<int>lines{0};if(b)lines.push_back(b);int v=a;for(int j=0;j<(tier10?0:b?7:1);j++){lines.push_back(v);v=add6(v,b);}vector<vector<int>>options(63);for(int z:lines)for(auto [t,F]:O[z])options[t].push_back(F);if(ac>2){int maxit=atoi(av[2]);vector<int>rhs(525,0);int ri[21][21]{};for(int i=0,q=315;i<21;i++)for(int j=0;j<i;j++)ri[i][j]=q++;
for(int i=0;i<21;i++){rhs[i]=12;for(int j=0;j<14;j++)rhs[21+21*j+i]=2-(j==H[i].first||j==H[i].second)-(M[j]==H[i].first||M[j]==H[i].second);for(int k=0;k<i;k++)rhs[ri[i][k]]=2-(H[i].first==H[k].first||H[i].first==H[k].second||H[i].second==H[k].first||H[i].second==H[k].second);}
using Cc=array<short,18>;vector<Cc>cs[63];for(int t=0;t<63;t++){auto [x,y]=Q[t];for(int F:options[t]){Cc z;int n=0;for(int w=F;w;w&=w-1){int h=__builtin_ctz(w);z[n++]=h;z[n++]=21+x*21+h;z[n++]=21+y*21+h;for(int v=F&((1<<h)-1);v;v&=v-1)z[n++]=ri[h][__builtin_ctz(v)];}assert(n==18);cs[t].push_back(z);}}
vector<int>y(525,0);int step=0;long long m=0;for(step=0;step<maxit;step++){vector<int>g(rhs);for(int&z:g)z=-z;m=0;for(int i=0;i<525;i++)m-=(long long)y[i]*rhs[i];for(int t=0;t<63;t++){int k=-1;long long v=1LL<<60;for(int q=0;q<(int)cs[t].size();q++){long long z=0;for(int h:cs[t][q])z+=y[h];if(z<v){v=z;k=q;}}if(k<0){m=1LL<<50;break;}m+=v;for(int h:cs[t][k])g[h]++;}if(m>0)break;long long n=0;for(int v:g)n+=(long long)v*v;if(!n)break;long long tau=max(1LL,(100000-m)/n);for(int h=0;h<525;h++){long long ny=y[h]+tau*g[h];if(ny<=-100000000||ny>=100000000)return 2;y[h]=ny;}}printf("%d %d %d %d %lld\n",board,a,b,step,m);}
else{printf("%d %d %d\n",board,a,b);for(int t=0;t<63;t++){printf("%d %d",Q[t].first,Q[t].second);for(int F:options[t])printf(" %d",F);puts("");}}}
 fflush(stdout);
 }}
