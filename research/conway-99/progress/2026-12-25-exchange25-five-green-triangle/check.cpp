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
bool cap4(const Board&B,const Pair&x,const Pair&y){
 U L[4]={x.a,x.b,y.a,y.b};for(U v=x.v|y.v;v;v&=v-1){int u=bit(v),d=0;U one=0,two=0;for(U l:L)if(l>>u&1){d++;if((two&l&~(1u<<u))||(one&l&B.cap1[u]))return false;two|=one&l;one|=l;}if(d+B.nU[u]+int(wt(B.a[u]))>14)return false;}return true;
}
bool station(const Board&A,const Pair&x,const Pair&y){
 U F=x.v&y.v;int rem=4-wt(F);U roots[4]={x.a,x.b,y.a,y.b};
 for(U t=x.v^y.v;t;t&=t-1){
  int v=bit(t),d=0;for(U r:roots)d+=int(r>>v&1);
  int exact=2+d-A.nU[v]/2,known=wt(A.a[v]&F);
  if(exact<known||exact>known+rem)return false;
 }return true;
}
int main(){int N;cin>>N;for(int i=0;i<N;i++){
 Board B;cin>>B.id;for(U& x:B.a)cin>>x;cin>>B.R;B.prep();
 // Positive control: the identity is exact on all differences of two of the three CORE pairs.
 int internal=0;for(int j=0;j<3;j++)for(int k=0;k<j;k++)for(U t=B.cr[j]^B.cr[k];t;t&=t-1){
  int q=bit(t),d=wt(B.a[q]&(B.pr[j]|B.pr[k]));assert(2+d-B.nU[q]/2==wt(B.a[q]&(B.cr[j]&B.cr[k])));internal++;
 }
 auto l=roots(B);vector<Pair> grp[4];for(int j=-1;j<3;j++)grp[j+1]=group(B,l,j);
 for(int j=-1;j<3;j++)for(int k=j;k<3;k++){LL t=0,u=0,z=0;
  auto& pp=grp[j+1];auto& qq=grp[k+1];for(size_t a=0;a<pp.size();a++)for(size_t b=(j==k?a:0);b<qq.size();b++){
   auto &x=pp[a],&y=qq[b];if(!comp(x,y))continue;t++;if(!cap4(B,x,y))continue;u++;if(station(B,x,y))z++;
  }cout<<B.id<<" "<<j<<" "<<k<<" "<<t<<" "<<u<<" "<<z<<" "<<internal<<"\n";
 }
}}
