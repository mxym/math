#include <algorithm>
#include <array>
#include <unordered_set>
#include <cstdint>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;
int bitcount(int b) {return __builtin_popcount((unsigned)b);}
int first(int b) {return __builtin_ctz((unsigned)b);}
int dij[6][6],occ[64],edrow[64],a[4],N[10],S[6];
long long total[8],visits=0;bool seen[1<<15];int STOP=12,TMIN=34;

struct Four {int vertices,pair;};
bool clique(const vector<Four>& xs,int need) {
 ++visits;if(!need)return true;
 if((int)xs.size()<need)return false;
 // A private edge cannot recur. The order of the candidates plays no role.
 bool mark[100]={};int used=0;
 for(auto &r:xs)if(!mark[r.pair]){mark[r.pair]=1;used++;}if(used<need)return false;
 for(int i=0;i+need<=(int)xs.size();i++){
  vector<Four> next;
  for(int j=i+1;j<(int)xs.size();j++)if(xs[j].pair!=xs[i].pair&&bitcount(xs[j].vertices&xs[i].vertices)<3)next.push_back(xs[j]);
  if(clique(next,need-1))return true;
 }
 return false;
}
vector<int> four;
unordered_set<uint64_t> tested;
uint64_t key(const int h[]){
 // Two equal codes explicitly relabel one adjacency matrix to the other.
 // Ties may give different codes to isomorphic graphs, which costs only time.
 array<int,10> pi;array<array<int,12>,10> colors;
 for(int i=0;i<10;i++){pi[i]=i;auto &a=colors[i];a.fill(0);a[0]=bitcount(h[i]);int t=0;
  for(int j=0;j<10;j++)if(h[i]>>j&1){t+=bitcount(h[i]&h[j]);a[2+bitcount(h[j])]++;}
  a[1]=t;
 }
 stable_sort(pi.begin(),pi.end(),[&](int a,int b){return colors[a]<colors[b];});
 uint64_t word=0;for(int j=1;j<10;j++)for(int i=0;i<j;i++)word=word*2+((h[pi[i]]>>pi[j])&1);
 return word;
}
void examine(int r,int t){
 ++total[2];int h[10]={};for(int i=0;i<4;i++){h[i]=(15^(1<<i))|(a[i]<<4);for(int k=0;k<6;k++)if(a[i]>>k&1)h[4+k]|=1<<i;}
 for(int k=0;k<6;k++)h[4+k]|=S[k]<<4;
 vector<Four> xs;bool hasp[100]={};int n=0;
 for(auto b:four){
  int x=-1;bool ok=true;
  for(int v=b;v&&ok;v&=v-1){
   int p=first(v),non=(v^(1<<p))&~h[p];if(!non)continue;
   if(x>=0||(non&(non-1))){ok=false;break;}x=10*p+first(non);
  }
  if(ok&&x>=0){xs.push_back({b,x});if(!hasp[x]){hasp[x]=true;n++;}}
 }
 if(n<STOP)return;++total[3];if(!tested.insert(key(h)).second)return;
 if(clique(xs,STOP)){
 ++total[4];bool eleven=clique(xs,11);total[5]+=eleven;printf("%d %d I",t,(int)eleven);
 int v=0,l=0;for(int j=1;j<10;j++)for(int i=0;i<j;i++){v=2*v+((h[j]>>i)&1);if(++l==6){putchar(63+v);v=0;l=0;}}
 if(l)putchar(63+(v<<(6-l)));putchar(10);
}
}
void test(int R){
 ++total[0];for(int i=0;i<6;i++)S[i]=0;
 for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)if(R>>dij[i][j]&1){S[i]|=1<<j;S[j]|=1<<i;}
 for(int b=0;b<64;b++){int e=0;for(int i=0;i<6;i++)if(b>>i&1)e+=bitcount(b&S[i]);edrow[b]=e/2;}
 int Tr=0;for(int i=0;i<6;i++)Tr+=edrow[S[i]];
 assert(Tr%3==0);Tr/=3;int target=21-bitcount(R);
 for(a[0]=0;a[0]<64;a[0]++)for(a[1]=a[0];a[1]<64;a[1]++)for(a[2]=a[1];a[2]<64;a[2]++){
  int w=target-occ[a[0]]-occ[a[1]]-occ[a[2]];if(w<0||w>6)continue;
  for(a[3]=a[2];a[3]<64;a[3]++)if(occ[a[3]]==w){
   ++total[1];int T=4+Tr;
   for(int i=0;i<4;i++){T+=edrow[a[i]];for(int j=0;j<i;j++)T+=occ[a[i]&a[j]];}
   if(T>=TMIN)examine(R,T);
  }
 }
}
int main(int argc,char**argv){
 TMIN=32;STOP=10;
 assert(TMIN>=28);
 for(int i=0;i<64;i++)occ[i]=bitcount(i);for(int b=0;b<1024;b++)if(bitcount(b)==4)four.push_back(b);
 int n=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)dij[i][j]=dij[j][i]=n++;
 for(int r=0;r<(1<<15);r++)if(!seen[r]){
  array<int,6> pi={0,1,2,3,4,5};
  do{int s=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)if(r>>dij[i][j]&1)s|=1<<dij[pi[i]][pi[j]];seen[s]=true;}while(next_permutation(pi.begin(),pi.end()));test(r);
 }
 assert(total[0]==156);
 fprintf(stderr,"six %lld rowsets %lld triangles %lld private %lld models10 %lld models11 %lld\n",total[0],total[1],total[2],total[3],total[4],total[5]);return 0;
}
