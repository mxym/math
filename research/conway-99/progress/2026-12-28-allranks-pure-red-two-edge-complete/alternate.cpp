#include <iostream>
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;using U=unsigned;using Row=array<U,30>;using Vars=array<vector<U>,31>;
U bit(int i){return 1u<<i;}int pc(U x){return __builtin_popcount(x);}int low(U x){return __builtin_ctz(x);}
const U CP=9,FP=255,FM=255<<8,GP=9+(63<<16),GM=255<<22;
vector<U> singles(U x){vector<U> s;for(;x;x&=x-1)s.push_back(x&-x);return s;}
vector<U> gen(Row&B,U P,U M){
 vector<U> p,m,v={0};for(U a:singles(P))for(U b:singles(M))v.push_back(a|b);
 for(U a:singles(P))for(U b:singles(P))if(a>b&&pc(B[low(a)]&B[low(b)]&M)==1)p.push_back(a|b);
 for(U a:singles(M))for(U b:singles(M))if(a>b&&pc(B[low(a)]&B[low(b)]&P)==1)m.push_back(a|b);
 for(U a:p)for(U b:m)v.push_back(a|b);assert(v.size()==129);return v;
}
bool test(Row&B,int i,U z){
 for(int j=0;j<30;j++){if(j==i)continue;
  if(pc(B[j]&z)>2-int(z>>j&1))return false;
  if(!(z>>j&1))continue;for(U u=z&(bit(j)-1);u;u&=u-1){int k=low(u);int n=pc(B[j]&B[k]&(i<30?~bit(i):~0u));if(n>=2-int(B[j]>>k&1))return false;}
 }return true;
}
bool compatible(int i,U a,int j,U b){bool edge=a>>j&1;
 return edge==bool(b>>i&1)&&pc(a&b)<=2-int(edge);}
bool build(Row B,Vars&vs,int e){
 auto fs=gen(B,FP,FM),gs=gen(B,GP,GM);
 for(int i=0;i<31;i++){
  if(i==30){for(U f:fs)for(U g:gs)if(((f^g)&CP)==0 && (f&CP)!=CP && test(B,i,f|g))vs[i].push_back(f|g);continue;}
  bool fn=(FM>>i)&1,gn=(GM>>i)&1;
  if(!fn&&!gn){vs[i].push_back(B[i]);continue;}
  U P=fn?GP:FP,M=fn?GM:FM;auto& options=fn?gs:fs;
  for(U z:options)if((z&P)==(B[i]&P)){U row=B[i]|(z&M);if(test(B,i,row))vs[i].push_back(row);}
  if(vs[i].empty())return false;
 }
 bool again=true;
 while(again){
  again=false;
  for(int i=0;i<30;i++)if(vs[i].size()){
   for(int j=0;j<30;j++)if(i!=j){
    vector<U> out;for(U x:vs[i]){bool ok=false;for(U y:vs[j])if(compatible(i,x,j,y)){ok=true;break;}if(ok)out.push_back(x);}
    if(out.size()!=vs[i].size()){vs[i].swap(out);again=true;if(vs[i].empty())return false;}
   }
  }
 }
 vector<U> out;for(U z:vs[30]){
  bool ok=true;for(int i=0;i<30;i++){
   bool good=false;for(U a:vs[i])if(pc(z&a)<=2-int(z>>i&1)){good=true;break;}
   if(!good){ok=false;break;}
  }
  if(ok)out.push_back(z);
 }vs[30].swap(out);
 return !vs[30].empty();
}
int maxn=1;long long visited,leaves;bool one(Vars &v){
 bool changed=true;while(changed){changed=false;for(int i=8;i<30;i++)if(i<16||i>=22){
  for(int j=8;j<30;j++)if((j<16||j>=22)&&i!=j){vector<U> w;for(U x:v[i]){bool ok=false;for(U y:v[j])if(compatible(i,x,j,y)){ok=true;break;}if(ok)w.push_back(x);}
  if(w.size()!=v[i].size()){v[i].swap(w);changed=true;if(v[i].empty())return false;}}
 }}return true;}
void dfs(Vars &vv,int id){if(maxn>=0&&leaves>=maxn)return;visited++;if(!one(vv))return;int best=-1;
 for(int i=0;i<30;i++)if(vv[i].size()>1&&(best==-1||vv[i].size()<vv[best].size()))best=i;
 if(best==-1){leaves++;cout<<id;for(int i=0;i<30;i++)cout<<" "<<vv[i][0];cout<<"\n";return;}
 for(U x:vv[best]){Vars v=vv;v[best]={x};dfs(v,id);if(maxn>=0&&leaves>=maxn)return;}
}
int main(int argc,char**argv){string tag;Row b;int e=atoi(argv[1]);int skip=atoi(argv[2]),stride=atoi(argv[3]);maxn=atoi(argv[4]);long long ttl=0,nodes=0;int id=-1,nfinished=0;
 while(cin>>tag){for(auto&u:b)cin>>u;id++;if(id<skip||(id-skip)%stride)continue;Vars v;if(!build(b,v,e))continue;v[30].clear();leaves=visited=0;dfs(v,id);nodes+=visited;ttl+=leaves;nfinished++;if(nfinished%50==0)cerr<<"sample "<<id<<" n "<<nfinished<<" leaves "<<ttl<<" nodes "<<nodes<<"\n";}
 cerr<<"end "<<nfinished<<" leaves "<<ttl<<" nodes "<<nodes<<"\n";}

