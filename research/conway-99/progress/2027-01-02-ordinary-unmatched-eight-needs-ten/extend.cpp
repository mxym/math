// Zhang, Yongxian. Direct search on the active blocks, with lazy private pairs.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
using namespace std;
using L=uint64_t;
using F=__uint128_t;
int pc(L x){return __builtin_popcountll(x);}
int ct(L x){return __builtin_ctzll(x);}
int sizeF(F f){return pc(L(f))+pc(L(f>>64));}
int firstF(F f){return L(f)?ct(L(f)):64+ct(L(f>>64));}
L ed[11][11],pairmask[2048];
F mask[66],can[128];
L blk[128],singleEdge[15][22];
int sets[128];
long long nodes=0;
bool search(int depth,F active,L unseen,int toll){
 nodes++;
 if(depth==14)return pc(unseen)<=toll;
 int need=14-depth;
 if(sizeF(active)<need||pc(unseen)<need)return false;
 // Any future block needs at least one still unseen pair; choose the least flexible.
 int best=129,w=0;F some=0;
 for(L q=unseen;q;q&=q-1){
   int i=ct(q);F cs=active&mask[i];int n=sizeF(cs);
   if(!n){if(!toll)return false;toll=0;unseen^=L(1)<<i;continue;}
   some|=cs;
   if(n<best){best=n;w=i;}
 }
 if(pc(unseen)<need||sizeF(some)<need)return false;
 active=some;
 for(F hit=active&mask[w];hit;hit&=hit-1){
   int v=firstF(hit);active^=F(1)<<v;
   F left=active&can[v];
   if(sizeF(left)<need-1)continue;
   L fresh=blk[v]&unseen;
   if(pc(unseen^fresh)<need-1)continue;
   int j=0;
   for(;j<8+depth;j++){
     L u=singleEdge[depth][j]&~blk[v];
     if(!u)break;
     singleEdge[depth+1][j]=u;
     if(!(u&(u-1)))left&=~mask[ct(u)];
   }
   if(j!=depth+8)continue;
   singleEdge[depth+1][j]=fresh;
   if(!(fresh&(fresh-1)))left&=~mask[ct(fresh)];
   if(search(depth+1,left,unseen^fresh,toll))return true;
 }
 if(toll&&search(depth,active,unseen^(L(1)<<w),0))return true;
 return false;
}
int main(){
 int k=0;
 for(int a=0;a<11;a++)for(int b=a+1;b<11;b++)ed[a][b]=ed[b][a]=L(1)<<k++;
 // Root pairs are handled by a sentinel for a private singleton-label option.
 for(int a=1;a<2048;a++)for(int v=a;v;v&=v-1)for(int u=v&(v-1);u;u&=u-1)pairmask[a]|=ed[ct(u)][ct(v)];
 int id=0,b;
 while(scanf("%d",&b)==1){
  int old[8],used=0,twice=0;L edges=0,forbid=0;
  for(int&i:old){
    int z=scanf("%d",&i);assert(z==1&&i>0&&i<512&&pc(i)==3);
    assert(!(pairmask[i]&edges));edges|=pairmask[i];
    twice|=i&used;used|=i;
  }
  assert(used==511||used==255);
  int mates=0;
  for(int i=0;i<5;i++){
    int m,z=scanf("%d",&m);assert(z==1&&m>0&&m<2048&&pc(m)==2&&!(m&mates));mates|=m;
    forbid|=pairmask[m];
  }
  assert(!(forbid&edges));L free=pairmask[2047]&~(edges|forbid);assert(pc(free)==26);
  fill(mask,mask+66,0);
  // Bit 55 cannot be hit by a new block.
  for(int i=0;i<8;++i)singleEdge[0][i]=(old[i]&~twice)?(L(1)<<55):pairmask[old[i]];
  int n=0;F domain=0;
  for(int i=2047;i>=0;i--)if(pc(i)==4&&!(pairmask[i]&forbid)&&(pairmask[i]&free)){
    bool ok=true;for(int j:old)if((i&j)==j)ok=false;
    if(!ok)continue;
    assert(n<128);sets[n]=i;blk[n]=pairmask[i];F bit=F(1)<<n;domain|=bit;
    for(L q=blk[n];q;q&=q-1)mask[ct(q)]|=bit;
    ++n;
  }
  for(int i=0;i<n;i++){
    can[i]=0;for(int j=0;j<n;j++)if(pc(sets[i]&sets[j])<=2)can[i]|=F(1)<<j;
  }
  nodes=0;bool hit=search(0,domain,free,pc(used)-8);
  printf("%d %d %d %lld %d\n",id++,b,n,nodes,int(hit));fflush(stdout);if(hit)break;
 }
}
