#include <array>
#include <vector>
#include <cstdlib>
#include <cassert>
#include <cstdio>
#include <sstream>
#include <fstream>
#include <iostream>
#include <map>
using namespace std;using U=unsigned long long;int inv[103];
int r2(array<U,52>a){U piv[52]={};for(U &r:a)while(r){int k=__builtin_ctzll(r);if(!piv[k]){piv[k]=r;break;}r^=piv[k];}int s=0;for(U x:piv)if(x)s++;return s;}
int r103(const array<U,52>&adj){int a[52][52];for(int i=0;i<52;i++)for(int j=0;j<52;j++)a[i][j]=(104+27*(i==j)-9*int(adj[i]>>j&1))%103;
 int r=0;for(int j=0;j<52;j++){
  int k=r;while(k<52&&!a[k][j])k++;if(k==52)continue;
  for(int i=j;i<52;i++)swap(a[k][i],a[r][i]);for(int i=r+1;i<52;i++)if(a[i][j]){int c=(a[i][j]*inv[a[r][j]])%103;
   for(int h=j;h<52;h++)a[i][h]=(a[i][h]+103*103-c*a[r][h])%103;
  }r++;
 }return r;
}
int main(){for(int j=1;j<103;j++)for(int i=1;i<103;i++)if(j*i%103==1)inv[j]=i;
 ifstream ib("boards36.txt");vector<array<U,36>>base;while(1){array<U,36> row;for(auto&u:row)ib>>hex>>u;if(!ib)break;base.push_back(row);}
 string l;map<int,int>h2,hp;int count=0;while(getline(cin,l)){if(l.empty()||l[0]!='B')continue;istringstream is(l);char mm;int k,j;is>>mm>>k>>j;array<U,52>A={};copy(base[k].begin(),base[k].end(),A.begin());for(int i=36;i<52;i++){is>>hex>>A[i];for(U w=A[i];w;w&=w-1)A[__builtin_ctzll(w)]|=1ull<<i;}
  array<U,52>K;for(int i=0;i<52;i++)K[i]=((1ull<<52)-1)^A[i]^(1ull<<i);
  h2[r2(K)]++;hp[r103(A)]++;count++;
 }printf("Independent full rows: %d; GF2",count);for(auto [k,n]:h2)printf(" %d:%d",k,n);printf("; GF103");for(auto[k,n]:hp)printf(" %d:%d",k,n);puts("");assert(count==93888&&hp.begin()->first>44);
}
