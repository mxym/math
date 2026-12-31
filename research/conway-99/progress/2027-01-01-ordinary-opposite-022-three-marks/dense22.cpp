#include <cstdio>
#include <iostream>
#include <array>
#include <vector>
#include <functional>
#include <algorithm>
using namespace std;
using A11=array<int,11>;using A22=array<int,22>;
int pc(int x){return __builtin_popcount(x);}
struct S{A11 p,n,tr,fl,deg;int id;};
long long ns[20]={},boards[20]={},tails[20]={}; 
vector<A11> edges(A11 u){vector<pair<int,int>>E; for(int x=4;x<11;x++)for(int y=x+1;y<11;y++)if((u[x]^u[y])==15)E.push_back({x,y});
vector<A11>O;for(int m=0;m<(1<<E.size());m++){A11 T={};for(int l=0;l<(int)E.size();l++)if(m>>l&1){auto [i,j]=E[l];T[i]|=1<<j;T[j]|=1<<i;}O.push_back(T);}return O;}
int read(){int x;cin>>x;return x;}
void work(int k,A11 p,A11 n,A11 must,A11 ban){tails[k]++;auto Ps=edges(p),Ns=edges(n);
for(auto &ep:Ps)for(auto &en:Ns){
    int a=0,b=0;for(int i=0;i<11;i++){a+=pc(ep[i]);b+=pc(en[i]);}if(a!=b)continue;
    vector<int>L[11];bool ok=1;
    for(int i=0;i<11;i++){for(int j=0;j<2048;j++)if((j&must[i])==must[i]&&!(j&ban[i])&&pc(j)==4+pc(ep[i]))L[i].push_back(j);if(L[i].empty())ok=0;}if(!ok)continue;
    int ord[11];for(int i=0;i<11;i++)ord[i]=i;sort(ord,ord+11,[&](int a,int b){return L[a].size()<L[b].size();});
    A11 row={},col={};
    function<void(int)>step=[&](int r){
      if(r==11){for(int j=0;j<11;j++)if(pc(col[j])!=4+pc(en[j]))return;
        for(int i=0;i<11;i++)for(int j=0;j<11;j++)if(pc(row[i]&en[j])+pc(col[j]&ep[i])>2-((row[i]>>j)&1))return;
        for(int i=0;i<11;i++)for(int j=i+1;j<11;j++)if(pc(col[i]&col[j])+pc(en[i]&en[j])>2-((en[i]>>j)&1))return;
        boards[k]++;cout<<k;for(auto z:{row,ep,en})for(int i:z)cout<<" "<<i;cout<<"\n";return;}
      int i=ord[r];for(int w:L[i]){
        bool ok=1;for(int z=0;z<r;z++){int j=ord[z];if(pc(w&row[j])+pc(ep[i]&ep[j])>2-((ep[i]>>j)&1)){ok=0;break;}}if(!ok)continue;
        for(int j=0;j<11;j++)if((w>>j&1)&&pc(col[j])==4+pc(en[j])){ok=0;break;}if(!ok)continue;
        for(int j=0;j<11;j++)if(w>>j&1)col[j]^=1<<i;row[i]=w;step(r+1);for(int j=0;j<11;j++)if(w>>j&1)col[j]^=1<<i;
      }
    };step(0);
}}
int main(){ios::sync_with_stdio(false);int k;while(cin>>k){A11 p,n,t,f; for(auto v:{&p,&n,&t,&f})for(int &z:*v)cin>>z;work(k,p,n,t,f);}for(int i=0;i<20;i++)cerr<<i<<" "<<tails[i]<<" "<<boards[i]<<"\n";}
