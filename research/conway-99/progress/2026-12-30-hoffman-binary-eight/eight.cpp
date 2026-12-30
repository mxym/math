
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <map>
#include <unordered_map>
using namespace std;
using U=uint32_t;
int pop(U x){return __builtin_popcount(x);}
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int main(){
 const array<U,6> reps{0,6402816,31965120,33150580,108924672,134184960};
 unordered_map<U,int> known;
 array<int,8> perm;
 for(int i=0;i<8;i++)perm[i]=i;
 do{for(int t=0;t<6;t++){U e=0;for(int j=1;j<8;j++)for(int i=0;i<j;i++)if(reps[t]>>pos(i,j)&1)e|=1u<<pos(perm[i],perm[j]);auto v=known.emplace(e,t);assert(v.second||v.first->second==t);}}while(next_permutation(perm.begin(),perm.end()));
 U star[8]={},cut[256]={};
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(i!=j)star[i]|=1u<<pos(i,j);
 for(int s=1;s<256;s++)cut[s]=cut[s&(s-1)]^star[__builtin_ctz(s)];
 array<int,6> cnt{};int unk=0;map<U,int>examples;
 for(U first=0;first<(1u<<21);first++){
  U g=first;for(int i=0;i<7;i++)if(pop(star[i]&first)%2)g|=1u<<pos(i,7);
  int m=pop(g);bool ok=true;
  for(int S=0;S<256&&ok;S++){int h=8-2*pop(S);if(h<0)continue;
   int twice=56+4*h*h-7*m+14*pop(g&cut[S]);
   // Integer squared norm, with parity equal to the coordinate sum.
   if(twice%2){ok=false;break;}
   int K=twice/2;if(K<11*h||(K-11*h)%2||(h==0&&K!=0&&K<16))ok=false;
  }
  if(ok){auto it=known.find(g);if(it==known.end()){unk++;if(examples.size()<8)examples[g]++;}else cnt[it->second]++;}
 }
 for(int j=0;j<6;j++)printf("%u %d\n",reps[j],cnt[j]);printf("unlisted %d\n",unk);
 for(auto &p:examples)printf("example %u\n",p.first);
 assert((cnt==array<int,6>{1,315,35,840,2520,28}) && unk==0);
}

