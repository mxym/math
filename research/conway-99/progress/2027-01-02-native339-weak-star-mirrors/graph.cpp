#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <numeric>
#include <cassert>
#include <cstdio>
using namespace std;using U=unsigned long long;int pc(U x){return __builtin_popcountll(x);}int n,k;int ec(int v){return min({v*(v-1)/2,3*v*v/8,(v*(v+1)-2*(v%3!=0))/3});}
U p(int i,int j){if(i>j)swap(i,j);return 1ULL<<(j*(j-1)/2+i);}
U canon(int n,U S){int d[11]={},a[11][11]={};for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(S&p(i,j))a[i][j]=a[j][i]=1,d[i]++,d[j]++;
 using V=vector<int>;array<V,11>key;V v(n);iota(v.begin(),v.end(),0);for(int i=0;i<n;i++){key[i]={int(i<k),d[i]};V b;for(int j=0;j<n;j++)if(a[i][j])b.push_back(20*(j<k)+d[j]);sort(b.begin(),b.end());key[i].insert(key[i].end(),b.begin(),b.end());}
 sort(v.begin(),v.end(),[&](int i,int j){return key[i]==key[j]?i<j:key[i]>key[j];});U best=~0ULL;
 auto go=[&](auto&&self,int at)->void{if(at==n){U s=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(a[v[i]][v[j]])s|=p(i,j);best=min(best,s);return;}int h=at+1;while(h<n&&key[v[h]]==key[v[at]])h++;do{self(self,h);}while(next_permutation(v.begin()+at,v.begin()+h));};go(go,0);return best;}
vector<U> gen(int n){if(!n)return {0};set<U>ret;for(U S:gen(n-1)){int adj[10]={};for(int j=1;j<n-1;j++)for(int i=0;i<j;i++)if(S&p(i,j))adj[i]|=1<<j,adj[j]|=1<<i;
 for(int mask=0;mask<(1<<(n-1));mask++){if(n<=k&&mask||n>k&&pc(mask)>3)continue;bool ok=true;for(int i=0;i<n-1;i++)if(mask>>i&1){if((adj[i]&mask)||(i>=k&&pc(adj[i])>=3)){ok=false;break;}}
  if(!ok)continue;U t=S|(U(mask)<<((n-1)*(n-2)/2));ret.insert(canon(n,t));}
 }return vector<U>(ret.begin(),ret.end());}
int bound(U S){int ad[10]={};U T=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(S&p(i,j))ad[i]|=1<<j,ad[j]|=1<<i;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if((ad[i]&ad[j])>>k)T|=p(i,j);
 if(S&T)return -1;
 int e[1024]={};U sub[1024]={};int full=(1<<n)-1;
 for(int m=1;m<=full;m++){int i=__builtin_ctz(m),r=m^(1<<i),v=pc(m);sub[m]=sub[r];for(int t=r;t;t&=t-1)sub[m]|=p(i,__builtin_ctz(t));int x=pc(T&sub[m]);e[m]=min({ec(v),v*(v-1)/2-x,(v*(v+1)-2*(v%3!=0)-x)/3});if(v>=3){int t=0;for(int h=m;h;h&=h-1)t+=e[m^(h&-h)];e[m]=min(e[m],t/(v-2));}if(pc(S&sub[m])>e[m])return -1;}
 return e[full]+e[(1<<k)-1]+pc(S);}
int main(int ac,char**av){n=atoi(av[1]);k=atoi(av[2]);int mx=-1,left=0;auto l=gen(n);for(U s:l){int a=bound(s);if(a>mx){mx=a;left=1;}else if(a==mx)left++;}printf("n%d k%d S %zu UB(2B) %d rem %d\n",n,k,l.size(),mx,left);}

