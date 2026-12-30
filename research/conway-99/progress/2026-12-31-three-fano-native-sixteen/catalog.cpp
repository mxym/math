#include <algorithm>
#include <array>
#include <cstdlib>
#include <cstdint>
#include <iostream>
#include <vector>
#include <unordered_set>
using namespace std;
using Arr=array<int,8>;
using U=uint64_t;
U key(Arr r){sort(r.begin(),r.end()); U t=0;for(auto x:r)t=t*256+x;return t;}
int main(){
 vector<Arr> pp;Arr id{};for(int i=0;i<8;i++)id[i]=i;Arr q=id;do{pp.push_back(q);}while(next_permutation(q.begin(),q.end()));
 vector<Arr> ps;for(vector<int> part:vector<vector<int>>{{8},{6,2},{5,3},{4,4},{4,2,2},{3,3,2},{2,2,2,2}}){Arr p{};int at=0;for(int l:part){for(int j=0;j<l;j++)p[at+j]=at+(j+1)%l;at+=l;}ps.push_back(p);}
 vector<array<unsigned char,256>> maps(pp.size());
 for(size_t k=0;k<pp.size();k++)for(int s=1;s<256;s++){int j=__builtin_ctz((unsigned)s);maps[k][s]=maps[k][s&(s-1)]|(1<<pp[k][j]);}
 unordered_set<U> seen;int t=0,n=0;
 for(auto p:ps)for(auto q:pp){Arr g{},b{};int ok=1;for(int i=0;i<8;i++){
  if(q[i]==i || q[i]==p[i]){ok=0;break;}
  g[i]=(1<<i)|(1<<p[i])|(1<<q[i]);for(int j:{i,p[i],q[i]})b[j]|=1<<i;
 }
 if(!ok)continue;
 for(int i=0;i<8;i++)for(int j=0;j<i;j++)if(g[i]==g[j]||b[i]==b[j])ok=0;
 if(!ok)continue;
 int x=1,y=0;for(int r=0;r<8;r++){for(int i=0;i<8;i++)if(x>>i&1)y|=g[i];for(int i=0;i<8;i++)if(g[i]&y)x|=1<<i;}if(x!=255)continue;
 t++;int pi[8]{},a=0,c=3;for(int j=0;j<8;j++)pi[j]=g[0]>>j&1?a++:c++;Arr h{};for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(g[i]>>j&1)h[i]|=1<<pi[j];U r=key(h);if(seen.count(r))continue;
 ++n;cout<<r<<'\n';
 for(auto &m:maps){int flag=0;Arr h{};for(int i=0;i<8;i++){h[i]=m[g[i]];if(h[i]==7)flag=1;}if(flag)seen.insert(key(h));}
 }cerr<<"decompositions "<<t<<" normalized forms "<<seen.size()<<" classes "<<n<<"\n";
}
