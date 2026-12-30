#include <cassert>
#include <iostream>
#include <cstring>
#include <bitset>
#include <tuple>
#include <cstdio>
#include <vector>
#include <array>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <map>
#include <algorithm>
#include <numeric>
#include <fstream>
using namespace std;using M=unsigned long long;int bc(M m){return __builtin_popcountll(m);}int val[99][3],r[99],L,n=0,per[99][99],W[4][10],F[16],nf,nwing[4],hf[4];int want(int u,int k){return (val[u][1]>>k)&1;}int cnb(int u,int v){return (val[u][0]&val[v][0])!=0;}int ev[16][6]; struct Op{M w;int pair[4],p,t;};map<int,vector<Op>> bank[16];vector<unsigned> wh[40]; int cnt=0; unsigned pbit;
void load(){scanf("%d",&L);while(n<99){int m,x,y,z;scanf("%d%d%d%d",&m,&x,&y,&z);while(m--){val[n][0]=x;val[n][1]=y;val[n][2]=z;n++;}}for(int i=0;i<n;i++)for(int j=0;j<n;j++)scanf("%d",&per[i][j]);for(int i=8;i<n;i++){if(val[i][0]){int q=__builtin_ctz(val[i][0]);W[q][nwing[q]++]=i;}else if(val[i][1])F[nf++]=i;}for(int c=0;c<4;c++)if(nwing[c]!=10)abort();if(nf<10||nf>15)abort();}
int os[10],ow[99],nof[10],fo[16],ng[10],nO;int ff2,rootF[10],FFO[1<<15],PW,owb[4][10];
struct Budget{int m,mc,k,P;}; vector<int>allowed[10][1024];
int enc(int a[5]){int k=0;for(int i=0;i<5;i++){if(a[i]<0||a[i]>=8)return -1;k|=a[i]<<(3*i);}return k;}
int bits(int x){return __builtin_popcount(unsigned(x));}
int npos=0;int oq(int i){return abs(bc(val[i][0])-bc(val[i][1]))%2;}int plusq(int i){return val[i][0] !=0 && val[i][1]==0;}int twoneg(int i){return bc(val[i][1])-bc(val[i][0])==2;}
void roO(int x,int leaf){int C=val[x][0],M=val[x][1],w=bits(C)-bits(M),far=14-bits(C)-bits(leaf);int goal[4];vector<pair<int,int>>B[4];for(int c=0;c<4;c++){
 int cc=bits(C&((1<<((c+1)%4))|(1<<((c+3)%4)))),ll=bits(leaf&((1<<c)|(1<<((c+3)%4))));int req=2-cc-ll-((C>>c)&1);goal[c]=4*(1-((M>>c)&1))+cc-((C>>((c+2)%4))&1)-bits(leaf);
 far-=req;set<pair<int,int>>distinct;for(int m=0;m<1024;m++)if(bits(m)==req){int oo=0,gg=0,last=-1;bool ok=true;for(int j=0;j<10;j++){int y=W[c][j],b=m>>j&1;if(y==x){if(b)ok=0;continue;}if(!(per[x][y]>>b&1))ok=0;if(!b)continue;
 if(last>=0&&!(per[last][y]&1))ok=0;last=y;int mm=M&val[y][1];if(mm&&(!C||(C&mm)||((1<<c)&mm)))ok=0;if(ow[y]>=0)oo|=1<<ow[y];for(int a=0;a<4;a++)gg+=want(y,a)<<(4*a);}
 if(ok)distinct.emplace(gg,oo);}
 B[c].assign(distinct.begin(),distinct.end());}
 if(far<0)return;map<int,set<int>> fr;for(int m=0;m<(1<<nf);m++)if(bits(m)<=far){bool ok=true;int kk[4]={};for(int h=0;h<nf;h++){int y=F[h],b=m>>h&1;if(y==x){if(b)ok=0;continue;}if(!(per[x][y]>>b&1))ok=0;if(b&&(M&val[y][1]))ok=0;if(b)for(int a=0;a<4;a++)kk[a]+=want(y,a);}int z=0;for(int a=0;a<4;a++){int u=goal[a]-kk[a];if(u<0||u>8)ok=0;z|=max(0,u)<<(4*a);}if(ok)fr[z].insert(FFO[m]);}
 set<pair<int,int>>lr[2];for(int a=0;a<2;a++)for(auto v:B[2*a])for(auto y:B[2*a+1])lr[a].emplace(v.first+y.first,v.second|y.second);
 bitset<1024>out;for(auto a:lr[0])for(auto b:lr[1]){auto it=fr.find(a.first+b.first);if(it==fr.end())continue;for(int z:it->second){int m=z|a.second|b.second,o=bits(m);if(o>4||(o&1))continue;int di=4+2*w+bits(m&PW)-o/2;if(di<0||di<bits(leaf))continue;if(w==-2&&(di>npos-2||(di&&(o!=2||bits(m&PW)!=2))))continue;out.set(m);}}
 cout<<x<<" "<<leaf<<" ";for(int i=0;i<1024;i++)if(out[i])cout<<i<<",";cout<<"\n";}
