#include <bits/stdc++.h>
using namespace std;using A=array<int,5>;int M[73],G[16];int pc(int x){return __builtin_popcount(x);}
#include "h2bid.hpp"
int main(int ac,char**av){FILE*f=fopen("deckinput_full.txt","r");char a[2000];fgets(a,2000,f);fgets(a,2000,f);int n;fscanf(f,"%d",&n);vector<A> xx;vector<array<int,72>>d(n);for(auto& l:d)for(int& v:l)fscanf(f,"%d",&v);for(int i=0;i<8;++i)G[i+8]=((int[]){43,86,89,101,149,172,178,202})[i];for(int i=0;i<8;++i)for(int j=8;j<16;++j)G[i]|=(G[j]>>i&1)<<j;
 int prev=-1;int i,h,S,T;while(cin>>multi>>i>>h>>S>>T){if(i!=prev){copy(d[i].begin(),d[i].end(),M);h2init();initkeys();memset(flags,0,sizeof(flags));prev=i;}half=h;array<A,4>v={};for(int k=0;k<2*multi;++k)for(int& e:v[k])cin>>e;if(h2good(S,T,v)&&multi==1){cerr<<multi<<" "<<i<<" "<<h<<" "<<S<<" "<<T;for(int k=0;k<2;k++)for(int a:v[k])cerr<<" "<<a;cerr<<"\n";}}
 for(int t=0;t<8;t++)for(int k=0;k<domain[t].size();k++)cout<<prev<<" "<<t<<" "<<k<<" "<<flags[t][k]<<endl;}