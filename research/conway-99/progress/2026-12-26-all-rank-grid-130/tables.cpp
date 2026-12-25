#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <map>
#include <iostream>
#include <fstream>
#include <string>
#include <cstdint>
using namespace std;using U=uint64_t;using B=array<int,4>;using G=array<int,16>;
int main(){ifstream tab("p4star4.keys");int id;G k;map<G,int>keys;while(tab>>id){for(auto&j:k)tab>>j;keys[k]=id;}map<int,set<U>>S;U n=0;while(cin>>n){array<B,4>K;for(int j=15;j>=0;j--)K[j/4][j%4]=n&15,n>>=4;G g{};for(int i=0;i<4;i++){g[4*i+i]=8;for(int t:K[i])g[4*i+t/4]--,g[4*i+t%4]--;}B p={0,1,2,3};do{G q{};for(int i=0;i<4;i++)for(int j=0;j<4;j++)q[4*p[i]+p[j]]=g[4*i+j];auto itr=keys.find(q);if(itr==keys.end())continue;
 array<B,4>L{};for(int i=0;i<4;i++){int a=p[i];for(int y=0;y<4;y++){int c=K[i][y];int u=p[c/4],v=p[c%4];L[a][y]=4*min(u,v)+max(u,v);}sort(L[a].begin(),L[a].end());}
 U m=0;for(auto&r:L)for(int v:r)m=(m<<4)|v;S[itr->second].insert(m);
 }while(next_permutation(p.begin(),p.end()));}int N=0;for(auto &[j,ss]:S){ofstream f("star4gram."+to_string(j),ios::binary);for(auto w:ss){for(int j=0;j<8;j++)f.put((char)((w>>(8*j))&255));}N+=ss.size();}if(S.size()!=188||N!=15652)return 7;cerr<<S.size()<<" Grams; "<<N<<" ordered star projections"<<endl;}
