#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
int n,a,r,b,M[12],deg[12],tar[12],d[12],need[12],inc[12],II[12],A[12],G[12],masks[12],old[12],C[12],P[12];long long hosts=0,designs=0,bases=0,gen=0;
vector<V>aut,colp;
struct Sig{uint64_t c,u;bool operator<(Sig const&x)const{return c<x.c||(c==x.c&&u<x.u);}};
set<Sig>seen;
int pop(int b){return __builtin_popcount((unsigned)b);}
int fi(int b){return __builtin_ctz((unsigned)b);}
void autos(int i,int used){if(i==r){aut.push_back(V(P,P+r));return;}for(int j=0;j<r;j++)if(!(used>>j&1)&&pop(A[i])==pop(A[j])){bool ok=true;for(int k=0;k<i;k++)if(bool(A[i]>>k&1)!=bool(A[j]>>P[k]&1)){ok=false;break;}if(ok){P[i]=j;autos(i+1,used|1<<j);}}}
bool matching(int mask,int k){if(k<=0)return true;if(pop(mask)<2*k)return false;int x=fi(mask);mask^=1<<x;for(int z=mask&G[x];z;z&=z-1)if(matching(mask^(z&-z),k-1))return true;return matching(mask,k);}
vector<int>R;
void triangles(int rem){
 if(!rem){designs++;for(int z:R)printf("%d ",z);puts("");return;}
 int p=-1,q=-1,v=0,sz=30;
 for(int i=0;i<n;i++)for(int U=C[i]&~((1<<(i+1))-1);U;U&=U-1){int j=fi(U),s=C[i]&C[j];int z=pop(s);if(!z)return;if(z<sz){p=i;q=j;v=s;sz=z;}}
 for(int Z=v;Z;Z&=Z-1){int k=fi(Z),i=1<<p,j=1<<q,l=1<<k;C[p]^=j|l;C[q]^=i|l;C[k]^=i|j;R.push_back(i|j|l);triangles(rem-3);R.pop_back();C[p]^=j|l;C[q]^=i|l;C[k]^=i|j;}
}
void classify(){
 for(int i=0;i<a;i++){G[i]=II[i];for(int j=0;j<r;j++)if(inc[j]>>i&1)G[i]|=1<<(a+j);}
 for(int j=0;j<r;j++)G[a+j]=inc[j]|(A[j]<<a);
 if(!matching((1<<n)-1,n-6))return;
 Sig best{~uint64_t(0),~uint64_t(0)};
 for(auto&sp:colp){
  uint64_t mid=0;int k=0;for(int i=0;i<a;i++)for(int j=0;j<i;j++,k++)if(II[sp[i]]>>sp[j]&1)mid|=uint64_t(1)<<k;
  if(mid>best.c)continue;
  int N[12];for(int j=0;j<r;j++){int t=0;for(int i=0;i<a;i++)if(inc[j]>>sp[i]&1)t|=1<<i;N[j]=t;}
  for(auto&per:aut){uint64_t v=0;for(int s:per)v=(v<<a)|N[s];Sig u{mid,v};if(u<best)best=u;}
 }
 if(!seen.insert(best).second)return;
 hosts++;int rem=0;for(int i=0;i<n;i++){C[i]=((1<<n)-1)^G[i]^(1<<i);rem+=pop(C[i]);}assert(rem%6==0);triangles(rem/2);
}
void inside(int i){
 if(i==a){classify();return;}
 int U=0;for(int j=i+1;j<a;j++)if(need[j])U|=1<<j;
 if(need[i]>pop(U))return;
 for(int z=U;;z=(z-1)&U){if(pop(z)==need[i]){for(int T=z;T;T&=T-1){int j=fi(T);II[j]^=1<<i;--need[j];}II[i]^=z;inside(i+1);II[i]^=z;for(int T=z;T;T&=T-1){int j=fi(T);II[j]^=1<<i;++need[j];}}if(!z)break;}
}
void attach(int j){
 if(j==r){gen++;for(int i=0;i<a;i++)if(need[i]>=a)return;inside(0);return;}
 int U=0;for(int i=0;i<a;i++){if(need[i]>a-1+r-j)return;if(need[i])U|=1<<i;}
 if(pop(U)<d[j])return;
 for(int z=U;;z=(z-1)&U){if(pop(z)==d[j]&&(old[j]<0||inc[old[j]]<=z)){
 bool canon=true;for(int i=0;i<a&&canon;i++)if(z>>i&1)for(int l=0;l<i;l++)if(!(z>>l&1)&&deg[i]==deg[l]&&masks[i]==masks[l]){canon=false;break;}
 if(canon){inc[j]=z;for(int T=z;T;T&=T-1){int i=fi(T);masks[i]^=1<<j;--need[i];}attach(j+1);for(int T=z;T;T&=T-1){int i=fi(T);masks[i]^=1<<j;++need[i];}}
 }if(!z)break;}
}
int main(int argc,char**argv){
 n=atoi(argv[1]);a=argc-2;r=n-a;b=n-9;assert(n<=12&&a*r<64);
 for(int i=0;i<a;i++){deg[i]=atoi(argv[2+i]);tar[i]=n-1-2*deg[i];}
 V pp;for(int i=0;i<a;i++)pp.push_back(i);do{bool ok=true;for(int i=0;i<a;i++)if(deg[i]!=deg[pp[i]])ok=false;if(ok)colp.push_back(pp);}while(next_permutation(pp.begin(),pp.end()));
 unsigned long long v;while(scanf("%llu",&v)==1){int k=0;fill(A,A+r,0);for(int j=0;j<r;j++)for(int i=0;i<j;i++,k++)if(v>>k&1){A[i]|=1<<j;A[j]|=1<<i;}
 int l=0;for(int j=0;j<r;j++){d[j]=b-pop(A[j]);l+=d[j];assert(0<=d[j]&&d[j]<=a);old[j]=-1;for(int h=0;h<j;h++)if(!((A[j]^A[h])&~((1<<j)|(1<<h))))old[j]=h;}
 int sum=0;for(int i=0;i<a;i++){need[i]=tar[i];sum+=need[i];}
 if(sum-l<0||sum-l>a*(a-1)||(sum-l)%2)continue;bases++;
 aut.clear();seen.clear();autos(0,0);attach(0);
 }
 fprintf(stderr,"bases %lld assignments %lld hosts %lld designs %lld\n",bases,gen,hosts,designs);
}

