#include <cstdio>
#include <cassert>
#include <array>
#include <vector>
#include <algorithm>
using namespace std;using U=unsigned long long;using Mask=array<U,9>;
int N,et[36][36],dd[36],take[36],col[560][6],id[560],vc[5],sg;U m[560];Mask site[36],conf[560];unsigned long long nodes,sol,bound;FILE*out;
void dfs(int k,Mask Q){
 nodes++;if(nodes>bound)return;
 if(k==5){for(int i=0;i<36;i++)if(take[i]<sg*dd[i])return;sol++;if(out){for(int i=0;i<5;i++)fprintf(out,"%d ",id[vc[i]]);fputs("\n",out);}return;}
 int nr=5-k;for(int i=0;i<36;i++)if(sg*dd[i]-take[i]>=nr){if(sg*dd[i]-take[i]>nr)return;for(int w=0;w<9;w++)Q[w]&=site[i][w];}
 int choice=-1,best=100000,tots[5]={};
 for(int i=0;i<36;i++){int need=sg*dd[i]-take[i];if(need<=0)continue;int n=0;for(int w=0;w<9;w++)n+=__builtin_popcountll(Q[w]&site[i][w]);if(n<need)return;tots[i/18]+=need;tots[2+i%18/6]+=need;int score=n*4/need;if(score<best)best=score,choice=i;}
 if(tots[0]>3*nr||tots[1]>3*nr||max({tots[2],tots[3],tots[4]})>2*nr)return;
 for(int w=0;w<9;w++){U z=Q[w]&(choice<0?~0ULL:site[choice][w]);while(z){int j=w*64+__builtin_ctzll(z);U bit=z&-z;z^=bit;Q[w]&=~bit;bool ok=true;for(int l=0;l<6;l++)for(int h=0;h<l;h++)if(!et[col[j][l]][col[j][h]])ok=false;if(!ok)continue;
  for(int l=0;l<6;l++){take[col[j][l]]++;for(int h=0;h<l;h++)et[col[j][l]][col[j][h]]--;}vc[k]=j;
  Mask Q2=Q;for(int g=0;g<9;g++)Q2[g]&=~conf[j][g];dfs(k+1,Q2);
  for(int l=0;l<6;l++){take[col[j][l]]--;for(int h=0;h<l;h++)et[col[j][l]][col[j][h]]++;}if(nodes>bound)return;
 }}
}
int main(int ac,char**av){FILE*f=fopen(av[1],"r");assert(f);bound=strtoull(av[2],0,10);for(int&v:dd)assert(fscanf(f,"%d",&v)==1);for(auto&r:et)for(int&v:r)assert(fscanf(f,"%d",&v)==1);
 for(sg=1;sg>=-1;sg-=2){assert(fscanf(f,"%d",&N)==1&&N<=560);Mask all{};for(auto&s:site)s={};for(int i=0;i<N;i++){assert(fscanf(f,"%d%llu",&id[i],&m[i])==2);int j=0;for(U z=m[i];z;z&=z-1){int p=__builtin_ctzll(z);col[i][j++]=p;site[p][i/64]|=1ULL<<(i%64);}assert(j==6);conf[i]={};for(int q=0;q<i;q++)if(__builtin_popcountll(m[i]&m[q])>=3){conf[i][q/64]|=1ULL<<(q%64);conf[q][i/64]|=1ULL<<(i%64);}all[i/64]|=1ULL<<(i%64);}
  if(ac>=4){char p[200];sprintf(p,"%s-%d.tsv",av[3],sg);out=fopen(p,"w");assert(out);}nodes=sol=0;dfs(0,all);printf("%d %d %llu %llu\n",sg,N,nodes,sol);fflush(stdout);if(out)fclose(out);out=0;
 }}
