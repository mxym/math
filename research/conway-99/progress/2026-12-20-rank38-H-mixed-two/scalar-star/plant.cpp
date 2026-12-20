#define main forcedstar_program
#include "forcedstar2.cpp"
#undef main
#include <random>
int main(){
 std::mt19937 rng(673891);unsigned long long nnodes=0,prev=0;
 int ok=0,ng=0;
 for(int trial=0;trial<300;trial++){
  N=18;nw=1;den=1;scalar_mode=1;firstcap=trial%2; nodes=solved=rankH=depN=geo=0;bound=20000000;closed4=false;
  int mt[18]; fill(mt,mt+18,-1);for(int i:{0,2,5,7})mt[i]=i+1,mt[i+1]=i;
  array<int,18> order;iota(order.begin(),order.end(),0);shuffle(order.begin(),order.end(),rng);
  array<int,27> l;iota(l.begin(),l.end(),0);shuffle(l.begin(),l.end(),rng);
  array<Mask,18> mask{};for(int i=0;i<5;i++)for(int j=0;j<5;j++){mask[i]|=1ULL<<l[5*i+j];mask[5+j]|=1ULL<<l[5*i+j];}
  mask[4]^=1ULL<<l[5*4+2];mask[4]|=1ULL<<l[25];mask[9]^=1ULL<<l[5*2+4];mask[9]|=1ULL<<l[26];caps[0]=l[25];caps[1]=l[26];
  for(int i=10;i<N;i++)while(pop(mask[i])<5)mask[i]|=1ULL<<l[rng()%27];
  fill(need,need+36,0);for(int i=0;i<36;i++)sites[i]={};Rows all;
  int Y[18][4],dim=(trial/2)%5;
  for(int i=0;i<N;i++){auto j=order[i];conf[i]={};noedges[i]={};mates[i]={};m[i]=mask[j];
   if(j==(firstcap?4:0))flocal=i;sig[i]=!(mask[j]&((1ULL<<caps[0])|(1ULL<<caps[1])));
   for(Mask w=m[i];w;w&=w-1){int v=__builtin_ctzll(w);sites[v].a[0]|=1ULL<<i;if(j<10)need[v]++;}
   for(int k=0;k<4;k++)h[i][k]=(k<dim)?rng()%7:0,Y[i][k]=rng()%7;
   all.a[0]|=1ULL<<i;
  }
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){
   int t=mt[order[i]]==order[j];for(int k=0;k<4;k++)t+=h[i][k]*Y[j][k]+Y[i][k]*h[j][k];R[i][j]=t%7;ri[i][j]=1000*(i==j);
   if(pop(m[i]&m[j])>=2)conf[i].a[0]|=1ULL<<j;
   if(i!=j)noedges[i].a[0]|=1ULL<<j;
   if(i!=j&&sig[i]&&sig[j]&&!(m[i]&m[j]))mates[i].a[0]|=1ULL<<j;
  }
  bool expected=trial%7!=0;if(!expected){fill(h[flocal],h[flocal]+4,0);R[flocal][flocal]=1;}
  dfs(0,all);assert(nodes<bound&&bool(solved)==expected);nnodes+=nodes;
  expected?ok++:ng++;
 }
 printf("planted positives %d, impossible forced mask %d; nodes %llu; independent-four pivots tested %llu\n",ok,ng,nnodes,anchors);assert(anchors>0);
}
