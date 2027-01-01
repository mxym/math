// Zhang, Yongxian. Exact enumeration. Output: i j, 16 root masks, 20 double masks.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
using VV=vector<V>;
int bc(int x){return __builtin_popcount((unsigned)x);}
int tr(int x,const V&p){int s=0;for(int i=0;i<(int)p.size();i++)if(x>>i&1)s|=1<<p[i];return s;}
V graph(const V&C){V G(8);for(int i=0;i<8;i++)G[i]=1<<(i^1);
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(C[i]>>j&1){G[i]|=1<<(4+j);G[4+j]|=1<<i;}return G;}
VV perm4(){V p={0,1,2,3};VV Q;do{if((p[0]^p[1])==1&&(p[2]^p[3])==1)Q.push_back(p);}while(next_permutation(p.begin(),p.end()));return Q;}
VV gmats(){auto sig=perm4();V masks={3,5,6,9,10,12};set<V> S;
 for(int a:masks)for(int b:masks)for(int c:masks)for(int d:masks){V x={a,b,c,d};bool ok=true;
  for(int j=0;j<4;j++){int s=0;for(int v:x)s+=v>>j&1;if(s!=2)ok=false;}
  if(!ok)continue;V g=graph(x);for(int j=0;j<8;j++)for(int i=0;i<j;i++)if(bc(g[i]&g[j])+(g[i]>>j&1)>2)ok=false;
  if(!ok)continue;V key=x;
  for(auto&p:sig)for(auto&q:sig){V k;for(int i:p)k.push_back(tr(x[i],q));key=min(key,k);}S.insert(key);}
 return VV(S.begin(),S.end());}
VV aut(const V&g){VV z;auto pp=perm4();for(auto&p:pp)for(auto&q:pp){V s=p;for(int a:q)s.push_back(4+a);
 bool ok=true;for(int i=0;i<8;i++)if(tr(g[i],s)!=g[s[i]])ok=false;if(ok)z.push_back(s);}return z;}
VV slots(const V&g){VV s(3);for(int j=1;j<8;j++)for(int i=0;i<j;i++){
 int k=2-(g[i]>>j&1)-bc(g[i]&g[j]);assert(k>=0);
 while(k--)s[(i>=4)+(j>=4)].push_back(1<<i|1<<j);}
 for(auto&v:s)sort(v.begin(),v.end());assert(s[0].size()==6&&s[1].size()==8&&s[2].size()==6);return s;}
struct bank{V row;array<int,64>cnt{};};
vector<bank> options(V a,V b){set<V> seen;vector<bank> out;
 do{bank z;bool ok=true;for(int k=0;k<(int)a.size();k++)z.row.push_back(a[k]|(b[k]<<8));
 sort(z.row.begin(),z.row.end());if(!seen.insert(z.row).second)continue;
 for(int i=0;i<(int)z.row.size();i++){int u=z.row[i]&255,v=z.row[i]>>8;
  for(int j=0;j<i;j++)if(bc(z.row[i]&z.row[j])>2)ok=false;
  for(int r=0;r<8;r++)if(u>>r&1)for(int c=0;c<8;c++)if(v>>c&1)if(++z.cnt[8*r+c]>2)ok=false;}
 if(ok)out.push_back(z);
 }while(next_permutation(b.begin(),b.end()));return out;}
V key(const bank&b,int h,bool comp){V v;for(int i=h;i<h+4;i++)for(int j=h;j<h+4;j++)v.push_back(comp?2-b.cnt[8*i+j]:b.cnt[8*i+j]);return v;}
void charts(int cid,int did,const V&u,const V&v){VV a=slots(u),b=slots(v);auto au=aut(u),av=aut(v);set<V> orbit;
 auto X=options(a[0],b[0]),Y=options(a[1],b[1]),Z=options(a[2],b[2]);
 map<V,VV> L,R;for(auto&x:X)L[key(x,0,false)].push_back(x.row);for(auto&z:Z)R[key(z,4,false)].push_back(z.row);
 for(auto&y:Y)for(auto&x:L[key(y,0,true)])for(auto&z:R[key(y,4,true)]){
 V s=x;s.insert(s.end(),y.row.begin(),y.row.end());s.insert(s.end(),z.begin(),z.end());sort(s.begin(),s.end());if(orbit.count(s))continue;
 bool ok=true;for(int i=0;i<20&&ok;i++)for(int j=0;j<i;j++)if(bc(s[i]&s[j])>2){ok=false;break;}if(!ok)continue;
 for(auto&p:au)for(auto&q:av){V t;for(int w:s)t.push_back(tr(w&255,p)|(tr(w>>8,q)<<8));sort(t.begin(),t.end());orbit.insert(t);}
 // Reorder V to negative first, positive second. The first octad then is bits [0:4],[8:12].
 cout<<cid<<" "<<did;for(int h:u)cout<<" "<<h;
 for(int i=0;i<8;i++){int h=v[i^4];cout<<" "<<(((h&15)<<12)|((h>>4)<<8));}
 V ss;for(int m:s)ss.push_back((m&255)|((m&3840)<<4)|((m&61440)>>4));sort(ss.begin(),ss.end());for(int m:ss)cout<<" "<<m;cout<<"\n";
 }}
int main(){auto ms=gmats();assert(ms.size()==4);for(int i=0;i<4;i++)for(int j=i;j<4;j++)charts(i,j,graph(ms[i]),graph(ms[j]));}

