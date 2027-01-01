#include <bits/stdc++.h>
using namespace std;using U=uint64_t;U bit(int i){return 1ULL<<i;}int pc(U x){return __builtin_popcountll(x);}int at(U x){return __builtin_ctzll(x);}const U DM=127ULL<<21,BM=2047ULL<<28,cm=1|(1ULL<<7)|(1ULL<<14);
U g[39];int M[39][39],bt[11],key0[2048],size0[2048],h[7],par,ix;unordered_map<int,vector<U>>bins;long long stat[12];
vector<U> rows(int m,int n){vector<U> vs;
 for(int a=0;a<5;a++)for(int b=7;b<12;b++)for(int c=14;c<19;c++){U k=bit(a)|bit(b)|bit(c)|(U(m)<<21);int ces=pc(k&cm);if(ces>1)continue;
 bool ok=true;int key=0;for(int d=0;d<7;d++){int t=2-((m>>d)&1)-((n>>d)&1)-pc(k&g[21+d]);if(t<0||t>3){ok=false;break;}key|=t<<(2*d);}if(!ok)continue;
 auto it=bins.find((3+ces)*16384+key);if(it==bins.end())continue;for(U b:it->second){U v=k|b;
  for(int i=0;i<39&&ok;i++)if(pc(g[i]&v)+int(v>>i&1)>2)ok=false;
  for(U u=v;u&&ok;u&=u-1)for(U w=u&(u-1);w;w&=w-1)if(!M[at(u)][at(w)]){ok=false;break;}
  if(ok)vs.push_back(v);ok=true;}}
 return vs;}
int main(){string l;while(getline(cin,l)){istringstream in(l);in>>ix>>par;for(int&i:h)in>>i;for(U &v:g)in>>v;
 int tmp,n;for(int i=0;i<11;i++)in>>tmp;in>>n;vector<int>ts(n);for(int &t:ts)in>>t;if(n!=3||set<int>(ts.begin(),ts.end()).size()!=3||!any_of(ts.begin(),ts.end(),[](int m){return m&15;})||any_of(ts.begin(),ts.end(),[](int m){return pc(m)!=2||pc(m&15)>1;}))continue;
 bool good=true;for(int i=0;i<11;i++){bt[i]=(g[i+28]>>21)&127;if(pc(bt[i]&15)>2)good=false;}if(!good)continue;
 if(!((ts[0]|ts[1]|ts[2])&112) || find_if(ts.begin(),ts.end(),[](int m){return !(m&15);})==ts.end())continue;
 for(int i=0;i<39;i++)for(int j=0;j<39;j++)M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);
 bins.clear();key0[0]=0;for(int j=1;j<2048;j++){int t=at(j);int a=0;for(int i=0;i<7;i++)a+=((bt[t]>>i)&1)<<(2*i);key0[j]=key0[j&(j-1)]+a;int c=pc(j);if(c==3||c==4)bins[c*16384+key0[j]].push_back(U(j)<<28);}
 for(int i=0;i<3;i++)for(int j=0;j<i;j++)if(((ts[i]|ts[j])&112)==112){
 int m=ts[i],n=ts[j],w=ts[3-i-j];stat[0]++;
 auto A=rows(m,n),B=rows(n,m);if(A.empty()||B.empty())continue;stat[1]++;
 bool any=false;for(U a:A)for(U b:B){
 if(a&b&((1ULL<<21)-1)||pc(a&b)!=1)continue;
 bool yes=true;for(int d=0;d<11;d++){int sup=pc(bt[d])+int(a>>(28+d)&1)+int(b>>(28+d)&1);if(sup<2||sup>3)yes=false;}if(!yes)continue;
 for(int i=0;i<39;i++)if(pc(a&g[i])+int(a>>i&1)+int(b>>i&1)>2||pc(b&g[i])+int(a>>i&1)+int(b>>i&1)>2)yes=false;
 if(!yes)continue;any=true;stat[3]++;cout<<ix<<' '<<par<<' '<<w;for(U v:g)cout<<' '<<v;cout<<' '<<a<<' '<<b<<'\n';
 }stat[2]+=any;}
 }cerr<<"END";for(auto z:stat)cerr<<' '<<z;cerr<<'\n';}
