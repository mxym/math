#include <cstdint>
#include <algorithm>
#include <array>
#include <map>
#include <vector>
#include <string>
#include <iostream>
#include <cassert>
using namespace std;constexpr int n=11;using V=array<int,n>;using G=array<V,n>;using U=uint64_t;using K=array<U,n>;
U mix(U x){x^=x>>33;x*=0xff51afd7ed558ccdULL;x^=x>>33;x*=0xc4ceb9fe1a85ec53ULL;return x^(x>>33);}
struct Graph{G a{};K key{};string name;int count=0;Graph(string s):name(s){
for(int i=0,t=0;i<n;i++)for(int j=0;j<i;j++,t++)a[i][j]=a[j][i]=s[t]-67;
for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){U v=mix(32+abs(a[i][j]));for(int k=0;k<n;k++) if(k!=i&&k!=j)v+=mix(80+a[i][k]*a[k][j]*a[i][j]);key[i]+=mix(v);}
}};
bool test(const Graph&g,const Graph&h,V&v,V&e,int i,int used){
 if(i==n)return true;
 for(int j=0;j<n;j++)if(!(used>>j&1)&&g.key[i]==h.key[j]){
 int t=i?((g.a[i][0]*h.a[j][v[0]]>0)?1:-1):1;
 bool ok=true;for(int l=0;l<i;l++)if(g.a[i][l]!=t*e[l]*h.a[j][v[l]]){ok=false;break;}
 if(ok){v[i]=j;e[i]=t;if(test(g,h,v,e,i+1,used|1<<j))return true;}
 }
 return false;
}
int main(){string s;map<K,vector<Graph>> buckets;int total=0;
 while(cin>>s){if(s.size()!=55){string tail;getline(cin,tail);continue;}Graph g(s);K k=g.key;sort(k.begin(),k.end());auto&v=buckets[k];bool f=false;V p{},e{};for(auto &h:v)if(test(g,h,p,e,0,0)){h.count++;f=true;break;}if(!f){g.count=1;v.push_back(g);}total++;}
 for(auto &kv:buckets)for(auto &g:kv.second)cout<<g.name<<' '<<g.count<<'\n';cerr<<"labelled "<<total<<endl;
}
