#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <utility>
using namespace std;
using U=uint64_t;
int wt(U z){return __builtin_popcountll(z);}int bit(U z){return __builtin_ctzll(z);}
struct Board{
 int n;U R[3],C[3],A[40]{},cap[40]{};int nu[40]{},zero[40]{},cp[40][40]{};
 bool read(){if(!(cin>>n))return false;for(auto&r:R)cin>>r;for(int i=0;i<n;i++)cin>>A[i];return true;}
 void prep(){
   for(int p=0;p<3;p++){C[p]=A[bit(R[p])]|A[bit(R[p]&(R[p]-1))];assert(wt(C[p])==10);}
   for(int i=0;i<n;i++){nu[i]=12+8*(int(R[0]>>i&1)-int(C[0]>>i&1))+2*(wt(A[i]&R[0])-wt(A[i]&C[0]));zero[i]=14-nu[i]-wt(A[i]);assert(nu[i]>=0&&zero[i]>=0);
    for(int p=0;p<3;p++)assert(nu[i]==12+8*(int(R[p]>>i&1)-int(C[p]>>i&1))+2*(wt(A[i]&R[p])-wt(A[i]&C[p])));
    for(int j=0;j<i;j++){cp[i][j]=2-int(A[i]>>j&1)-wt(A[i]&A[j]);assert(cp[i][j]>=0);if(cp[i][j]){cap[i]|=1ull<<j;cap[j]|=1ull<<i;}}
   }
 }
 int cnt[2]{},hit[2][40]{},co[40][40]{};vector<pair<int,U>> col;
 void visit(U T,U cand){
   int val=wt(T&R[0])-wt(T&C[0]);bool ok=true;for(int p=1;p<3;p++)if(val!=wt(T&R[p])-wt(T&C[p]))ok=false;
   if(ok){
    U all=R[0]|R[1]|R[2];bool got=false;
    for(int y=0;y<2;y++){
     if(!y&&(T&all))continue;int h=12-4*y+2*val;if(h<4*y||h+wt(T)>14)continue;
     bool fit=true;for(U a=T;a;a&=a-1){int i=bit(a);if(!(y?nu[i]:zero[i]))fit=false;}if(!fit)continue;
     cnt[y]++;for(U a=T;a;a&=a-1)hit[y][bit(a)]++; got=true;col.push_back({y,T});
    }
    if(got)for(U a=T;a;a&=a-1)for(U b=a&(a-1);b;b&=b-1){int i=bit(a),j=bit(b);co[j][i]++;}
   }
   for(U c=cand;c;c&=c-1){int j=bit(c);U t=T|(1ull<<j);if(wt(t)>14)continue;
    bool poss=true;for(int i=0;i<n;i++)if(wt(A[i]&t)+int(t>>i&1)>2)poss=false;
    if(poss)visit(t,(c&(c-1))&cap[j]);}
 }
 bool possible(){
  for(int i=0;i<n;i++){if(nu[i]>0&&!hit[1][i])return false;if(zero[i]>0&&!hit[0][i])return false;
   for(int j=0;j<i;j++)if(cp[i][j]>0&&!co[i][j])return false;
  }return true;
 }
};

int main(){int i,j;while(cin>>i>>j){Board b{};if(!b.read())break;
 b.prep();b.visit(0,(1ull<<b.n)-1);cout<<b.col.size();for(auto [y,T]:b.col)cout<<" "<<((T<<1)|y);cout<<'\n';}}
