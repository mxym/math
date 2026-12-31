#include <algorithm>
#include <cstdlib>
#include <vector>
#include <iostream>
using namespace std;
int n,k,m,d,mask[512],gs[32],path[32],wit[32]; vector<string>C;
struct Row{int i,z;};long long nodes=0;
bool valid(int z){if(__builtin_popcount((unsigned)z)>d)return false;
 int nn=0;for(int b=z;b;b&=b-1){int j=__builtin_ctz((unsigned)b);if(__builtin_popcount((unsigned)gs[j])>=d || gs[j]&(nn|z))return false;nn|=gs[j];}return true;}
bool dfs(vector<Row>const&p,int a){
 nodes++;if(a==n){copy(path+k,path+n,wit);return true;}
 for(int t=0;t<(int)p.size()&&a+(int)p.size()-t>=n;t++){
  auto [i,z]=p[t];if(!valid(z))continue;gs[a]=z;for(int b=z;b;b&=b-1)gs[__builtin_ctz((unsigned)b)]^=1<<a;
  vector<Row> q;for(int l=t+1;l<(int)p.size();l++){auto [j,w]=p[l];int c=C[i][j]-'0';if(c&&valid(w|((c==2)<<a)))q.push_back({j,w|((c==2)<<a)});}
  path[a]=i;if(dfs(q,a+1))return true;
  for(int b=z;b;b&=b-1)gs[__builtin_ctz((unsigned)b)]^=1<<a;gs[a]=0;
 }return false;}
int main(){if(!(cin>>n>>k>>m)||m>1500||n!=13||k!=5)abort();d=4;vector<Row>p(m);
 for(int i=0;i<m;i++){cin>>p[i].z;p[i].i=i;}C.resize(m);
 for(int i=0;i<m;i++){cin>>C[i];if(C[i].size()!=m)abort();}
 bool y=dfs(p,k);cout<<nodes<<' '<<y;if(y)for(int a=0;a<n-k;a++)cout<<' '<<wit[a];cout<<endl;}
