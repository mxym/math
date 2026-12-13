#include <array>
#include <cassert>
#include <iostream>
#include <string>
using namespace std;
using U=__uint128_t;
struct Stripe {U a,b;};
const U all=(U(1)<<77)-1,low=(U(1)<<66)-1;
Stripe add(Stripe x,Stripe y){
 U p=all^x.a^x.b,q=all^y.a^y.b;
 return {(x.a&q)|(x.b&y.b)|(p&y.a),(x.b&q)|(x.a&y.a)|(p&y.b)};
}
Stripe read(){
 string s;cin>>s;assert(s.size()==77);
 U a=0,b=0;
 for(int i=0;i<77;++i){
  if(s[i]=='1')a|=U(1)<<i;
  else if(s[i]=='2')b|=U(1)<<i;
  else assert(s[i]=='0');
 }
 return {a,b};
}
array<Stripe,6561> L,R;
U adj[66]{};
void table(array<Stripe,6561>& X){
 int n=1;
 for(int j=0;j<8;j++){
  Stripe y=read();
  for(int k=n-1;k>=0;--k){
   auto z=X[k];X[3*k]=z;X[3*k+1]=add(z,y);X[3*k+2]=add(z,{y.b,y.a});
  }
  n*=3;
 }
}
int main(){
 L[0]=read();table(L);table(R);
 for(int i=0;i<308;i++){
  int u,v;cin>>u>>v;
  assert(0<=u&&u<v&&v<66&&!(adj[u]&(U(1)<<v)));
  adj[u]|=U(1)<<v;
 }
 string extra;assert(cin&&!(cin>>extra));
 int id=0,n=0;
 for(auto x:L)for(auto y:R){
  auto z=add(x,y);
  U k=z.a&low;
  while(k){
   int i=(unsigned long long)k?__builtin_ctzll((unsigned long long)k):64+__builtin_ctzll((unsigned long long)(k>>64));
   if(adj[i]&k)break;
   k&=k-1;
  }
  if(!k){
   ++n;
   cout<<id<<" ";
   for(int i=0;i<77;i++)cout<<(z.a>>i&1?'1':z.b>>i&1?'2':'0');
   cout<<"\n";
  }
  ++id;
 }
 cout<<"END "<<id<<" "<<n<<"\n";
}
