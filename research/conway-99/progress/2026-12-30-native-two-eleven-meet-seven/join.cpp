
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
using namespace std;using L=unsigned long long;using X=__uint128_t;using I=__int128_t;static const int N=17;
struct U{
 X a;L b;constexpr U(X v=0,L w=0):a(v),b(w){} explicit operator bool()const{return a||b;} explicit operator L()const{return (L)a;}
 friend U operator|(U x,U y){return U(x.a|y.a,x.b|y.b);} friend U operator&(U x,U y){return U(x.a&y.a,x.b&y.b);} friend U operator^(U x,U y){return U(x.a^y.a,x.b^y.b);} friend U operator~(U x){return U(~x.a,~x.b);}
 friend U operator-(U x,U y){return U(x.a-y.a,x.b-y.b-(x.a<y.a));}friend U operator+(U x,U y){return U(x.a+y.a,x.b+y.b+(x.a+y.a<x.a));}
 friend bool operator==(U x,U y){return x.a==y.a&&x.b==y.b;} friend bool operator!=(U x,U y){return !(x==y);} friend bool operator<(U x,U y){return x.b!=y.b?x.b<y.b:x.a<y.a;}
 friend U operator<<(U x,int n){if(!n)return x;if(n>=128)return U(0,(L)(x.a<<(n-128)));return U(x.a<<n,(n>=64?0:x.b<<n)|(L)(x.a>>(128-n)));}
 friend U operator>>(U x,int n){if(!n)return x;if(n>=128)return U(x.b>>(n-128),0);return U((x.a>>n)|(X(x.b)<<(128-n)),n>=64?0:x.b>>n);}
 U&operator^=(U y){return *this=*this^y;} U&operator&=(U y){return *this=*this&y;} U&operator|=(U y){return *this=*this|y;}
};
int first(U z){return (L)z.a?__builtin_ctzll((L)z.a):(L)(z.a>>64)?64+__builtin_ctzll((L)(z.a>>64)):128+__builtin_ctzll(z.b);}
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int pop(U a){return __builtin_popcountll((L)a)+__builtin_popcountll((L)(a>>64))+__builtin_popcountll(a.b);}
struct Hash{size_t operator()(U x)const{return (x.b*0xff1235cb1bfe337dull)^(L)x^((L)(x>>64)*0x9e3779b97f4a7c15ull);}};
using Set=unordered_set<U,Hash>;int c[N];vector<int>col,word;U all=(U(1)<<136)-1;
struct Canon{int A[N]{};U best;void rec(vector<int>P){while(true){vector<int>Q;for(auto u:P){vector<pair<X,int>>S;for(int v=u;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);X z=0;for(int j:P)z=(z<<5)+pop(A[i]&j);S.emplace_back(z,b);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int m=k+1,t=S[k].second;while(m<(int)S.size()&&S[m].first==S[k].first)t|=S[m++].second;Q.push_back(t);k=m;}}if(Q.size()==P.size())break;P.swap(Q);}
 int r=-1;for(int i=0;i<(int)P.size();i++)if(pop(P[i])>1&&(r<0||pop(P[i])<pop(P[r])))r=i;
 if(r<0){U g=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if(A[__builtin_ctz(P[i])]&P[j])g|=U(1)<<pos(i,j);best=min(best,g);return;}int old=P[r],used=0;for(int v=old;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);bool du=false;for(int x=used;x;x&=x-1){int t=x&-x;if(!((A[i]^A[__builtin_ctz(t)])&~(b|t))){du=true;break;}}if(du)continue;used|=b;auto Q=P;Q[r]=b;Q.insert(Q.begin()+r+1,old^b);rec(Q);}}
 U run(U g, bool uncolor=false){for(int i=0;i<N;i++)A[i]=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if((g>>pos(i,j))&1){A[i]|=1<<j;A[j]|=1<<i;}best=all;rec(uncolor?vector<int>{(1<<N)-1}:col);return best;}}can;

struct Rel{int plus,minus;};vector<Rel> lift(U a,const vector<int>&W){
 vector<Rel> R;
 for(int w:W){int sz=pop(w);for(int s=w;s;s=(s-1)&w){int h=2*pop(s)-sz;if(h!=0 && h!=9)continue;if(h==0 && s>(w^s))continue;int z=w^s;bool ok=true;
  for(int i=0;i<N&&ok;i++)if(w>>i&1){int n=0;for(int j=0;j<N;j++)if(i!=j&&(a>>pos(i,j)&1))n+=((s>>j)&1)-((z>>j)&1);ok=n==2*(((s>>i)&1)-((z>>i)&1))+4*h/9;}
  if(ok){R.push_back({s,z});}}}return R;}

