#include<bits/stdc++.h>
using namespace std;
using U=unsigned long long;
U bit(int i){return U(1)<<i;}
int ch(int x){return 1-2*__builtin_parity(x);}
int first(U x){return __builtin_ctzll(x);}
#define EACH(i,m) for(U v##i=(m),i;v##i&&(i=first(v##i),true);v##i&=v##i-1)
int tested=0,kept=0;
void process(U x){
 tested++;
 for(int i=1;i<64;i++){
    int v=0;EACH(y,x)v+=ch(y&i);
    if(v!=0&&abs(v)!=4)return;
 }
 vector<U> pp;
 EACH(i,x)EACH(j,x)if(i<j)EACH(k,x)if(j<k&&(i^j^k)>k&&(x&bit(i^j^k)))
   pp.push_back(bit(i)|bit(j)|bit(k)|bit(i^j^k));
 assert(pp.size()==3);
 U span=1,used=0;
 for(U p:pp){
   assert(!(p&used));used|=p;
   EACH(i,p){
     int a=i^first(p);U y=span;
     EACH(z,span)y|=bit(z^a);
     span=y;
   }
 }
 assert(used==x&&__builtin_popcountll(span)==16);
 for(int i=0;i<3;i++)for(int j=0;j<i;j++){
   assert(!(span&bit(first(pp[i])^first(pp[j]))));
   EACH(s,pp[i])EACH(t,pp[j]){
      int a=s^first(pp[i]),b=t^first(pp[j]);
      assert(!a||a!=b);
   }
 }
 kept++;
}
U b=bit(0)|bit(1)|bit(2)|bit(4)|bit(8)|bit(16)|bit(32);
void gen(int n,int d,U x,int t){
 if(n==4){if(t>=d&&!(b&bit(t)))process(x|bit(t));return;}
 for(int i=d;i<64;i++)if(!(b&bit(i)))gen(n+1,i+1,x|bit(i),t^i);
}
extern "C" int run(){
 gen(0,3,b,63);
 fprintf(stderr,"COMPLETE: %d tested, %d retained, all three-plane form\n",tested,kept);
 return 0;
}
int main(){return run();}
