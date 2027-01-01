#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
using namespace std;
const int K=7, FULL=124; // colors: 0 inactive, 1 private, 2..6=positive load 1..5
struct T{int id,e,g,a,b,c,h[K];};T ts[900],x[12];int cnts[K],D[12][12],need[12][128],id[12],nt;long long tot,pr,vis;
int bits(int v){return __builtin_popcount(v);}
bool keep(int &c,int p,bool &chg){int d=c&p;if(d!=c){chg=true;c=d;}return d!=0;}
bool init(){for(int i=0;i<12;i++)for(int S=0;S<128;S++){int w=0;for(int a=0;a<K;a++)if((S>>a)&1)w+=x[i].h[a];need[i][S]=w;}
 for(int i=0;i<12;i++)for(int j=i+1;j<12;j++){int f=3;auto&a=x[i];auto&b=x[j];for(int n=1;n<=5;n++)if(a.h[n+1]&&b.h[n+1]){
 int xi=max({0,2*n+1-a.c,n-(a.a-a.b)}),xj=max({0,2*n+1-b.c,n-(b.a-b.b)});if(xi+xj<=n&&xi<=a.b&&xj<=b.b)f|=1<<(n+1);}
  for(int z=0;z<K;z++)if(!a.h[z]||!b.h[z])f&=~(1<<z);
  D[j][i]=D[i][j]=f;if(!f)return false;}return true;}
bool prop(){bool ch=true;while(ch){ch=false;for(int i=0;i<12;i++){
 int hist[128]={};for(int j=0;j<12;j++)if(j!=i)hist[D[i][j]]++;
 for(int sh=1;sh<128;sh<<=1)for(int s=0;s<128;s++)if(s&sh)hist[s]+=hist[s^sh];
 for(int s=1;s<127;s++)if(hist[s]){if(hist[s]>need[i][s])return false;if(hist[s]<need[i][s])continue;
  for(int j=0;j<12;j++)if(j!=i&&(D[i][j]&~s)&&(D[i][j]&s)){if(!keep(D[i][j],~s,ch))return false; D[j][i]=D[i][j];}
 }}
 // lambda full needs lambda or more common H neighbors, 2lambda distinct others possible private (each such must be private to exactly one root), and one K4-e certificate for a private edge.
 for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)if(D[i][j]&126){int both=0,ui=0,uj=0,u[12],t=0;for(int k=0;k<12;k++)if(k!=i&&k!=j){bool a=D[i][k]&FULL,b=D[j][k]&FULL;if(a&&b){u[t++]=k;both++;}ui+=(bool)(D[i][k]&2)&&b;uj+=(bool)(D[j][k]&2)&&a;}
  int mask=D[i][j];if(mask&2){bool ok=false;for(int a=0;a<t;a++)for(int b=0;b<a;b++)if(D[u[a]][u[b]]&FULL)ok=true;if(!ok)mask&=~2;}
  for(int n=1;n<=5;n++)if(mask>>(n+1)&1){int xi=max({0,2*n+1-x[i].c,n-x[i].a+x[i].b}),xj=max({0,2*n+1-x[j].c,n-x[j].a+x[j].b});if(both<n||xi>ui||xj>uj||both+min(n,ui+uj)<2*n)mask&=~(1<<(n+1));}if(!keep(D[i][j],mask,ch))return false;D[j][i]=D[i][j];}}
 return true;}
int main(int n,char**v){FILE*f=fopen(v[1],"r");int ii,e,g,a,b,c,n1,n2,n4,n5;while(fscanf(f,"%d%d%d%d%d%d%d%d%d%d",&ii,&e,&g,&a,&b,&c,&n1,&n2,&n4,&n5)==10){ts[ii]={ii,e,g,a,b,c,{e+g,b,n1,n2,c-n1-n2-n4-n5,n4,n5}};nt++;}while(cin>>id[0]){for(int i=1;i<12;i++)cin>>id[i];for(int i=0;i<12;i++)x[i]=ts[id[i]];tot++;if(init()&&prop()){pr++;for(int i:id)cout<<i<<" ";cout<<"\n";}}cerr<<tot<<" -> "<<pr<<"\n";}