#include <numeric>
#include <tuple>
#include <set>
Set table(int w){assert(w==255);Set T;vector<int>a{0,1,2,3,4,5,6,7};do{for(unsigned h:{0u,6402816u,31965120u,33150580u}){U g=0;for(int j=0;j<8;j++)for(int i=0;i<j;i++)if(h>>pos(i,j)&1)g|=U(1)<<pos(a[i],a[j]);T.insert(g);}}while(next_permutation(a.begin(),a.end()));return T;}
void print(U g){printf("%llu %llu %llu\n",g.b,(L)(g>>64),(L)g);}
using G=unsigned long long;
G cyc(const vector<int>&v){G g=0;int m=v.size();for(int i=0;i<m;i++)g|=1ull<<pos(v[i],v[(i+1)%m]);return g;}
G maskX(G h){G z=0;for(int i=4;i<11;i++)for(int j=4;j<i;j++)z|=((h>>pos(i,j))&1)<<pos(i-4,j-4);return z;}
G marks(G h){G z=0;for(int i=0;i<4;i++)for(int j=4;j<11;j++)z|=((h>>pos(i,j))&1)<<(7*i+j-4);return z;}
int main(){
 multimap<pair<int,G>,G>R;int total=0;for(int s:{5,9})for(int z=0;z<2048;z++)if(pop(z)==s){vector<int>a;for(int i=0;i<11;i++)if(z>>i&1)a.push_back(i);do{if(a[1]>a.back())continue;G h=cyc(a);total++;R.emplace(make_pair((int)(h&63),maskX(h)),marks(h));}while(next_permutation(a.begin()+1,a.end()));}
 set<tuple<int,G,G>> left;for(int m:{5,9}){vector<int>w(m);iota(w.begin(),w.end(),0);G h=cyc(w);for(int i=0;i<11;i++)for(int j=0;j<11;j++)if(i!=j)for(int k=0;k<11;k++)if(k!=i&&k!=j)for(int l=0;l<11;l++)if(l!=k&&l!=i&&l!=j){vector<int>v{i,j,k,l};for(int t=0;t<11;t++)if(t!=i&&t!=j&&t!=k&&t!=l)v.push_back(t);G z=0;for(int x=0;x<11;x++)for(int y=0;y<x;y++)z|=((h>>pos(v[x],v[y]))&1)<<pos(x,y);left.insert({(int)(z&63),maskX(z),marks(z)});}}
 col={15,240,((1<<17)-1)^255};Set BB;for(U a:table(255))BB.insert(can.run(a,false));col={15,240,127<<8,3<<15};Set out;long long p=0,tt=0;
 for(U bb:BB){G bas=(L)bb;int ga=bas&63,gb=0;for(int k=0;k<4;k++)for(int l=0;l<k;l++)gb|=((bas>>pos(k+4,l+4))&1)<<pos(k,l);
 auto rels=lift(bb,{255});for(auto [pa,u,m]:left)if(pa==ga){auto rr=R.equal_range({gb,u});for(auto it=rr.first;it!=rr.second;++it){G y=it->second;tt++;U g=bas;for(int i=0;i<7;i++){for(int j=0;j<i;j++)if(u>>pos(i,j)&1)g|=U(1)<<pos(i+8,j+8);for(int j=0;j<4;j++){if(m>>(7*j+i)&1)g|=U(1)<<pos(i+8,j);if(y>>(7*j+i)&1)g|=U(1)<<pos(i+8,j+4);}}
 bool ok=true;for(int v=0;v<15&&ok;v++){int mask=0;for(int k=0;k<15;k++)if(v!=k&&bool((g>>pos(v,k))&1))mask|=1<<k;
 for(int w:{255,(127<<8)|15,(127<<8)|240})if(pop(w&mask)&1)ok=false;
 for(auto r:rels)if(pop(r.plus&mask)-pop(r.minus&mask)!=4*(pop(r.plus)-pop(r.minus))/9+2*((r.plus>>v&1)-(r.minus>>v&1)))ok=false;}
 if(!ok)continue;p++;out.insert(can.run(g,false));
 }}}
 fprintf(stderr,"TOTAL cycles %d first %zu 8word %zu joins %lld good %lld unique %zu\n",total,left.size(),BB.size(),tt,p,out.size());
 vector<U>ord(out.begin(),out.end());sort(ord.begin(),ord.end());for(auto a:ord)print(a);
}

