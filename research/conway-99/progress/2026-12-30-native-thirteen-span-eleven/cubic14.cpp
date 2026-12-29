#define main canonical_unused
#include "n14canon.cpp"
#undef main
#include <set>
#include <cstdint>
map<Key,Key> gs;long long total;unsigned short A[14]{};
void grow(int i,int marked){if(i==14){Graph G{};copy(A,A+14,G.A);auto c=G.run();gs.emplace(c,c);total++;return;}
 if(i==marked)marked++;int d=__builtin_popcount(A[i]),need=3-d;if(need<0)return;
 int pool=0;for(int j=i+1;j<marked;j++)if(!(A[j]>>i&1)&&__builtin_popcount(A[j])<3)pool|=1<<j;
 for(int b=pool;;b=(b-1)&pool){int add=need-__builtin_popcount(b);if(add>=0&&marked+add<=14){int N=b|(((1<<add)-1)<<marked);A[i]|=N;for(int k=N;k;k&=k-1)A[__builtin_ctz(k)]|=1<<i;grow(i+1,marked+add);A[i]^=N;for(int k=N;k;k&=k-1)A[__builtin_ctz(k)]^=1<<i;}if(!b)break;}}
int main(){grow(0,0);fprintf(stderr,"all %lld classes %zu\n",total,gs.size());for(auto&g:gs){for(auto r:g.first)printf(" %u",r);puts("");}}
