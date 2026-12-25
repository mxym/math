// C++17, exact finite field and integer arithmetic only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
using Row = std::array<int,10>; using Matrix = std::array<Row,10>;
Matrix G{}; int A[40],B[40],internal[5],minusprod[7][7][7];
unsigned long long tested=0,survived=0,types=0;
bool rank_le_six(Matrix x){
  const int inv[7]={0,1,4,5,2,3,6}; int p=0;
  for(int c=0;c<10;++c){
    int j=p;while(j<10 && !x[j][c]) ++j;
    if(j==10) continue;
    if(p==6) return false;
    std::swap(x[p],x[j]);
    for(int k=p+1;k<10;++k) if(x[k][c]){
      int f=x[k][c]*inv[x[p][c]]%7;
      for(int u=c+1;u<10;++u) x[k][u]=minusprod[f][x[p][u]][x[k][u]];
    }
    ++p;
  }
  return true;
}
// Assign precisely the nonzero cross entries, in increasing position order; the all-zero tail is counted first.
void crosses(int pos,int left){
  ++tested;if(rank_le_six(G))++survived;
  for(int e=pos;e<40;++e)for(int v=1;v<=left;++v){
    G[A[e]][B[e]]=G[B[e]][A[e]]=v;
    crosses(e+1,left-v);G[A[e]][B[e]]=G[B[e]][A[e]]=0;
  }
}
void radii(int j,int prev,int left){
  if(j==5){++types;crosses(0,left);return;}
  for(int v=prev;v<=left;++v){
    internal[j]=8+v;G[2*j][2*j+1]=G[2*j+1][2*j]=(internal[j]-19+21)%7;
    radii(j+1,v,left-v);
  }
}
int balanced_pairs(int n,int k){int q=n/k,r=n%k;return k*q*(q-1)/2+r*q;}
int main(){
  for(int i=0;i<7;++i)for(int j=0;j<7;++j)for(int k=0;k<7;++k)minusprod[i][j][k]=(k-i*j+70)%7;
  int n=0;for(int i=0;i<10;++i) {G[i][i]=2;
    for(int j=i+1;j<10;++j)if(i/2!=j/2){A[n]=i;B[n]=j;++n;}
  }
  assert(n==40); Matrix test{};
  for(int i=0;i<6;++i)test[i][i]=i+1;
  assert(rank_le_six(test));test[7][8]=1;assert(!rank_le_six(test));
  // Four-zone balanced incidence upper bound L(10,10); x=#negative occurrences on the four edge caps.
  int low=100000;for(int x=0;x<=40;++x)
    low=std::min(low,balanced_pairs(x,4)+balanced_pairs(180-x,20)+balanced_pairs(120-x,20)+balanced_pairs(40+x,51));
  int L=14*45+10*9-balanced_pairs(10,2)-low;assert(L==-49);
  radii(0,0,5*19+L-5*8);
  std::printf("radius multisets %llu; complete integer Gram assignments %llu; rank <=6: %llu\n",types,tested,survived);
  if(types!=29 || tested!=10901705 || survived) return 1;
  std::puts("PASS every ten distinct genuine bad sources require at least six physical short pairs, all rank-38 entries.");
}