int f2mask=0;void roI(int x,int leaf){int C=val[x][0],M=val[x][1],w=bits(C)-bits(M),far=14-bits(C)-bits(leaf);int goal[4];vector<pair<int,int>>B[4];for(int c=0;c<4;c++){
 int cc=bits(C&((1<<((c+1)%4))|(1<<((c+3)%4)))),ll=bits(leaf&((1<<c)|(1<<((c+3)%4))));int req=2-cc-ll-((C>>c)&1);goal[c]=4*(1-((M>>c)&1))+cc-((C>>((c+2)%4))&1)-bits(leaf);
 far-=req;set<pair<int,int>>distinct;for(int m=0;m<1024;m++)if(bits(m)==req){int oo=0,gg=0,last=-1;bool ok=true;for(int j=0;j<10;j++){int y=W[c][j],b=m>>j&1;if(y==x){if(b)ok=0;continue;}if(!(per[x][y]>>b&1))ok=0;if(!b)continue;
 if(last>=0&&!(per[last][y]&1))ok=0;last=y;int mm=M&val[y][1];if(mm&&(!C||(C&mm)||((1<<c)&mm)))ok=0;if(ow[y]>=0)oo|=1<<ow[y];for(int a=0;a<4;a++)gg+=want(y,a)<<(4*a);gg+=twoneg(y)<<16;}
 if(ok)distinct.emplace(gg,oo);}
 B[c].assign(distinct.begin(),distinct.end());}
 if(far<0)return;
 map<int,vector<int>> fr;
 for(int m=0;m<(1<<nf);m++)if(bits(m)<=far){bool ok=true;int kk[4]={};for(int h=0;h<nf;h++){int y=F[h],b=m>>h&1;if(y==x){if(b)ok=0;continue;}if(!(per[x][y]>>b&1))ok=0;if(b&&(M&val[y][1]))ok=0;if(b)for(int a=0;a<4;a++)kk[a]+=want(y,a);}int z=0;for(int a=0;a<4;a++){int u=goal[a]-kk[a];if(u<0||u>8)ok=0;z|=max(0,u)<<(4*a);}if(ok)fr[z].push_back(m);}
 set<pair<int,int>>lr[2];for(int a=0;a<2;a++)for(auto v:B[2*a])for(auto y:B[2*a+1])lr[a].emplace(v.first+y.first,v.second|y.second);
 set<int>out;for(auto a:lr[0])for(auto b:lr[1]){int g=a.first+b.first; auto it=fr.find(g&65535);if(it==fr.end())continue;int iwing=g>>16;for(int fm:it->second){int m=FFO[fm]|a.second|b.second,o=bits(m);if(o>4||(o&1))continue;int di=4+2*w+bits(m&PW)-o/2;if(di<0||di!=bits(leaf)+iwing+bits(fm&f2mask))continue;if(w==-2&&(di>npos-2||(di&&(o!=2||bits(m&PW)!=2))))continue;out.insert(m);}}
 cout<<x<<" "<<leaf<<" "<<out.size();for(int v:out)cout<<" "<<v;cout<<"\n";}
int main(int argc,char**argv){assert(argc==2);bool ii=atoi(argv[1]);load();memset(ow,-1,sizeof ow);for(int i=8;i<n;i++){npos+=plusq(i);if(oq(i)){os[nO]=i;ow[i]=nO;if(plusq(i))PW|=1<<nO;nO++;}}assert(nO==10&&npos==3);for(int i=0;i<nf;i++){fo[i]=ow[F[i]];if(twoneg(F[i]))f2mask|=1<<i;}for(int m=0;m<(1<<nf);m++)for(int i=0;i<nf;i++)if((m>>i&1)&&fo[i]>=0)FFO[m]|=1<<fo[i];
 for(int x=8;x<99;x++){int C=val[x][0],M=val[x][1];if(ii&&!twoneg(x)||!ii&&(bc(C)!=bc(M)))continue;if(x>8&&ow[x]<0&&val[x-1][0]==C&&val[x-1][1]==M)continue;if(ii){roI(x,0);continue;}roO(x,0);if(!C&&!M){for(int l=1;l<16;l++)roO(x,l);}
 if(bits(C)==1&&bits(M)==1){int i=__builtin_ctz((unsigned)C),b=__builtin_ctz((unsigned)M);
 for(int h=0;h<4;h++)if((i==(h+2)%4&&b==(h+1)%4)||(i==(h+3)%4&&b==h))roO(x,1<<h);}}
}
