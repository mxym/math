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
bool okps(ll g,int mask){
 int u[11],k=0;for(int b=mask;b;b&=b-1)u[k++]=__builtin_ctz(b);if(!k)return true;
 ll A[11][11];for(int i=0;i<k;i++)for(int j=0;j<k;j++)A[i][j]=i==j?2:-edge(g,u[i],u[j]);
 ll last=1;for(int j=0;j<k;j++){ll t=A[j][j];if(t<0)return false;if(t==0){for(int h=j+1;h<k;h++)if(A[j][h])return false;continue;}for(int i=j+1;i<k;i++)for(int h=j+1;h<k;h++){ll x=A[i][h]*t-A[i][j]*A[j][h];assert(x%last==0);A[i][h]=x/last;}last=t;}return true;}
int main(){set<ll>L{0};for(n=2;n<=9;n++){set<ll>C;for(ll g:L)for(int a=0;a<(1<<(n-1));a++){ll v=g|((ll)a<<((n-1)*(n-2)/2));if(okps(v,(1<<n)-1))C.insert(canon(v));}L.swap(C);for(ll g:L)printf("%d %lld\n",n,g);}}
