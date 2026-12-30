#include <set>

#include <array>
#include <vector>
#include <algorithm>
#include <unordered_set>
#include <unordered_map>
#include <cstdio>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <string>
#include <map>
using namespace std; using U=__uint128_t;using I=__int128_t;static const int N=14;using L=unsigned long long;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int pop(U a){return __builtin_popcountll((L)a)+__builtin_popcountll((L)(a>>64));}
struct Hash{size_t operator()(U x)const{return (L)x^((L)(x>>64)*0x9e3779b97f4a7c15ull);}};
using Set=unordered_set<U,Hash>;int c[N];vector<int>col,word;U all=(U(1)<<91)-1;
struct Canon{int A[N]{};U best;void rec(vector<int>P){while(true){vector<int>Q;for(auto u:P){vector<pair<U,int>>S;for(int v=u;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);U z=0;for(int j:P)z=(z<<5)+pop(A[i]&j);S.emplace_back(z,b);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int m=k+1,t=S[k].second;while(m<(int)S.size()&&S[m].first==S[k].first)t|=S[m++].second;Q.push_back(t);k=m;}}if(Q.size()==P.size())break;P.swap(Q);}
 int r=-1;for(int i=0;i<(int)P.size();i++)if(pop(P[i])>1&&(r<0||pop(P[i])<pop(P[r])))r=i;
 if(r<0){U g=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if(A[__builtin_ctz(P[i])]&P[j])g|=U(1)<<pos(i,j);best=min(best,g);return;}int old=P[r],used=0;for(int v=old;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);bool du=false;for(int x=used;x;x&=x-1){int t=x&-x;if(!((A[i]^A[__builtin_ctz(t)])&~(b|t))){du=true;break;}}if(du)continue;used|=b;auto Q=P;Q[r]=b;Q.insert(Q.begin()+r+1,old^b);rec(Q);}}
 U run(U g, bool uncolor=false){for(int i=0;i<N;i++)A[i]=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if((g>>pos(i,j))&1){A[i]|=1<<j;A[j]|=1<<i;}best=all;rec(uncolor?vector<int>{(1<<N)-1}:col);return best;}}can;


void print(U x){printf("%llu %llu\n",(L)(x>>64),(L)x);}
#include <numeric>
#include <tuple>
using G=unsigned long long;
G cyc(const vector<int>&v){G g=0;int m=v.size();for(int i=0;i<m;i++)g|=1ull<<pos(v[i],v[(i+1)%m]);return g;}
G maskX(G h){G z=0;for(int i=3;i<11;i++)for(int j=3;j<i;j++)z|=((h>>pos(i,j))&1)<<pos(i-3,j-3);return z;}
G marks(G h){G z=0;for(int i=0;i<3;i++)for(int j=3;j<11;j++)z|=((h>>pos(i,j))&1)<<(8*i+j-3);return z;}
int main(){
 // S consists of two singleton triangles, vertices (0,1,2), (3,4,5).
 // W intersects S in {0,1,3}; W' in {4,5,2}; W,W' have common labels6..13.
 const int pp[]={0,1,3},qq[]={4,5,2};G bas=0;for(int i=0;i<6;i++)for(int j=0;j<i;j++)if(i/3==j/3)bas|=1ull<<pos(i,j);
 map<G,vector<G>> R;int total=0,part=0;for(int s:{5,9})for(int z=0;z<2048;z++)if(pop(z)==s){
 vector<int>a;for(int i=0;i<11;i++)if(z>>i&1)a.push_back(i);
 do{if(a[1]>a.back())continue;G h=cyc(a);total++;if((h&7)!=1)continue;part++;R[maskX(h)].push_back(marks(h));}while(next_permutation(a.begin()+1,a.end()));
 }
  // preserve station groups; inert labels 14..16 temporarily
 col={11,63^11,0xff<<6};Set out;long long n=0,p=0,ri=0,tt=0;set<pair<G,G>> left;
 for(int m:{5,9}){vector<int>w(m);iota(w.begin(),w.end(),0);G h=cyc(w);
 for(int i=0;i<11;i++)for(int j=0;j<11;j++)if(i!=j)for(int k=0;k<11;k++)if(k!=i&&k!=j){vector<int>v{i,j,k};for(int t=0;t<11;t++)if(t!=i&&t!=j&&t!=k)v.push_back(t);
 G z=0;for(int x=0;x<11;x++)for(int y=0;y<x;y++)z|=((h>>pos(v[x],v[y]))&1)<<pos(x,y);
 if((z&7)==1)left.insert({maskX(z),marks(z)});
 }}
 for(auto [u,m]:left)for(G y:R[u]){tt++;U g=bas;for(int i=0;i<8;i++){for(int j=0;j<i;j++)if(u>>pos(i,j)&1)g|=U(1)<<pos(i+6,j+6);for(int j=0;j<3;j++){if(m>>(8*j+i)&1)g|=U(1)<<pos(i+6,pp[j]);if(y>>(8*j+i)&1)g|=U(1)<<pos(i+6,qq[j]);}}
 int words[]={63,(0xff<<6)|11,(0xff<<6)|(63^11)};bool ok=true;for(int v=0;v<14&&ok;v++){int d1=0,d2=0,mask=0;for(int k=0;k<14;k++)if(v!=k&&bool((g>>pos(v,k))&1))mask|=1<<k;d1=pop(mask&7);d2=pop(mask&56);if(d1-d2!=2*((v<3)-(v>=3&&v<6)))ok=false;for(int w:words)if(pop(w&mask)&1)ok=false;}
 if(!ok)continue;p++;out.insert(can.run(g,false));
 }
 fprintf(stderr,"TOTAL cycles %d marked %d first %zu joins %lld good %lld unique %zu\n",total,part,left.size(),tt,p,out.size());
 vector<U>ord(out.begin(),out.end());sort(ord.begin(),ord.end());for(auto a:ord)print(a);
}
