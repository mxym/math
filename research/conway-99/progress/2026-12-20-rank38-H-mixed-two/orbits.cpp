#include <array>
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cassert>
using namespace std;
struct F{int n,c,d;};F ff[343][343];int addv[343][343],mult[7][343],U[57],V[57];unsigned char bad[343][343];using Perm=array<int,392>;
int idx(int n,int u,int v){return (n*49+u)*49+v;}
int main(int argc,char**argv){FILE*f=fopen(argv[1],"rb");assert(f&&fread(bad,1,sizeof(bad),f)==sizeof(bad));fclose(f);f=fopen(argv[2],"r");int ng;assert(f&&fscanf(f,"%d",&ng)==1&&ng>=2);vector<Perm>P(ng);for(auto&g:P)for(int&c:g)assert(fscanf(f,"%d",&c)==1);fclose(f);
 for(int i=0;i<343;i++)for(int j=0;j<343;j++)addv[i][j]=(i%7+j%7)%7+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);
 for(int i=0;i<343;i++)for(int j=1;j<7;j++)mult[j][i]=addv[mult[j-1][i]][i];
 for(int n=0;n<57;n++){int u=n<49?1+49*(n%7):n<56?1+7*(n-49):7,v=n<49?7+49*(n/7):49;U[n]=u;V[n]=v;int z[49];for(int i=0;i<49;i++)z[i]=addv[mult[i%7][u]][mult[i/7][v]];
 for(int a=1;a<49;a++)for(int b=1;b<49;b++)if((a%7*(b/7)-(a/7)*(b%7)+49)%7){int aa=z[a],bb=z[b],c=0,d=0;for(int s=1;s<49;s++){int x=addv[mult[s%7][aa]][mult[s/7][bb]];if(x==u)c=s;if(x==v)d=s;}assert(c&&d);ff[aa][bb]={n,c,d};}}
 vector<int>keep,have(57*49*49);int total=0,ct=0,wt=0;
 for(int n=0;n<57;n++)for(int u=1;u<49;u++)for(int v=1;v<49;v++){if((u%7*(v/7)-(u/7)*(v%7)+49)%7==0)continue;bool ok=!bad[V[n]][v];for(int k=0;k<7&&ok;k++)ok&=!bad[addv[U[n]][mult[k][V[n]]]][addv[u][mult[k][v]]];if(!ok)continue;total++;
 vector<int>orb;int mi=idx(n,u,v);for(auto&g:P){F a=ff[g[U[n]]][g[V[n]]];int s=g[343+u],t=g[343+v],i=addv[mult[a.c%7][s]][mult[a.c/7][t]],j=addv[mult[a.d%7][s]][mult[a.d/7][t]];orb.push_back(idx(a.n,i,j));}
 sort(orb.begin(),orb.end());orb.erase(unique(orb.begin(),orb.end()),orb.end());int c=orb.front();keep.push_back(c);if(c==mi){printf("rep %d %d %d\n",n,u,v);ct++;wt+=orb.size();have[c]=1;}}
 assert(wt==total);for(int x:keep)assert(have[x]);fprintf(stderr,"moment-compatible %d, reps %d, weight %d\n",total,ct,wt);
}
