#include <bitset>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
using B=unsigned __int128;
const int n=84,m=512;
int P[n],N[n];
B bit(int i){return B(1)<<i;}
int pc(B x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
int idx(B x){assert(x);if((unsigned long long)x)return __builtin_ctzll(x);return 64+__builtin_ctzll(x>>64);}
#define IN(i,mask) for(B _##i=(mask),i; _##i && ((i=idx(_##i)),1); _##i&=_##i-1)
struct Axis{B pos,neg;};
struct Ticket{B e[n],z[n],V;Axis f[2];} T[3][m];
B w[n];
void init(){
 for(int i=0;i<n;i++){assert(bool(cin>>P[i]>>N[i]));}
 for(int i=0;i<7;i++)for(int j=7;j<14;j++)if(pc(P[i]&N[j])%2)w[i]|=bit(j),w[j]|=bit(i);
 for(int j=14;j<n;j++)for(int i:{P[j]-1,N[j]+6})w[i]|=bit(j),w[j]|=bit(i);
 for(auto &L:T)for(auto&t:L){
  int a[2][16];
  for(auto&r:a)for(int&x:r)assert(bool(cin>>x));
  for(int k=0;k<2;k++){
   Axis&f=t.f[k];
   for(int i=0;i<16;i++)(i<8?f.pos:f.neg)|=bit(a[k][i]);
   assert(pc(f.pos|f.neg)==16);
   t.V|=f.pos|f.neg;
   for(int i=0;i<8;i++){int mask;assert(bool(cin>>mask));for(int j=0;j<8;j++)if(mask>>j&1){
      int u=a[k][i],v=a[k][j+8];
      t.e[u]|=bit(v);t.e[v]|=bit(u);
   }}
   for(int i:a[k])t.z[i]|=f.pos|f.neg;
  }
  IN(i,t.V)t.z[i]&=~t.e[i];
  IN(i,t.V){
    assert(!(w[i]&t.z[i]));
    assert(((t.e[i]&~w[i])&(i<14?~B(0):(bit(14)-1)))==0);
  }
 }
}
bool ang(Axis f,Axis g){
 int a=pc(f.pos&g.pos),b=pc(f.pos&g.neg),c=pc(f.neg&g.pos),d=pc(f.neg&g.neg);
 if(max({a,b,c,d})>2)return false;
 if(max(a,d)==2&&!(a==d&&b==c&&b<=1))return false;
 if(max(b,c)==2&&!(b==c&&a==d&&a<=1))return false;
 return true;
}
const B all=bit(n)-1,br=all&~(bit(14)-1);
struct World{
 B G[n],U[n];
 bool changed=false;
 int rounds=0;
 bool set1(int i,B M){
   M&=~G[i];if(!M)return true;
   if(M&~U[i])return false;
   G[i]|=M;U[i]^=M;changed=true;
   IN(j,M){G[j]|=bit(i);U[j]&=~bit(i);}return true;
 }
 bool set0(int i,B M){
   if(M&G[i])return false;
   M&=U[i];if(!M)return true;
   U[i]^=M;changed=true;IN(j,M)U[j]&=~bit(i);return true;
 }
 bool range(int i,B M,int lo,int hi){
   int a=pc(G[i]&M),b=pc(U[i]&M);
   if(hi<lo||a>hi||a+b<lo)return false;
   if(!b)return true;
   if(a==hi)return set0(i,M&U[i]);
   if(a+b==lo)return set1(i,M&U[i]);
   return true;
 }
 int go(Ticket**L,int K){
  for(int i=0;i<n;i++){
   G[i]=w[i];U[i]=i<14?0:(br&~bit(i));
   for(int j=0;j<K;j++){G[i]|=L[j]->e[i];U[i]&=~L[j]->z[i];}
   for(int j=0;j<K;j++)if(G[i]&L[j]->z[i])return 10;
   U[i]&=~G[i];
  }
  return more(L,K);
 }
 int more(Ticket**L,int K){
  do{
   changed=false;rounds++;
   for(int i=14;i<n;i++){
    if(!range(i,br,9,9))return 11;
    for(int j=0;j<14;j++){
     int need=2-bool(w[j]&bit(i));
     if(!range(i,w[j],need,need))return 12;
    }
   }
   for(int k=0;k<K;k++)for(auto f:L[k]->f){
    B H=0;int dbl=0;
    IN(i,all&~(f.pos|f.neg)){
      int a=pc(G[i]&f.pos),b=pc(G[i]&f.neg);
      int lo=max(a,b),hi=min({2,pc((G[i]|U[i])&f.pos),pc((G[i]|U[i])&f.neg)});
      if(lo>hi)return 13;
      if(lo==2)H|=bit(i),dbl++;
      if(!range(i,f.pos,lo,hi)||!range(i,f.neg,lo,hi))return 14;
    }
    if(dbl>8)return 15;
    IN(i,H)if(!set0(i,H))return 16;
   }
   for(int i=14;i<n;i++)for(int j=14;j<i;j++){
    int a=pc(G[i]&G[j]);
    int b=a+bool(G[i]&bit(j));
    if(b>2)return 17;
    if(a==2&&!set0(i,bit(j)))return 18;
    if(b==2&&(!set0(i,G[j]&U[i])||!set0(j,G[i]&U[j])))return 19;
   }
  }while(changed);
  return 0;
 }
};

long long fails[30];

int leaves=0,nodes=0;
void dfs(Ticket*t,World W){
 nodes++;
 int c=W.more(&t,1);if(c){fails[c]++;return;}
 IN(i,t->V)if(W.U[i]&t->V){
   B v=bit(idx(W.U[i]&t->V));
   World X=W;
   if(X.set0(i,v))dfs(t,X);
   if(W.set1(i,v))dfs(t,W);
   return;
 }
 leaves++;cout<<"CASE "<<(t-T[0])<<"\n";for(auto f:t->f){IN(i,f.pos)cout<<int(i)<<" ";IN(i,f.neg)cout<<int(i)<<" ";cout<<"\n";}
 for(int i=0;i<84;i++){for(int j=0;j<84;j++)cout<<(W.G[i]&bit(j)?'1':W.U[i]&bit(j)?'?':'0');cout<<"\n";}
}
int main(){init();for(int j=0;j<512;j++){Ticket&t=T[0][j];Ticket*L[]={&t};World W;if(W.go(L,1))continue;
 int k=leaves;dfs(&t,W);cout<<j<<" "<<leaves-k<<"\n";
}
cout<<nodes<<" nodes "<<leaves<<" leaves"<<endl;
for(int j=10;j<20;j++)cout<<j<<":"<<fails[j]<<" ";cout<<endl;
}
