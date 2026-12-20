#include <cstdio>
#include <algorithm>
#include <array>
#include <vector>
#include <cassert>
using namespace std;
int addv[343][343],mult[7][343];unsigned char bad[343][343];
int phi[6][343],U[57],V[57]; struct Form{int ra=0, ca=0,cb=0;};Form forms[343][343];
int enc(int n,int a,int b){return (n*343+a)*343+b;}
int orbitSize=0;int canon(int n,int a,int b){int orbit[24],norb=0;
 int cur=enc(n,a,b);
 for(auto& g:phi){int l=g[U[n]],m=g[V[n]],r=g[a],s=g[b];for(int sw=0;sw<2;sw++){
  Form f=forms[l][m];int x=addv[mult[f.ca%7][r]][mult[f.ca/7][s]],y=addv[mult[f.cb%7][r]][mult[f.cb/7][s]];
  int z0=enc(f.ra,x,y),z1=enc(f.ra,mult[6][x],mult[6][y]);orbit[norb++]=z0;orbit[norb++]=z1;cur=min({cur,z0,z1});swap(l,r);swap(m,s);
 }}sort(orbit,orbit+norb);orbitSize=unique(orbit,orbit+norb)-orbit;return cur;
}
int main(){FILE*f=fopen("moment.bin","rb");if(!f||fread(bad,1,sizeof(bad),f)!=sizeof(bad))return 1;fclose(f);
for(int i=0;i<343;i++)for(int j=0;j<343;j++)addv[i][j]=(i%7+j%7)%7+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);
for(int i=0;i<343;i++)for(int a=1;a<=6;a++)mult[a][i]=addv[i][mult[a-1][i]];
FILE* ff=fopen("automorphisms.txt","r");for(auto&g:phi)for(int&j:g)if(fscanf(ff,"%d",&j)!=1)return 2;fclose(ff);
 int h[9]={},all=0,rep=0,weight=0;vector<unsigned char> marked(57*343*343);vector<int> covered;
 for(int n=0;n<57;n++){int u=n<49?1+49*(n%7):n<56?1+7*(n-49):7,v=n<49?7+49*(n/7):49;U[n]=u;V[n]=v;int z[49];for(int k=0;k<49;k++)z[k]=addv[mult[k%7][u]][mult[k/7][v]];
  for(int p=1;p<49;p++)for(int q=1;q<49;q++){if((p%7*(q/7)-(p/7)*(q%7)+49)%7==0)continue;
   int a=z[p],b=z[q],j[2]={};for(int k=0;k<49;k++){int x=addv[mult[k%7][a]][mult[k/7][b]];if(x==u)j[0]=k;if(x==v)j[1]=k;}
   forms[a][b]={n,j[0],j[1]};
  }
 }

for(int n=0;n<57;n++){int u=n<49?1+49*(n%7):n<56?1+7*(n-49):7,v=n<49?7+49*(n/7):49;
 for(int U=1;U<343;U++)for(int V=1;V<343;V++){
  bool dep=false;for(int a=1;a<7;a++)dep|=V==mult[a][U];if(dep)continue;
  int bads=bad[v][V]>0;for(int a=0;a<7;a++)bads+=bad[addv[u][mult[a][v]]][addv[U][mult[a][V]]]>0;
  h[bads]++;all++;if(!bads){int c=canon(n,U,V);covered.push_back(c);if(c==enc(n,U,V)){marked[c]=1;rep++;weight+=orbitSize;printf("rep %d %d %d\n",n,U,V);}}
 }}
if(weight!=h[0])return 3;for(int c:covered)assert(marked[c]);printf("all %d reps %d covered %d\n",all,rep,weight);for(auto n:h)printf("%d ",n);puts("");}
