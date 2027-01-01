#include <cstdio>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <array>
#include <set>
#include <unordered_set>
#include <cstdlib>
using namespace std;
using U=uint64_t;
int A[13],n,up;
int sz(int b){return __builtin_popcount((unsigned)b);}
int fr(int b){return __builtin_ctz((unsigned)b);}
using P=vector<int>;
U canon(P p){
 for(;;){P q;for(int C:p){
  vector<pair<U,int>> T;for(int Z=C;Z;Z&=Z-1){int i=fr(Z);U c=0;for(int D:p)c=16*c+sz(A[i]&D);T.push_back({c,i});}
  sort(T.begin(),T.end());U last=~U(0);
  for(auto [c,i]:T){if(c!=last)q.push_back(0),last=c;q.back()|=1<<i;}
 }
 bool done=q.size()==p.size();p.swap(q);if(done)break;}
 int j=-1;for(int i=0;i<(int)p.size();i++)if(sz(p[i])>1&&(j<0||sz(p[i])<sz(p[j])))j=i;
 if(j<0){U g=0;int k=0;for(int i=0;i<n;i++)for(int l=0;l<i;l++,k++)
   if(A[fr(p[i])]&p[l])g|=U(1)<<k;return g;}
 U ans=~U(0);int reps=0;
 for(int Z=p[j];Z;Z&=Z-1){int i=fr(Z);bool ok=true;for(int R=reps;R;R&=R-1){int h=fr(R);if(!((A[i]^A[h])&~((1<<i)|(1<<h)))){ok=false;break;}}
  if(!ok)continue;reps|=1<<i;auto q=p;q[j]^=1<<i;q.insert(q.begin()+j,1<<i);ans=min(ans,canon(q));
 }return ans;
}
int main(int argc,char**argv){if(argc!=5)return 1;int top=atoi(argv[1]);up=atoi(argv[2]);int lo=atoi(argv[3]),E=atoi(argv[4]);if(top>11||top<1)return 1;
 set<U>S{0};for(n=2;n<=top;n++){set<U>T;for(U g:S){fill(A,A+n,0);int k=0;for(int i=0;i<n-1;i++)for(int j=0;j<i;j++,k++)if(g>>k&1){A[i]|=1<<j;A[j]|=1<<i;}
 int B=0;for(int i=0;i<n-1;i++)if(sz(A[i])<up)B|=1<<i;int o=n-1;
 for(int b=B;;b=(b-1)&B){int used=__builtin_popcountll(g)+sz(b),left=top-n;if(sz(b)<=up&&used<=E&&used+left*n+left*(left-1)/2>=E){
 A[o]=b;for(int T=b;T;T&=T-1)A[fr(T)]^=1<<o;
 if(all_of(A,A+n,[&](int x){return sz(x)+left>=lo;}))T.insert(canon({(1<<n)-1}));
 for(int T=b;T;T&=T-1)A[fr(T)]^=1<<o;
 }if(!b)break;}
 }S.swap(T);}
 for(U g:S){putchar(63+top);int rem=top*(top-1)/2;for(int start=0;start<rem;start+=6){int a=0;for(int t=0;t<6;t++)a=(a<<1)+((g>>(start+t))&1);putchar(63+a);}puts("");}
}
