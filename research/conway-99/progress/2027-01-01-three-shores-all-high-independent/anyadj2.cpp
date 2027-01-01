#include <bits/stdc++.h>
using namespace std;using U=uint64_t;U bit(int i){return 1ULL<<i;}int pc(U x){return __builtin_popcountll(x);}int at(U x){return __builtin_ctzll(x);}const U DM=127ULL<<21,BM=2047ULL<<28,cm=1|(1ULL<<7)|(1ULL<<14);
U g[39];int M[39][39],bt[11],key0[2048],size0[2048],h[7],par,ix;unordered_map<int,vector<U>>bins;long long stat[12];
vector<U> rows(int m,int n){vector<U> vs;
 for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){U k=bit(a)|bit(b)|bit(c)|(U(m)<<21);int ces=pc(k&cm);if(ces>1)continue;
 bool ok=true;int key=0;for(int d=0;d<7;d++){int t=2-((m>>d)&1)-((n>>d)&1)-pc(k&g[21+d]);if(t<0||t>3){ok=false;break;}key|=t<<(2*d);}if(!ok)continue;
 for(int d=-1;d<7;d++){if(d>=0&&!(key>>(2*d)&3))continue;int s=key-(d<0?0:(1<<(2*d)));auto it=bins.find((3+ces)*16384+s);if(it==bins.end())continue;for(U b:it->second){U v=k|b;
  for(int i=0;i<39&&ok;i++)if(pc(g[i]&v)+int(v>>i&1)>2)ok=false;
  for(U u=v;u&&ok;u&=u-1)for(U w=u&(u-1);w;w&=w-1)if(!M[at(u)][at(w)]){ok=false;break;}
  if(ok)vs.push_back(v);ok=true;}}}
 return vs;}
int main(){string l;while(getline(cin,l)){istringstream in(l);in>>ix>>par;for(int&i:h)in>>i;for(U &v:g)in>>v;
 int tmp,n;for(int i=0;i<11;i++)in>>tmp;in>>n;vector<int>ts(n);for(int &t:ts)in>>t;if(n!=2||set<int>(ts.begin(),ts.end()).size()!=2||count_if(ts.begin(),ts.end(),[](int m){return m&15;})!=1||any_of(ts.begin(),ts.end(),[](int m){return pc(m)!=2||pc(m&15)>1;}))continue;
 bool good=true;for(int i=0;i<11;i++){bt[i]=(g[i+28]>>21)&127;if(pc(bt[i]&15)>2)good=false;}if(!good)continue;
 for(int i=0;i<39;i++)for(int j=0;j<39;j++)M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);
 bins.clear();key0[0]=0;for(int j=1;j<2048;j++){int t=at(j);int a=0;for(int i=0;i<7;i++)a+=((bt[t]>>i)&1)<<(2*i);key0[j]=key0[j&(j-1)]+a;int c=pc(j);if(c==3||c==4)bins[c*16384+key0[j]].push_back(U(j)<<28);}
 {int m=ts[0],n=ts[1];stat[0]++;
 auto A=rows(m,n),B=rows(n,m);if(A.empty()||B.empty())continue;stat[1]++;
 bool any=false;for(U a:A)for(U b:B){
 int common=pc(a&b);if(common>1)continue;
 int pay=0;bool yes=true;
 for(int i=0;i<39;i++){
   int d=pc(g[i]&DM)+int(a>>i&1)+int(b>>i&1),y=i<21?int(i%7==0)-1:i<28?1:-1;
   int v=3*int(i>=21&&i<28)-d-2*y; pay+=v*(v+1)/2;
   if(pay>1||pc(a&g[i])+int(a>>i&1)+int(b>>i&1)>2||pc(b&g[i])+int(a>>i&1)+int(b>>i&1)>2){yes=false;break;}
 }
 if(!yes)continue;int rem=1-common;for(int d=0;d<7;d++){int k=2-((m>>d)&1)-((n>>d)&1);int x=k-pc(a&g[d+21]),y=k-pc(b&g[d+21]);if(min(x,y)<0)yes=false;rem+=x+y;}if(!yes||pay+rem!=1)continue;
 any=true;stat[3]++;cout<<ix<<' '<<par<<' '<<0;for(U v:g)cout<<' '<<v;cout<<' '<<a<<' '<<b<<'\n';
 }stat[2]+=any;}
 }cerr<<"END";for(auto z:stat)cerr<<' '<<z;cerr<<'\n';}