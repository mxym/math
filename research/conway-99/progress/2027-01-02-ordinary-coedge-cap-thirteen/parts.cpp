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
long long gtotal=0,labeled=0;
int y0;
void take(){R.clear();int rem=0,n4=0;for(int i=0;i<n;i++){C[i]=((1<<n)-1)^G[i]^II[i]^(1<<i);rem+=pop(C[i]);n4+=(n-1-pop(G[i])+pop(II[i])==8);for(int v=II[i]&~((1<<(i+1))-1);v;v&=v-1)R.push_back((1<<i)|(v&-v));}if(!n4)return;assert(rem%6==0);labeled++;triangles(rem/2);}
void chooseH(int v){
 if(v==n){take();return;}int u=0;
 for(int j=v+1;j<n;j++)if(!(G[v]>>j&1)&&need[j])u|=1<<j;
 if(pop(u)<need[v])return;
 for(int z=u;;z=(z-1)&u){
 if(pop(z)==need[v]){II[v]^=z;for(int f=z;f;f&=f-1){int j=fi(f);II[j]^=1<<v;--need[j];}chooseH(v+1);for(int f=z;f;f&=f-1){int j=fi(f);II[j]^=1<<v;++need[j];}II[v]^=z;}
 if(!z)break;}
}
void vh(int i,int rem){if(i==n){if(!rem)chooseH(0);return;}
 int g=n-1-pop(G[i]);for(int d=g%2;d<=rem&&d<=g&&d<=y0&&g+d<=8;d+=2)if(g+d>=2){need[i]=d;vh(i+1,rem-d);}}
void labels(int y){y0=y;if(matching((1<<n)-1,n-6))vh(0,2*y);}
int main(int argc,char**argv){n=atoi(argv[1]);int y=atoi(argv[2]);char ss[70];while(scanf("%65s",ss)==1){assert(ss[0]-63==n);fill(G,G+n,0);int k=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++,k++)if((ss[1+k/6]-63)>>(5-k%6)&1){G[i]|=1<<j;G[j]|=1<<i;}gtotal++;labels(y);}fprintf(stderr,"graphs %lld assignments %lld designs %lld\n",gtotal,labeled,designs);}

