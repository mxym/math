#include <algorithm>
#include <array>
#include <cassert>
#include <functional>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;using U=unsigned long long;using V=vector<U>;int pc(U w){return __builtin_popcountll(w);}int low(U w){return __builtin_ctzll(w);}U b(int x){return U(1)<<x;}
bool valid(const V&B){for(int i=0;i<B.size();i++)for(int j=0;j<i;j++)if(pc(B[i]&B[j])>2-int(B[i]>>j&1))return false;return true;}
int main(int argc,char**argv){bool emit=argc>1;int r,n,m;while(cin>>r>>n){V B(n);for(auto&u:B)cin>>u;cin>>m;V W(m),C;for(auto&u:W){cin>>u;if(u&b(r))C.push_back(u);}
 int todo=14-pc(B[r]),g[58][58]{};for(int i=0;i<n;i++)for(int j=0;j<=i;j++)g[i][j]=i==j?14-pc(B[i]):2-int(B[i]>>j&1)-pc(B[i]&B[j]);
 // Three common neighbors forbid duplicate row masks of size >=3. A two-station mask may repeat twice.
 V copies;for(U w:C){if(pc(w)>=3){copies.push_back(w);continue;}assert(pc(w)==2);int i=low(w),j=low(w&(w-1));int cap=g[max(i,j)][min(i,j)];assert(cap>=0&&cap<=2);for(int f=0;f<cap;f++)copies.push_back(w);}C.swap(copies);
 vector<char> chosen(C.size()); vector<int> v;int sols=0;vector<vector<pair<int,int>>> press(C.size());
 for(int h=0;h<C.size();h++)for(U a=C[h];a;a&=a-1){int j=low(a);for(U c=a;c;c&=c-1)press[h].emplace_back(low(c),j);}
 auto ok=[&](int h){if(chosen[h])return false;for(int j:v)if(pc(C[h]&C[j])>2)return false;for(auto [i,j]:press[h])if(g[i][j]<=0)return false;return true;};
 auto match=[&](auto&&me,U rest,V&news)->void{
  if(!rest){V a=B;for(int i=0;i<todo;i++){U oa=news[i]&((b(n))-1);for(U w=oa;w;w&=w-1)a[low(w)]|=b(n+i);a.push_back(news[i]);}
   if(valid(a)){sols++;if(emit){cout<<"B";for(U u:a)cout<<" "<<u;cout<<"\n";}}return;}
  int i=low(rest);U next=rest^b(i);for(U w=next;w;w&=w-1){int j=low(w);if(pc(news[i]&news[j])>1)continue;news[i]|=b(n+j);news[j]|=b(n+i);me(me,next^b(j),news);news[i]^=b(n+j);news[j]^=b(n+i);}
 };
 auto dfs=[&](auto&&me)->void{
  if(v.size()==todo){for(int i=0;i<n;i++)if(g[max(i,r)][min(i,r)])return;vector<int>x=v;sort(x.begin(),x.end());V add;U free=0;for(int i=0;i<todo;i++){U u=C[x[i]];if(!(u&B[r]))free|=b(i);add.push_back(u);}match(match,free,add);return;}
  vector<vector<int>>opts(n);for(int h=0;h<C.size();h++)if(ok(h))for(U w=C[h];w;w&=w-1)opts[low(w)].push_back(h);
  int p=-1,num=0;unsigned long long best=~U(0);
  for(int i=0;i<n;i++){int d=g[max(i,r)][min(i,r)];if(!d)continue;int sz=opts[i].size();if(sz<d||d>todo-v.size())return;unsigned long long s=1;
   for(int j=1;j<=d;j++){if(s>U(200000000000000)/max(1,sz-j+1)){s=U(200000000000000);break;}s=s*(sz-j+1)/j;}if(s<best){best=s;p=i;num=d;}}
  assert(p>=0);auto &Q=opts[p];auto sub=[&](auto&&next,int i,int d)->void{if(!d){me(me);return;}for(;i+d<=Q.size();i++){int h=Q[i];if(!ok(h))continue;for(auto [x,y]:press[h])--g[x][y];chosen[h]=1;v.push_back(h);
   next(next,i+1,d-1);v.pop_back();chosen[h]=0;for(auto [x,y]:press[h])++g[x][y];}};sub(sub,0,num);};
 dfs(dfs);cout<<"E "<<r<<" "<<sols<<"\n"<<flush;
 }}
