#include <bits/stdc++.h>
using namespace std;int mod(int x){static int a[8192];return (x%7+7)%7;}
int n,ty[1000],WQ[24][24],Qb[12][12];unsigned wm[1000];struct S{int w,a,b;array<int,4>h;};vector<S> sites;vector<int> opts[1000];vector<vector<signed char>> base;array<int,6>ww,choices;int mix[12][24],be[12][12],gr[6][6],L[6][6],vCap[6][12];long long ncur,ct,fs,seen,byrk[5],byC[4],f1,f2;int Nfar;unsigned am[6],os[6],smask[6];int ix[6];int invv[]={0,1,4,5,2,3,6};
struct B{array<array<int,4>,4> H{};array<array<int,6>,4> HH{};array<array<int,6>,6> REL{};int nr=0,rk=0;};
bool rhs(B&b,int t,array<int,4> h){
 array<int,6>v{};v[t]=1;
 for(int j=0;j<4;j++){if(!h[j])continue;if(!b.H[j][j]){
 int inv=invv[h[j]];for(int a=j;a<4;a++)b.H[j][a]=h[a]*inv%7;for(int a=0;a<=t;a++)b.HH[j][a]=v[a]*inv%7;b.rk++;return true;}
 int m=h[j];for(int a=j;a<4;a++)h[a]=(h[a]+49-m*b.H[j][a])%7;for(int a=0;a<=t;a++)v[a]=(v[a]+49-m*b.HH[j][a])%7;}
 int vq[6]={};for(int j=0;j<=t;j++){int s=0;for(int k=0;k<=t;k++)s+=L[j][k]*v[k];vq[j]=s%7;}
 int a=0;for(int j=0;j<=t;j++)a+=vq[j]*v[j];if(a%7)return false;for(int i=0;i<b.nr;i++){a=0;for(int j=0;j<=t;j++)a+=b.REL[i][j]*vq[j];if(a%7)return false;}b.REL[b.nr++]=v;return true;}
void dfs(int t,const B&b){
 if(t==6){ct++;byrk[b.rk]++;printf("ROW");for(int i=0;i<6;i++)printf(" %d",choices[i]);printf(" %d",b.rk);for(int i=0;i<6;i++)printf(" %u",am[i]);puts("");return;}
 unsigned m=wm[ww[t]];for(int x:opts[ww[t]]){int a=sites[x].a,c=sites[x].b;unsigned ss=(1u<<a)|(1u<<c);if(be[a][c]>=Qb[a][c])continue;
 bool ok=true;for(int i=0;i<t;i++)if(__builtin_popcount(smask[i]&ss)+__builtin_popcount(m&wm[ww[i]])+__builtin_popcount(am[t]&am[i])+gr[t][i]>2){ok=false;break;}if(!ok)continue;
 for(unsigned k=m;k;k&=k-1){int u=__builtin_ctz(k);if(mix[a][u]>=2-int(a/4==u/8)||mix[c][u]>=2-int(c/4==u/8)){ok=false;break;}}if(!ok)continue;
 choices[t]=x;smask[t]=ss;
 for(int j=0;j<=t;j++)L[t][j]=L[j][t]=mod((int)base[x][choices[j]]+(t==j?3:-gr[t][j]));
 B v=b;if(!rhs(v,t,sites[x].h)){f1++;continue;}for(unsigned k=m;k;k&=k-1){int u=__builtin_ctz(k);mix[a][u]++;mix[c][u]++;}be[a][c]++;dfs(t+1,v);be[a][c]--;
 for(unsigned k=m;k;k&=k-1){int u=__builtin_ctz(k);mix[a][u]--;mix[c][u]--;}
 }}
int main(int argc,char**argv){int ec=atoi(argv[3]);FILE*in=fopen("global4-2164.in","r");fscanf(in,"%d",&Nfar);for(auto&a:WQ)for(int&v:a)fscanf(in,"%d",&v);int t;for(int i=0;i<30;i++)fscanf(in,"%d",&t);for(int i=0;i<Nfar;i++){fscanf(in,"%d",ty+i);for(int j=0;j<4;j++){fscanf(in,"%d",&t);wm[i]|=1u<<t;}}fclose(in);
 in=fopen(argv[1],"r");fscanf(in,"%d",&n);sites.resize(n);for(int i=0;i<n;i++){int w,a,b;fscanf(in,"%d%d%d",&w,&a,&b);sites[i].w=w;sites[i].a=a;sites[i].b=b;for(int&h:sites[i].h)fscanf(in,"%d",&h);opts[w].push_back(i);}base.resize(n,vector<signed char>(n));for(auto&u:base)for(auto&h:u){fscanf(in,"%d",&t);h=t;}for(auto&u:Qb)for(int&h:u)fscanf(in,"%d",&h);fclose(in);
 ifstream pat("pat2164.tbl");string ln;int ng=0;while(getline(pat,ln)){if(ln.rfind("P "+string(argv[2])+" ",0)!=0)continue;istringstream r(ln);string s;r>>s>>t;for(auto&v:ww)r>>v;stable_sort(ww.begin(),ww.end(),[](int a,int b){return opts[a].size()<opts[b].size();});vector<pair<int,int>> ed;for(int i=0;i<6;i++)for(int j=0;j<i;j++)if(__builtin_popcount(wm[ww[i]]&wm[ww[j]])<2)ed.emplace_back(i,j);
 fs=ct=f1=0;for(int bits=0;bits<(1<<(int)ed.size());bits++){if(__builtin_popcount((unsigned)bits)!=ec)continue;memset(gr,0,sizeof gr);memset(am,0,sizeof am);for(int j=0;j<(int)ed.size();j++)if(bits>>j&1){auto[a,b]=ed[j];gr[a][b]=gr[b][a]=1;am[a]|=1u<<b;am[b]|=1u<<a;}
 bool ok=true;for(int i=0;i<6&&ok;i++)for(int j=0;j<i;j++)if(__builtin_popcount(wm[ww[i]]&wm[ww[j]])+__builtin_popcount(am[i]&am[j])+gr[i][j]>2)ok=false;if(!ok)continue;fs++;dfs(0,B{});}
 printf("%d shapes %lld leave %lld gram-reject %lld\n",ng++,fs,ct,f1);fflush(stdout);if(ng>=atoi(argv[4]))break;}
 for(int i=0;i<5;i++)printf("rk%d=%lld ",i,byrk[i]);puts("");}

