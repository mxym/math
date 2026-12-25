#include <algorithm>
#include <array>
#include <cstdint>
#include <vector>
#include <cassert>
using namespace std;using U=unsigned __int128;
int nbits(U a){return __builtin_popcountll((uint64_t)a)+__builtin_popcountll((uint64_t)(a>>64));}
int low(U a){return (uint64_t)a? __builtin_ctzll((uint64_t)a):64+__builtin_ctzll((uint64_t)(a>>64));}
int bc(int a){return __builtin_popcount((unsigned)a);}struct Model{
 int w[69],type[69],n=68,goal,yi,typename_y;int A[24]; U col[24]={},ban[69]={},B=(((U)1<<68)-1);
 unsigned call=0,cut=0;int lim;
 int cat(int x){if(bc(x)==3)return x&15?7:8;return !!(x&255)+2*!!(x&0xff00)+4*!!(x&0xff0000);}
 int count[9]={};
 bool finalcheck(int chosen){
  int blind=goal-chosen;if(blind<0||blind>7-!w[yi]||count[7]!=count[8])return false;
  for(int m : {3,6,5}){
    int ex=7^m,h=typename_y>=7?1:bc(typename_y&m);
    if(blind+count[ex]-count[m]!=3*h-2)return false;
  }return true;
 }
 bool rec(int one,int two,int chosen,U rem){
  if(++call>lim) {cut=1;return true;} // inconclusive may only survive
  if(!one&&!two)return finalcheck(chosen);
  if(chosen>=goal)return false;
  int k=-1,mi=1000,need=0;U cs=0;
  for(int f=one|two;f;f&=f-1){
   int j=__builtin_ctz(f);U r=rem&col[j];int s=nbits(r);bool t=two>>j&1;
   if(s<1+t)return false;
   int cost=t?s*(s-1)/2:s;
   if(cost<mi)k=j,mi=cost,cs=r,need=1+t;
  }
  assert(k>=0);int active=one|two;bool rr=false;U base=rem&~cs;
  for(U x=cs;x;x&=x-1){
   int i=low(x),a=w[i];if(a&~active)continue;
   int o=(one&~a)|(two&a),t=two&~a;
   ++count[type[i]];
   if(need==1)rr=rec(o,t,chosen+1,base&~ban[i]);
   else for(U y=(x&(x-1))&~ban[i];y;y&=y-1){
    int j=low(y),b=w[j];if(b&~(o|t))continue;
    ++count[type[j]];rr=rec((o&~b)|(t&b),t&~b,chosen+2,base&~ban[i]&~ban[j]);--count[type[j]];if(rr)break;
   }
   --count[type[i]];if(rr)return true;
  }return false;
 }
 int test(int A0[],int ws[],int limit){
  lim=limit;copy(A0,A0+24,A);copy(ws,ws+n,w);w[n]=0;
  for(int i=0;i<=n;i++){type[i]=cat(w[i]);if(i<n)for(int f=w[i];f;f&=f-1)col[__builtin_ctz(f)]|=(U)1<<i;}
  for(int i=0;i<=n;i++)for(int j=0;j<n;j++){int c=bc(w[i]&w[j]);if(i!=j&&c>2)return -2;if(i==j||c>=2)ban[i]|=(U)1<<j;}
  int incon=0;
  for(int i=0;i<=n;i++){
   yi=i;typename_y=type[i];goal=14-bc(w[i]);int one=0,two=0;U illegal=ban[i];
   for(int k=0;k<24;k++){int r=2-(int)((w[i]>>k)&1)-bc(A[k]&w[i]);if(r<0)return -3;if(r==0)illegal|=col[k];if(r==1)one|=1<<k;if(r==2)two|=1<<k;}
   // Same 016 high set is independent. Zero/one/two old neighbours already used.
   if(typename_y<7&&bc(typename_y)==2)for(int j=0;j<n;j++)if(type[j]==typename_y)illegal|=(U)1<<j;
   call=cut=0; bool r=rec(one,two,0,B&~illegal);
   if(!r)return i+1;incon+=cut;
  }return incon?0:100;
 }
};
extern "C" int rowtest(int *A,int *w,int lim){Model m;return m.test(A,w,lim);}
