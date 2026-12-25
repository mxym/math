#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <map>
#include <set>
#include <tuple>
#include <vector>
using namespace std;
using U=uint32_t; using LL=long long;
int wt(U z){return __builtin_popcount(z);} int bit(U z){return __builtin_ctz(z);}
struct Board{array<U,26>a{};U R=0;int id=-1;array<int,26>nU{};U cr[3]{},hr[3]{},pr[3]{};U cap1[26]{},cap0[26]{};
 void prep(){U bb=0;for(int i=0;i<8;i++)for(int j=0;j<3;j++){int v=8*j+i;if((j==0&&i>=4)||(j>0&&i<4&&!(R>>v&1)))bb|=1u<<v;}bb|=3u<<24;
 for(int z=0;z<3;z++){pr[z]=R&(255u<<(8*z));U v=pr[z],x=a[bit(v)],y=a[bit(v&(v-1))];cr[z]=x|y;hr[z]=x&y;assert(wt(cr[z])==10&&wt(hr[z])==2);}
 for(int v=0;v<26;v++){int b=int(pr[0]>>v&1)-int(bb>>v&1);nU[v]=12+8*b+2*(wt(a[v]&pr[0])-wt(a[v]&bb));for(int j=0;j<26;j++)if(v!=j){int cap=2-(a[v]>>j&1)-wt(a[v]&a[j]);assert(cap>=0);if(cap==0)cap0[v]|=1u<<j;if(cap==1)cap1[v]|=1u<<j;}}
 }
};
struct Tmpl{int bb;array<U,64>d{};};vector<Board> F;vector<Tmpl>T;
struct Pair{U a,b,v,h;};
vector<U> roots(const Board& B){
 vector<U>L;
 for(int t=-1;t<=1;t++){
  vector<U> grp[3];
  for(int i=0;i<3;i++)for(int a=-1;a<4;a++)for(int b=-1;b<4;b++){
   if((a>=0)-(b>=0)!=t)continue;
   U v=(a<0?0:1u<<(8*i+a))|(b<0?0:1u<<(8*i+4+b));if(!(v&B.R))grp[i].push_back(v);
  }
  for(U x:grp[0])for(U y:grp[1])for(U w:grp[2])for(U e=0;e<4;e++){
   U a=x|y|w|(e<<24);bool ok=1; // at either external genuine root: exactly two hits into each stationary C_i.
   for(int i=0;i<3;i++)if(wt(a&B.cr[i])!=2)ok=0;
   for(int i=0;i<26&&ok;i++) {
    if(wt(a&B.a[i])+int(a>>i&1)>2)ok=0;
    if((a>>i&1)&&((a&B.cap0[i])||14-wt(B.a[i])-B.nU[i]<=0))ok=0;
   }
   if(ok&&wt(a)<=6)L.push_back(a);
  }
 }
 return L;
}
vector<Pair> group(const Board&B,const vector<U>&L,int aligned){
 vector<Pair> P;
 for(size_t i=0;i<L.size();i++)for(size_t j=i;j<L.size();j++){
  U a=L[i],b=L[j],v=a|b,h=a&b;if(wt(h)>2)continue;
  bool good=1;
  for(int k=0;k<3;k++)if(wt(h&B.cr[k])!=(k!=aligned)||wt(v&B.hr[k])!=(k!=aligned))good=0;
  if(!good)continue;
  for(U t=h;t;t&=t-1){int i=bit(t);if((h&B.cap1[i])||14-(int)wt(B.a[i])-B.nU[i]<2)good=0;}
  if(good)P.push_back({a,b,v,h});
 }
 return P;
}
bool comp(const Pair&x,const Pair&y){return !(x.h&y.v)&&!(y.h&x.v)&&wt(x.v&y.v)<=4&&wt(x.a&y.a)<=2&&wt(x.a&y.b)<=2&&wt(x.b&y.a)<=2&&wt(x.b&y.b)<=2;}
int lab(U x,const int p[6]){int s=0;for(int i=0;i<6;i++)s|=((x>>p[i])&1)<<i;return s;}
void makeT(){
 for(int i=0;i<(int)F.size();i++){const auto&B=F[i];array<int,3> pi={0,1,2};
 do{for(int e=0;e<8;e++){int p[6];for(int k=0;k<3;k++){U z=B.pr[pi[k]];int s=e>>k&1;p[2*k+s]=bit(z);p[2*k+1-s]=bit(z&(z-1));}
 Tmpl t;t.bb=i;for(int u=0;u<26;u++){int z=lab(B.a[u],p);if(z)t.d[z]|=1u<<u;}T.push_back(t);}}while(next_permutation(pi.begin(),pi.end()));
 }
}
// A table feature consists of sorted signature/station-height pairs and an optional physical adjacency relation.
int sid(int s,int ht){assert(ht>=0&&ht<=14&&ht%2==0);return 8*s+ht/2;}
using Bits=vector<uint64_t>;map<pair<int,int>,Bits> freq;map<tuple<int,int,int>,Bits> eidx;
void mark(Bits&v,int j){if(v.empty())v.resize((T.size()+63)/64);v[j/64]|=1ull<<(j%64);}
void indexT(){
 for(int i=0;i<(int)T.size();i++){const auto&t=T[i];const auto&B=F[t.bb];vector<pair<int,int>> vals;
  map<int,int> f;
  for(int s=1;s<64;s++)for(U v=t.d[s];v;v&=v-1){int z=bit(v);int id=sid(s,B.nU[z]);vals.push_back({id,z});f[id]++;}
  for(auto [s,n]:f)for(int j=1;j<=n;j++)mark(freq[{s,j}],i);
  for(size_t u=0;u<vals.size();u++)for(size_t v=0;v<u;v++){
   auto [a,z]=vals[u];auto[b,w]=vals[v];mark(eidx[{min(a,b),max(a,b),int(B.a[z]>>w&1)}],i);
  }
 }
}
bool see(const Bits&v,int n){return(v[n/64]>>(n%64))&1;}
struct Trace{int v,s;};struct Ans{LL triple=0,duo=0,overlay=0;int other=-1;};
bool test(const Board&B,Pair p[3],Ans&ans){
 U joint=p[0].v|p[1].v|p[2].v; U L[6]={p[0].a,p[0].b,p[1].a,p[1].b,p[2].a,p[2].b};
 if(wt(p[0].v&p[1].v&p[2].v)>2)return false;
 // All twelve roots are mutually nonadjacent. Do not exceed any A-core pair's residual graph codegree.
 for(U b=joint;b;b&=b-1){int u=bit(b);int d=0;U one=0,two=0;
  for(U l:L)if(l>>u&1){d++;if((two&l&~(1u<<u))||(one&l&B.cap1[u]))return false;two|=one&l;one|=l;}
  if(d+B.nU[u]+int(wt(B.a[u]))>14)return false;
 }
 ans.triple++;
 Trace tr[26];int n=0;U prior=0;array<int,512> fs{};
 vector<const Bits*> req;
 for(U z=joint;z;z&=z-1){int u=bit(z),s=0;for(int j=0;j<6;j++)if(L[j]>>u&1)s|=1<<j;
  int id=sid(s,B.nU[u]);auto q=freq.find({id,++fs[id]});if(q==freq.end())return false;req.push_back(&q->second);
  for(int v=0;v<n;v++){int id2=sid(tr[v].s,B.nU[tr[v].v]);auto t=eidx.find({min(id,id2),max(id,id2),int(B.a[u]>>tr[v].v&1)});if(t==eidx.end())return false;req.push_back(&t->second);}
  tr[n++]={u,s};
 }
 // Only necessary conditions: each occupied overlap vertex has the same exact six-root signature,
 // U-neighbor count, and prescribed edges to every other overlap vertex. The final matching handles equal hats if any.
 for(size_t off=0;off<req[0]->size();off++){
  uint64_t poss=(uint64_t)-1;for(auto q:req){poss&=(*q)[off];if(!poss)break;}
  for(;poss;poss&=poss-1){
   int ix=off*64+__builtin_ctzll(poss);const auto&t=T[ix];const auto&D=F[t.bb];
   array<U,26> dom{};for(int k=0;k<n;k++)for(U v=t.d[tr[k].s];v;v&=v-1){int z=bit(v);if(B.nU[tr[k].v]==D.nU[z])dom[k]|=1<<z;}
   auto rec=[&](auto&&self,int k,U used)->bool{
    if(k==n)return true;
    U ca=dom[k]&~used;for(;ca;ca&=ca-1){int z=bit(ca);array<U,26> old=dom;bool ok=true;
     for(int v=k+1;v<n;v++){dom[v]&=(B.a[tr[k].v]>>tr[v].v&1)?D.a[z]:~D.a[z];if(!dom[v]){ok=false;break;}}
     if(ok&&self(self,k+1,used|(1<<z)))return true;dom=old;
    }return false;
   };
   if(rec(rec,0,0)){ans.overlay++;ans.other=D.id;return true;}
  }
 }
 return false;
}
bool cap4(const Board&B,const Pair&x,const Pair&y){
 U L[4]={x.a,x.b,y.a,y.b};for(U v=x.v|y.v;v;v&=v-1){int u=bit(v),d=0;U one=0,two=0;for(U l:L)if(l>>u&1){d++;if((two&l&~(1u<<u))||(one&l&B.cap1[u]))return false;two|=one&l;one|=l;}if(d+B.nU[u]+int(wt(B.a[u]))>14)return false;}return true;
}
Ans run(const Board&B,int k,int miss){
 auto l=roots(B);vector<Pair> p[3];for(int j=0;j<3;j++)p[j]=group(B,l,(miss>>j&1)?-1:j);Ans ans;
 for(int i=0;i<(int)p[0].size();i++){auto&x=p[0][i];
  for(int j=0;j<(int)p[1].size();j++){if((miss&3)==3&&j<i)continue;
   auto&y=p[1][j];if(!comp(x,y)||(k<=1&&!cap4(B,x,y)))continue;
   for(int h=0;h<(int)p[2].size();h++){if((miss&6)==6&&h<j)continue;if((miss&5)==5&&h<i)continue;
    auto&z=p[2][h];if(!comp(x,z)||!comp(y,z))continue;ans.duo++;Pair q[]={x,y,z};if(test(B,q,ans))return ans;
   }
  }
 }return ans;
}
int main(int argc,char**argv){
 int num;cin>>num;
 for(int i=0;i<num;i++){Board b;cin>>b.id;for(U&x:b.a)cin>>x;cin>>b.R;b.prep();F.push_back(b);}
 makeT();indexT();int start=argc>1?atoi(argv[1]):0;int end=argc>2?atoi(argv[2]):num;int lo=argc>3?atoi(argv[3]):2,hi=argc>4?atoi(argv[4]):3;
 for(int k=hi;k>=lo;k--){LL tot=0,d=0,ov=0;for(auto&B:F)if(B.id>=start&&B.id<end)for(int miss=0;miss<8;miss++)if(wt(miss)==3-k){
   auto a=run(B,k,miss);tot+=a.triple;d+=a.duo;ov+=a.overlay;
   cout<<B.id<<" "<<k<<" "<<miss<<" "<<a.duo<<" "<<a.triple<<" "<<a.overlay<<" "<<a.other<<'\n';
  }cerr<<"k "<<k<<" subtotal "<<d<<" "<<tot<<" "<<ov<<"\n";}
}
