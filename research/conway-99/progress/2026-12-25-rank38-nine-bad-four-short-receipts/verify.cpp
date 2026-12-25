// C++17, exact finite field and integer arithmetic only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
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

int pop(int n){int v=0;while(n){n&=n-1;++v;}return v;}
long long hats=0;int mn335=19,mntotal=20,mnWithout16=19;
int lpmin=0,lpmax=-100;
void physics(){
  int x[9][9],L=0;for(int i=0;i<9;++i){
    x[i][i]=0;for(int j=0;j<i;++j){
      int v=(i/2==j/2 ? internal[i/2]-19:G[i][j]);
      x[i][j]=x[j][i]=v;L+=v;
    }
  }
  assert(L>=-39 && L<=-37);
  assert(*std::max_element(internal,internal+4)<=10);
  bool s_nonzero=false;for(int i=0;i<9;++i){
    int u=2;for(int j=0;j<9;++j)u+=x[i][j];if(u%7!=0)s_nonzero=true;
  } assert(s_nonzero); // sum is not orthogonal to the entire list; not native zero
  for(int H=0;H<256;++H){ // complement gives opposite naming
    int n=pop(H);if(n!=4&&n!=5)continue;
    bool ok=true;
    for(int bits=0;bits<16;++bits){ // all long five-transversals
      int ids[5];for(int k=0;k<4;++k)ids[k]=2*k+((bits>>k)&1);ids[4]=8;
      int nh=0;for(int i:ids)nh+=(H>>i)&1;
      if(nh<2 || nh>3){ok=false;break;}
      for(int i:ids)for(int j:ids)if(i<j && !((H>>i ^ H>>j)&1)){
       if(x[i][j]>1)ok=false;
       for(int k:ids)if(k>j && !((H>>i ^ H>>k)&1) && x[i][j]+x[i][k]+x[j][k]>1)ok=false;
      }
    }
    if(!ok)continue;
    ++hats;int a=0,b=0;
    for(int i=0;i<9;++i)for(int j=i+1;j<9;++j)if(!((H>>i ^ H>>j)&1)){
      a+=x[i][j]==0;b+=x[i][j]==1;
    }
    mn335=std::min(mn335,a);mntotal=std::min(mntotal,a+b);
    if(internal[0]>=9){assert(L==-37 && internal[0]==9 && internal[2]==10 && internal[3]==10);mnWithout16=std::min(mnWithout16,a);}
    lpmin=std::min(lpmin,L);lpmax=std::max(lpmax,L);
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
  std::printf("shapes %llu; grams %llu; rank<=6 %llu; named hat tables %lld; L %d..%d; min335 %d; 335+333 %d; no016 min335 %d\n",types,tested,survived,hats,lpmin,lpmax,mn335,mntotal,mnWithout16);
  if(tested!=19226526 || survived!=2522 || mn335!=8 || mntotal!=12 || mnWithout16!=11 || lpmin!=-39 || lpmax!=-37) return 1;
  std::puts("PASS unrestricted nine-bad four-short classification and genuine-field receipts.");
}
