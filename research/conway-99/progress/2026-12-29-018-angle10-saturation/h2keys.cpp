#include <bits/stdc++.h>
using namespace std;using A=array<int,5>;int M[73],G[16];int pc(int x){return __builtin_popcount(x);}
#include "h2bid.hpp"
int main(int ac,char**av){FILE*f=fopen("deckinput_full.txt","r");char a[2000];fgets(a,2000,f);fgets(a,2000,f);int n;fscanf(f,"%d",&n);vector<A> xx;vector<array<int,72>>d(n);for(auto& l:d)for(int& v:l)fscanf(f,"%d",&v);for(int i=0;i<8;++i)G[i+8]=((int[]){43,86,89,101,149,172,178,202})[i];for(int i=0;i<8;++i)for(int j=8;j<16;++j)G[i]|=(G[j]>>i&1)<<j;
 
 int i=6;copy(d[i].begin(),d[i].end(),M);h2init();initkeys();for(int k:{3,7})for(auto& r:domain[k]){cout<<k<<' '<<r.second;for(auto x:r.first)cout<<' '<<x;cout<<endl;}
 for(int k:{3,7}){int h=0;for(auto a:h2raw[k]){cout<<k+10<<' '<<keys[k][h++]<<' '<<a<<endl;}}
}