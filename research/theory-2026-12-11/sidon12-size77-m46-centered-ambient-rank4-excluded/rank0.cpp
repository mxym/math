
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
using U=uint64_t;
int Q(int x){ return ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1))&1; }
int sg(int x,int y){return 1-2*(__builtin_popcount(x&y)&1);}
int main(){
 vector<array<int,2>> actual;
 static int8_t W[65536][16]; static int8_t E[65536]; vector<int> C[17];
 int K[16];for(int x=0;x<16;x++){K[x]=0;for(int u=0;u<16;u++)K[x]+=sg(x,u)*(1-2*Q(u));assert(K[x]==4||K[x]==-4);K[x]/=4;}
 for(int m=0;m<65536;m++){
  int s=__builtin_popcount(m);C[s].push_back(m);
  W[m][0]=s;
  for(int u=1;u<16;u++){int y=0;for(int x=0;x<16;x++)if(m>>x&1)y+=sg(x,u);W[m][u]=y;}
  for(int x=0;x<16;x++)if(m>>x&1)E[m]+=K[x];
 }
 int R[]={0,32,48,56,64,72,80,96,128};
 for(int e0:{-6,-14}){
  U n=0,zf=0,mf=0,gf=0,pass=0;int sample=0;
  for(int c=0;c<=16+e0;c++)for(int D0:C[c])if(!(D0&1))for(int D1:C[c-e0]){
   n++;int w=248+8*E[D1],T=w/8;
   int zero=0,lo=0,hi=0;U opt[16];
   for(int u=0;u<16;u++){
    int e=W[D0][u]+(Q(u)?1:-1)*W[D1][u];
    zero+=e==-6;
    opt[u]=0;
    for(int rho:R){int l=rho/4+6+e;
     if(l<0||l>rho||l==1||(!u&&l)||rho>w)continue;
     opt[u]|=U(1)<<(rho/8);
    }
   }
   if((16-zero)*32>w)continue;
   zf++;
   bool good=true;
   for(U x:opt)if(x){lo+=__builtin_ctzll(x);hi+=63-__builtin_clzll(x);}else {good=false;break;}
   if(!good||lo>T||hi<T)continue;
   mf++;
   U dp=1,mask=(U(2)<<T)-1;
   for(U x:opt){U cur=0;while(x){int b=__builtin_ctzll(x);x&=x-1;cur|=dp<<b;}dp=cur&mask;}
   if((dp>>T&1)==0)continue;
   pass++;
   assert(e0==-6&&zero==6&&T==40&&E[D1]==9);
   actual.push_back({D0,D1});
   assert(opt[0]&1);
   for(int u=0;u<16;u++){
    int e=W[D0][u]+(Q(u)?1:-1)*W[D1][u];
    assert(e==-6||e==0);
   }
   if(sample++<8)printf("SAMPLE %d %d %d %d %d %d %d\n",e0,D0,D1,E[D1],w,zero,lo);
  }
  assert(n==(e0==-6?44352165:465));
  assert(zf==mf&&mf==pass&&pass==(e0==-6?6:0));
  printf("RESULT %d %llu %llu %llu %llu\n",e0,(unsigned long long)n,(unsigned long long)zf,(unsigned long long)mf,(unsigned long long)pass);fflush(stdout);
 }
 sort(actual.begin(),actual.end());
 vector<array<int,2>> expected={{4576,36727},{7696,34807},{8748,51063},{17482,42871},{34950,38775},{57616,34687}};
 assert(actual==expected);
 puts("RANK0 EXHAUSTIVE: true masks exactly six");
 return 0;
}
