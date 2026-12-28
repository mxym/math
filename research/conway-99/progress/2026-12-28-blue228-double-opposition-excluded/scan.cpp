#include <algorithm>
#include <array>
#include <vector>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
using namespace std;using U=unsigned;using V=vector<U>;using A=array<U,27>;int pc(U x){return __builtin_popcount(x);}int lo(U x){return __builtin_ctz(x);}U bit(int k){return 1u<<k;}using Dom=array<V,27>;int cap=1,seen=0;long long nodes;bool show=false;int gid=0;
vector<U> masks(const A&B,U P,U M){V s={0},pv,mv;
 for(U a=P;a;a&=a-1)for(U b=M;b;b&=b-1)s.push_back((a&-a)|(b&-b));
 for(U a=P;a;a&=a-1)for(U b=a&(a-1);b;b&=b-1)if(pc(B[lo(a)]&B[lo(b)]&M)==1)pv.push_back((a&-a)|(b&-b));
 for(U a=M;a;a&=a-1)for(U b=a&(a-1);b;b&=b-1)if(pc(B[lo(a)]&B[lo(b)]&P)==1)mv.push_back((a&-a)|(b&-b));
 for(U a:pv)for(U b:mv)s.push_back(a|b);assert(s.size()==129);return s;}
bool compatible(int i,U x,int j,U y){bool e=x>>j&1;return e==bool(y>>i&1)&&pc(x&y)<=2-e;}
bool reduce(Dom&d){for(bool ch=true;ch;){ch=false;for(int i=0;i<27;i++)for(int j=0;j<27;j++)if(i!=j){int k=0;auto&m=d[i];for(U x:m){bool ok=false;for(U y:d[j])if(compatible(i,x,j,y)){ok=true;break;}if(ok)m[k++]=x;}if(!k)return false;if(m.size()!=k){m.resize(k);ch=true;}}}return true;}
void dfs(Dom&d){
 if(cap>=0&&seen>=cap)return;nodes++;if(!reduce(d))return;int best=-1;for(int i=0;i<27;i++)if(d[i].size()>1&&(best==-1||d[best].size()>d[i].size()))best=i;
 if(best<0){seen++;if(show){cout<<gid;for(auto&v:d)cout<<" "<<v[0];cout<<"\n";}return;}for(U x:d[best]){Dom t=d;t[best]={x};dfs(t);if(cap>=0&&seen>=cap)return;}}
int main(int argc,char**argv){if(argc>1)cap=atoi(argv[1]);int first=argc>2?atoi(argv[2]):0,stride=argc>3?atoi(argv[3]):1;show=argc>4;long long total=0;int id=-1;array<int,10> role;while(cin>>role[0]){id++;for(int j=1;j<10;j++)cin>>role[j];int h[2][16];U P[2]{},M[2]{};for(int t=0;t<2;t++)for(int j=0;j<16;j++){cin>>h[t][j];(j<8?P[t]:M[t])|=bit(h[t][j]);}A B;for(auto&x:B)cin>>x;if(id<first||(id-first)%stride)continue;
 auto f=masks(B,P[0],M[0]),g=masks(B,P[1],M[1]);U F=P[0]|M[0],G=P[1]|M[1],S=F&G;Dom d;assert(pc(S)==5);
 for(int i=0;i<27;i++){
  if(bit(i)&S){d[i]={B[i]};continue;}
  bool own=bit(i)&F;auto&vs=own?g:f;for(U z:vs)if((z&S)==(B[i]&S))d[i].push_back(B[i]|z);
 }
 nodes=seen=0;gid=id;dfs(d);total+=seen;cerr<<id<<" "<<seen<<" "<<nodes<<"\n";
 }cerr<<"END "<<total<<"\n";}
