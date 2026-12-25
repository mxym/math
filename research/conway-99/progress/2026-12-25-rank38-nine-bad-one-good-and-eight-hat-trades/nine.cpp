// C++17, exact finite field and integer arithmetic only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <vector>
using Row = std::array<int,9>; using Matrix = std::array<Row,9>;
Matrix G{}; int A[32],B[32],internal[4],minusprod[7][7][7];
unsigned long long tested=0,survived=0,types=0;
bool rank_le_six(Matrix x){
  const int inv[7]={0,1,4,5,2,3,6}; int p=0;
  for(int c=0;c<9;++c){
    int j=p;while(j<9 && !x[j][c]) ++j;
    if(j==9) continue;
    if(p==6) return false;
    std::swap(x[p],x[j]);
    for(int k=p+1;k<9;++k) if(x[k][c]){
      int f=x[k][c]*inv[x[p][c]]%7;
      for(int u=c+1;u<9;++u) x[k][u]=minusprod[f][x[p][u]][x[k][u]];
    }
    ++p;
  }
  return true;
}

long long cheap_chart=0;
int rank10(int a[10][10]){
 int p=0,I[]={0,1,4,5,2,3,6};
 for(int c=0;c<10;++c){
  int i=p;while(i<10 && !a[i][c])++i;if(i==10)continue;
  for(int j=c;j<10;++j)std::swap(a[p][j],a[i][j]);
  for(int k=p+1;k<10;++k){int t=I[a[p][c]]*a[k][c]%7;
   for(int j=c+1;j<10;++j)a[k][j]=minusprod[t][a[p][j]][a[k][j]];
  }++p;
 }
 return p;
}
int rank11(int a[11][11]){
 int p=0,I[]={0,1,4,5,2,3,6};
 for(int c=0;c<11;++c){
  int i=p;while(i<11 && !a[i][c])++i;if(i==11)continue;
  for(int j=c;j<11;++j)std::swap(a[p][j],a[i][j]);
  for(int k=p+1;k<11;++k){int t=I[a[p][c]]*a[k][c]%7;
   for(int j=c+1;j<11;++j)a[k][j]=minusprod[t][a[p][j]][a[k][j]];
  }++p;
 }
 return p;
}
long long probes=0,orth=0;
void physics(){
 int L=0;for(int i=0;i<9;++i)for(int j=i+1;j<9;++j)L+=i/2==j/2?internal[i/2]-19:G[i][j];
 int cheap=0;
 for(int u=-1;u<9;++u) {
  int a[10][10]={};for(int i=0;i<9;++i)
   for(int j=0;j<9;++j)a[i][j]=G[i][j];
  if(u>=0){a[9][9]=2;a[u][9]=a[9][u]=1;}
  int r=rank10(a);if(u<0)assert(r==6);else if(r<=6)++cheap;
 }
 if(cheap)++cheap_chart;
 assert(L>=-39 && L<=-37 && cheap<=(L==-37));
 if(L!=-39)return;
 std::vector<Row> opts;
 for(int i=0;i<9;++i)for(int j=i;j<9;++j){
  Row v{};++v[i];++v[j];int a[10][10]={};
  for(int y=0;y<9;++y){for(int x=0;x<9;++x)a[y][x]=G[y][x];a[y][9]=a[9][y]=v[y];}
  a[9][9]=2;if(rank10(a)<=6)opts.push_back(v);
 }
 for(unsigned i=0;i<opts.size();++i)for(unsigned j=i;j<opts.size();++j){
  int a[11][11]={};for(int y=0;y<9;++y){for(int x=0;x<9;++x)a[y][x]=G[y][x];
   a[y][9]=a[9][y]=opts[i][y];a[y][10]=a[10][y]=opts[j][y];}
  a[9][9]=a[10][10]=2;++probes;if(rank11(a)<=6)++orth;
 }
}
// Assign precisely the nonzero cross entries, in increasing position order; the all-zero tail is counted first.
void crosses(int pos,int left){
  ++tested;if(rank_le_six(G)){++survived;physics();}
  for(int e=pos;e<32;++e)for(int v=1;v<=left;++v){
    G[A[e]][B[e]]=G[B[e]][A[e]]=v;
    crosses(e+1,left-v);G[A[e]][B[e]]=G[B[e]][A[e]]=0;
  }
}
void radii(int j,int prev,int left){
  if(j==4){++types;crosses(0,left);return;}
  for(int v=prev;v<=left;++v){
    internal[j]=8+v;G[2*j][2*j+1]=G[2*j+1][2*j]=(internal[j]-19+21)%7;
    radii(j+1,v,left-v);
  }
}
int balanced_pairs(int n,int k){int q=n/k,r=n%k;return k*q*(q-1)/2+r*q;}
int main(){
  for(int i=0;i<7;++i)for(int j=0;j<7;++j)for(int k=0;k<7;++k)minusprod[i][j][k]=(k-i*j+70)%7;
  int n=0;for(int i=0;i<9;++i) {G[i][i]=2;
    for(int j=i+1;j<9;++j)if(i/2!=j/2){A[n]=i;B[n]=j;++n;}
  }

  assert(n==32);int low=100000;
  for(int x=0;x<=36;++x)low=std::min(low,balanced_pairs(x,4)+balanced_pairs(162-x,20)+balanced_pairs(108-x,20)+balanced_pairs(36+x,51));
  int L=14*36+9*8-balanced_pairs(9,2)-low;assert(L==-37);
  radii(0,0,4*19+L-4*8);
  std::printf("Gram sweep %llu; physical-rank candidates %llu; charts with a cheap vector %lld\n",tested,survived,cheap_chart);
  if(tested!=19226526 || survived!=2522 || cheap_chart==0) return 1;
  std::printf("L=-39 candidate cost-two pairs %lld; orthogonal %lld\n",probes,orth);
 assert(probes>0 && orth==0);std::puts("PASS nine/four independently jointly-long good additions <=1.");
}
