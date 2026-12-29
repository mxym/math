#include <bits/stdc++.h>
using namespace std;using W=uint64_t;int n=35;using M=array<W,35>;M B;vector<int> id(35);int lv[35];int pc(W x){return __builtin_popcountll(x);}string colors;
vector<int> ranker(vector<vector<int>> const& val){map<vector<int>,int> m;for(auto &v:val)m[v]=0;int t=0;for(auto&k:m)k.second=t++;vector<int> ids;for(auto&v:val)ids.push_back(m[v]);return ids;}
string enc(M &X){vector<vector<int>> col(35);for(int i=0;i<35;i++){int z=i<5?i:i<21?5:6;col[i]={z,colors[i]-'0'};}id=ranker(col);
 for(int dep=0;dep<10;dep++){
 int t=*max_element(id.begin(),id.end())+1;array<W,35> masks={};for(int i=0;i<35;i++)masks[id[i]]|=1ull<<i;
 for(int i=0;i<35;i++){col[i]={id[i]};for(int j=0;j<t;j++)col[i].push_back(pc(B[i]&masks[j]));}
 auto v=ranker(col);if(v==id)break;id=v;
 }
 vector<int>p(35);iota(p.begin(),p.end(),0);stable_sort(p.begin(),p.end(),[](int a,int b){return id[a]<id[b];});
 string s;for(int i:p)s+=char(colors[i]); for(int k=0;k<35;k++){W w=0;for(int j=0;j<35;j++)w|=W(B[p[k]]>>p[j]&1)<<j;X[k]=w;for(int j=0;j<5;j++)s+=char(w>>(8*j));}return s;
}
int main(){set<string> uniq;long ct=0;while(cin>>colors){for(auto&b:B)cin>>b; M b;string key=enc(b);ct++;if(!uniq.insert(key).second)continue;
// retain original vertex labels and role bits for later certificate columns
 cout<<colors;for(W w:B)cout<<" "<<w;cout<<"\n";}cerr<<"incoming "<<ct<<" unique (literal color permutation verified) "<<uniq.size()<<"\n";}
