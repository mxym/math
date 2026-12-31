#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <utility>
using namespace std;
int M[12][12],a[8],z;
unsigned ct[7];
const int p=251;
int inv[p];
// Gaussian elimination modulo 251; stop at the seventh pivot.
int rk(int A[8][8]){
 int B[8][8]={};for(int i=0;i<8;i++)for(int j=0;j<8;j++)B[i][j]=A[i][j]+p;
 int r=0;
 for(int j=0;j<8;j++){
  int q=r;while(q<8 && B[q][j]%p==0)q++;
  if(q==8)continue;
  if(q!=r)swap(B[q],B[r]);
  int k=inv[B[r][j]%p];
  for(int i=r+1;i<8;i++){
   int l=(B[i][j]*k)%p;
   for(int h=j+1;h<8;h++)B[i][h]=(B[i][h]+p*p*3-l*(B[r][h]%p))%p;
  }
  if(++r>=7)return r;
 }
 return r;
}
int pop(int x){return __builtin_popcount((unsigned)x);}
int main(){
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
 int n;cin>>n;assert(n==486);for(auto&r:M)for(auto&x:r)cin>>x;
 int k=0;
 constexpr int T=252,U=227;
 vector<pair<int,int>> ij;
 for(int i=0;i<8;i++)for(int j=0;j<i;j++)if(i!=0&&i!=2&&j!=0&&j!=2)ij.emplace_back(i,j);
 for(;k<n;k++){
  for(auto&x:a)cin>>x;cin>>z;
  for(int m=0;m<32768;m++){
   int e[8]={};
   auto put=[&](int i,int j){e[i]|=1<<j;e[j]|=1<<i;};
   for(int l=m;l;l&=l-1){auto [i,j]=ij[__builtin_ctz(l)];put(i,j);}
   // Edges among the other six vertices are free. Each row now
   // determines its two edges to 0 and 2, one from each parity.
   for(int i:{1,3,4,5,6,7}){
    if(!(pop(e[i]&T)&1))put(i,2);
    if((pop(e[i]&U)^(z>>i))&1)put(i,0);
   }
   if(!(pop(e[0]&T)&1))put(0,2);
   ct[0]++;
   bool ok=1;for(int i:{0,2})if(!(pop(e[i]&T)&1)||((pop(e[i]&U)^(z>>i))&1))ok=0;
   if(!ok)continue;
   ct[1]++;
   int A[8][8];int tt=0,uu=0,tu=0;
   for(int i=0;i<8;i++)for(int j=0;j<8;j++){
    int b=A[i][j]=i==j?52:M[a[i]][a[j]]-33*(e[i]>>j&1);
    if(T>>i&1){if(T>>j&1)tt+=b;if(U>>j&1)tu+=b;}
    if((U>>i&1)&&(U>>j&1))uu+=b;
   }
   // Necessary for T and U to lift to integral kernel vectors.
   if(tt%8||uu%8||tu%4)continue;
   ct[2]++;
   if(rk(A)>6)continue;
   ct[3]++;
   cout<<k<<" "<<m;for(int w:e)cout<<" "<<w;cout<<"\n";
  }
 }
 cerr<<"all / parity / lifted / modular "<<ct[0]<<' '<<ct[1]<<' '<<ct[2]<<' '<<ct[3]<<'\n';
 assert(cin && ct[0]==15925248 && ct[1]==15925248 && ct[2]==279936 && ct[3]==10340);
}
