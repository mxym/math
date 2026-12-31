#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;using U=uint64_t;using V=vector<U>;using DS=vector<V>;U bit(int i){return U(1)<<i;}int pc(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}int cap[4][4]={{0,4,0,10},{4,0,0,10},{0,0,0,14},{1,1,3,9}};
struct B{int idx,n,t[40],limit=2000,nodes=0,leaves=0;U types[3][4]{};V adj,answer;DS raw;
 bool ok(V const&m){for(int i=0;i<n;i++){if(pc(m[i])>14)return false;for(int j=0;j<3;j++)for(int k=0;k<4;k++)if(pc(m[i]&types[j][k])>cap[(t[i]>>(2*j))&3][k])return false;for(int j=0;j<i;j++)if(pc(m[i]&m[j])>2-int((m[i]>>j)&1))return false;}return true;}
 V add(V const&m,int i,U u){V a=m;a[i]|=u;for(U x=u;x;x&=x-1)a[low(x)]|=bit(i);return a;}
 int dfs(V const&m,DS const&d,U todo){if(++nodes>limit)return 2;if(!todo){if(!ok(m))return 0;for(int i=0;i<n;i++)for(int k=0;k<3;k++)for(int h=0;h<2;h++)if(pc(m[i]&types[k][h])!=cap[(t[i]>>(2*k))&3][h])return 0;leaves++;cout<<"M "<<idx;for(U a:m)cout<<" "<<a;cout<<"\n";return 0;}
 DS e=d;int v=-1;U lo[40]{},hi[40]{};for(U w=todo;w;w&=w-1){int i=low(w);auto &rr=e[i];int q=0;U a=~U(0),b=0;for(U x:rr)if(ok(add(m,i,x))){rr[q++]=x;a&=x;b|=x;}rr.resize(q);if(!q)return 0;lo[i]=a;hi[i]=b;if(v<0||q<int(e[v].size()))v=i;}
 for(int x=0;x<24;x++)for(int h=0;h<2;h++){int u=0,w0=0,k=cap[(t[x]>>4)&3][h];for(int y=0;y<n;y++)if(((t[y]>>4)&3)==h){if(todo&bit(y)){if(lo[y]&bit(x))u++;if(hi[y]&bit(x))w0++;}else if(m[x]&bit(y))u++,w0++;}if(u>k||w0<k)return 0;}
 for(U x:e[v]){int r=dfs(add(m,v,x),e,todo&~bit(v));if(r)return r;}return 0;}
 void read(istream&i,int nn){n=nn;adj.resize(n);raw.resize(n);for(int x=0;x<n;x++){i>>t[x];for(int j=0;j<3;j++)types[j][t[x]>>(2*j)&3]|=bit(x);}for(auto &u:adj)i>>u;for(int x=24;x<n;x++){int k;i>>k;raw[x].resize(k);for(auto &v:raw[x])i>>v;}}
};
int main(int ac,char**av){int j=atoi(av[1]),lim=atoi(av[2]),num=atoi(av[3]),off=ac>4?atoi(av[4]):0;ifstream in("host"+to_string(j)+".dat");int i,n,k=0,st[3]{};while(in>>i>>n){B b;b.idx=k;b.limit=lim;b.read(in,n);if(k++<off)continue;int s=b.dfs(b.adj,b.raw,(bit(n)-1)^((1<<24)-1));st[s]++;cout<<"S "<<k-1<<" "<<i<<" "<<s<<" "<<b.nodes<<" "<<b.leaves<<endl;if(k>=off+num)break;}cerr<<"finished "<<j<<" "<<k<<" "<<st[0]<<" "<<st[1]<<" "<<st[2]<<endl;}
