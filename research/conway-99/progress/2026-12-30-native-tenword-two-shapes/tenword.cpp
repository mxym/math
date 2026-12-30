#include <algorithm>
#include <cstdio>
#include <numeric>
#include <vector>
#include <array>
#include <set>
#include <cassert>
#include <cstdlib>
#include <map>
using namespace std;using ll=long long;
int n; int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int edge(ll G,int i,int j){return i!=j && (G>>pos(i,j)&1);}
ll canon(ll G){int col[10]={},c[10]={},a[10]={}; int k=1;
 while(true){array<ll,10> sig{}, vals{};for(int i=0;i<n;i++){sig[i]=col[i]*(1LL<<40);for(int j=0;j<n;j++) if(edge(G,i,j)) sig[i]+=1LL<<(4*col[j]);vals[i]=sig[i];}
 sort(vals.begin(),vals.begin()+n);int kk=unique(vals.begin(),vals.begin()+n)-vals.begin();for(int i=0;i<n;i++)c[i]=lower_bound(vals.begin(),vals.begin()+kk,sig[i])-vals.begin();copy(c,c+n,col);if(k==kk)break;k=kk;}
 for(int i=0;i<n;i++)a[i]=i;sort(a,a+n,[&](int i,int j){return make_pair(c[i],i)<make_pair(c[j],j);});
 ll best=1LL<<50;auto rec=[&](auto&self,int st,ll now)->void{if(st==n){best=min(best,now);return;}int end=st+1;while(end<n&&c[a[st]]==c[a[end]])end++;do{ll b=now;for(int j=st;j<end;j++)for(int i=0;i<j;i++)b|=(ll)edge(G,a[i],a[j])<<pos(i,j);if(b<best)self(self,end,b);}while(next_permutation(a+st,a+end));};rec(rec,0,0);return best;}


static ll cut[1024];
int main(int argc,char**av){
 assert(argc==2);FILE*f=fopen(av[1],"rb");assert(f);n=10;for(int b=0;b<1024;b++)for(int j=0;j<10;j++)for(int i=0;i<j;i++)if((b>>i^b>>j)&1)cut[b]|=1ll<<pos(i,j);
 set<ll>L;int nb=0,s1=0,s2=0;ll q;
 while(fread(&q,8,1,f)){
  nb++;for(int i=0;i<9;i++){int d=0;for(int j=0;j<9;j++)d+=edge(q,i,j);if(d&1)q|=1ll<<pos(i,9);}
  int m=__builtin_popcountll(q);if((m&3)!=2)continue;s1++;bool ok=true;
  for(int b=0;b<1024&&ok;b++){int h=2*__builtin_popcount(b)-10;if(h<0)continue;int z=__builtin_popcountll(q&cut[b]);int q2=70+4*h*h-7*m+14*z;ok=!(q2&1)&&q2>=22*h&&(((q2/2)-11*h)%2==0)&&(!(!h&&q2&&q2<56));}
  if(ok){s2++;L.insert(canon(q));}}
 fprintf(stderr,"ten-word n9 %d parity %d all-half %d unique %zu\n",nb,s1,s2,L.size());for(ll g:L)printf("%lld\n",g);}
