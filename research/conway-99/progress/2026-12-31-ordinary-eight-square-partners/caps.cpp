#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <vector>
#include <cstdint>
using namespace std;using U=__uint128_t;using W=uint64_t;
int cnt(U x){return __builtin_popcountll(W(x))+__builtin_popcountll(W(x>>64));}
int lo(U x){return W(x)?__builtin_ctzll(W(x)):64+__builtin_ctzll(W(x>>64));}
U bit(int i){return U(1)<<i;}
U all=(bit(99)-1),S=(U(1)<<16)-1,nb[99];W adj[48];array<U,2> ini[48];int sel[48],target,cut,budget;
int DECKID;bool pass(int n){
 array<U,2> h[12];for(int i=0;i<n;i++)h[i]=ini[sel[i]];
 bool change=1;
 auto add=[&](int i,int s,U m){
  if((m&S&~ini[sel[i]][s])||(m&h[i][1-s]))return false;
  if(m&~h[i][s]){h[i][s]|=m;change=1;if(cnt(h[i][s])>8)return false;}return true;};
 while(change){change=0;
  for(int i=0;i<n;i++)for(int s=0;s<2;s++)
   for(int a=0;a<99;a++){int j=cnt(nb[a]&h[i][s]);if(j>4||(j&&(h[i][s]&bit(a))))return 0;
     if(j>2&&!add(i,1-s,bit(a)))return 0;}
  for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int t=0;t<2;t++){
   U a=h[i][0]&h[j][t],b=h[i][1]&h[j][1-t];
   if(cnt(a)<=1&&cnt(b)<=1)continue;
   U c=h[i][0]&h[j][1-t],d=h[i][1]&h[j][t];
   if(cnt(a)>2||cnt(b)>2||cnt(c)>1||cnt(d)>1)return false;
   for(auto y=a|b;y;y&=y-1){int k=lo(y);U opposite=(a&bit(k))?b:a;
    if(nb[k]&(c|d))return 0;
    if((opposite&((bit(k)&S)?all:S)&~nb[k]))return 0;}
   for(int s=0;s<2;s++){U g=s?b:a;if(cnt(g)!=2)continue;int x=lo(g),y=lo(g&(g-1));U need=nb[x]&nb[y];
    if(!add(i,!s,need)||!add(j,1-(s^t),need))return 0;}
  }
 }
 if(n==target){printf("DECKID %d ",DECKID);for(int i=0;i<n;i++)printf("%d:%llu,%llu,%llu,%llu ",sel[i],(unsigned long long)h[i][0],(unsigned long long)(h[i][0]>>64),(unsigned long long)h[i][1],(unsigned long long)(h[i][1]>>64));puts("");}return 1;
}
int checked=0,surv=0;void search(int k,W w){if(surv>=cut)return;
 if(k==target){checked++;if(pass(k))surv++;return;}
 while(__builtin_popcountll(w)+k>=target){int i=__builtin_ctzll(w);sel[k]=i;w&=w-1;search(k+1,w&adj[i]);if(surv>=cut)return;}
}
int main(int ac,char**av){target=ac>1?atoi(av[1]):10;cut=ac>2?atoi(av[2]):1000000;int begin=ac>3?atoi(av[3]):0,end=ac>4?atoi(av[4]):10000;int a[16];for(auto&x:a)scanf("%d",&x);int n;scanf("%d",&n);for(int i=0;i<n;i++){for(int j=0;j<16;j++){int x;scanf("%d",&x);if(x)ini[i][x<0]|=bit(j);}unsigned long long e;scanf("%llu",&e);adj[i]=e;}
 int nd;scanf("%d",&nd);int none=0;long long tot=0;
 for(int d=0;d<nd;d++){int id;scanf("%d",&id);for(int i=0;i<16;i++)nb[i]=a[i];for(int t=16;t<99;t++){int m;scanf("%d",&m);nb[t]=m;for(int i=0;i<16;i++)if(m>>i&1)nb[i]|=bit(t);}
  if(d<begin||d>=end)continue;DECKID=id;checked=surv=0;search(0,(W(1)<<n)-1);printf("%d %d %d %d\n",d,id,checked,surv);fflush(stdout);none+=surv==0;tot+=surv;}
 fprintf(stderr,"zero %d / %d, survivors %lld\n",none,min(end,nd)-begin,tot);}

