#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <map>
#include <cstdint>
#include <iostream>
#include <unordered_set>
#include <numeric>
using namespace std; using U=uint64_t; using A=array<int,8>; using B=array<int,4>;
vector<A> M; vector<B> perm4; set<pair<A,A>> done; unordered_set<U>out; long long raw=0,valid=0,orb=0;
void mat(A p){int i=0;while(i<8&&p[i]>=0)i++;if(i==8){M.push_back(p);return;}for(int j=i+1;j<8;j++)if(p[j]<0){p[i]=j;p[j]=i;mat(p);p[i]=p[j]=-1;}}
U pack(array<B,4>K){U w=0;for(auto&c:K){sort(c.begin(),c.end());for(int q:c)w=(w<<4)|q;}return w;}
int tok(int a,int b){return 4*min(a,b)+max(a,b);}
int main(){A m;m.fill(-1);mat(m);B t={0,1,2,3};do{perm4.push_back(t);}while(next_permutation(t.begin(),t.end()));
vector<A>sym;for(auto p:perm4)for(int s=0;s<16;s++){A a;for(int i=0;i<8;i++)a[i]=2*p[i/2]+((i&1)^((s>>(i/2))&1));sym.push_back(a);}
for(auto&a:M)for(auto&b:M){if(done.count({a,b}))continue;orb++;
 for(auto&t:sym){A h,k;for(int i=0;i<8;i++)h[t[i]]=t[a[i]],k[t[i]]=t[b[i]];done.insert({h,k});done.insert({k,h});}
 A v{0,1,2,3,4,5,6,7},u;do{raw++;for(int i=0;i<8;i++)u[v[i]]=i;
 bool ok=1;for(int i=0;i<8;i++){
  // The left and right copies of i share the other-direction near endpoint.
  // Common internal far vertices can only be a[i] or b[i].
  if((int(v[a[i]]==i)+int(v[i]==b[i]))>1-int(v[i]==i)){ok=0;break;}
  // Each other-direction opposite near endpoint already has the near partner witness.
  if((a[i]==(i^1)&&v[i]==(i^1))||(b[i]==(i^1)&&u[i]==(i^1))){ok=0;break;}
 }if(!ok)continue;
 array<B,4>K{};for(int i=0;i<8;i++)K[i/2][i%2]=tok(a[i]/2,v[i]/2),K[i/2][2+i%2]=tok(b[i]/2,u[i]/2);
 for(int j=0;j<4;j++){int d=0;for(auto c:K[j])d+=int(c/4==j)+int(c%4==j);if(d>=8||d%2){ok=0;break;}}if(!ok)continue;
 valid++;out.insert(pack(K));}while(next_permutation(v.begin(),v.end()));
}cerr<<"matching pair orbits "<<orb<<", candidates "<<raw<<", valid "<<valid<<", unexpanded patterns "<<out.size()<<endl;
if(orb!=57||raw!=2298240||valid!=1591950||out.size()!=111145||done.size()!=11025)return 7;for(U z:out)cout<<z<<'\n';
}
