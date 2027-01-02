// Given Q genuinely marked fields and g other fields, all are allowed as high in this upper bound.
// On the five-mate face at most e + ec(active_strong) nonexceptional pairs, and the
// exceptional pairs require two distinct high side vertices with signatures (4,18) per hub edge.
// Distinct sides over a fixed hub edge. Exhaust every 4-graph on <=7 labelled vertices,
// and every possible set of 11 edges between the first Q vertices.
#include <iostream>
#include <algorithm>
#include <cassert>
#include <vector>
#include <numeric>
#include <array>
using namespace std;
int pc(int a){return __builtin_popcount(a);}int ec(int n){return min({n*(n-1)/2,3*n*n/8,(n*(n+1)-2*(n%3!=0))/3});}
int run(int Q,int g){
 int n=Q+g,m=n*(n-1)/2,h=Q*(Q-1)/2,cap=0;
 assert(Q>=2&&n<=7);
 int pairs[8][8]={},sub[128]={},sz[128]={};
 for(int j=1;j<n;j++)for(int i=0;i<j;i++)pairs[j][i]=pairs[i][j]=1<<(j*(j-1)/2+i);
 for(int S=1;S<(1<<n);S++){int i=__builtin_ctz(S),r=S^(1<<i);sub[S]=sub[r];for(int t=r;t;t&=t-1)sub[S]|=pairs[i][__builtin_ctz(t)];sz[S]=pc(S);}
 vector<array<int,21>> maps;int ord[]={0,1,2,3,4,5,6};
 do{do{array<int,21>b={};for(int j=1;j<n;j++)for(int i=0;i<j;i++)b[j*(j-1)/2+i]=pairs[ord[i]][ord[j]];maps.push_back(b);}while(next_permutation(ord+Q,ord+n));}while(next_permutation(ord,ord+Q));
 vector<bool> seen(1<<m);
 for(int G=0;G<(1<<m);G++){
  if(seen[G])continue;for(const auto& z:maps){int w=0;for(int t=G;t;t&=t-1)w|=z[__builtin_ctz(t)];seen[w]=true;}
  int e=pc(G);if(e>ec(n)||e+h*((n-2)/2)<=cap)continue;
  bool ok=1;for(int S=1;S<(1<<n)&&ok;S++)if(pc(G&sub[S])>ec(sz[S]))ok=0;
  if(!ok)continue;
  int A[8]={};for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(G&pairs[i][j]){A[i]|=1<<j;A[j]|=1<<i;}
  int none=((1<<h)-1)&~G;
  for(int H=none;;H=(H-1)&none){
   if(e+pc(H)*((n-2)/2)>cap&&3*e+2*pc(H)<=n*(n+1)-2*(n%3!=0)){
    int V[8]={};
    for(int j=0;j<Q;j++)for(int i=0;i<j;i++)if(H&pairs[i][j]){V[i]|=1<<j;V[j]|=1<<i;}
    int s=0;for(int i=0;i<Q;i++)for(int j=0;j<i;j++)if(H&pairs[i][j])
      s+=pc((A[i]^A[j])&~(V[i]|V[j]))/2;
    cap=max(cap,e+s);
   }
   if(!H)break;
  }
 }
 return cap;
}
int main(){for(int n=4;n<=7;n++)for(int q=n;q<=n;q++){int k=run(q,n-q);cout<<q<<" "<<n-q<<" "<<k<<endl;}}

