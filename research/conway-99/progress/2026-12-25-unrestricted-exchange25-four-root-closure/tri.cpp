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
int main(){int N;cin>>N;int totals[10]{};
 for(int ib=0;ib<N;ib++){Board B;cin>>B.id;for(U& x:B.a)cin>>x;cin>>B.R;B.prep();
 auto L=roots(B);for(auto&q:group(B,L,-1)){
 totals[0]++;
 U AA[28]{},RR[4]={B.pr[0],B.pr[1],B.pr[2],3u<<26},CC[4]={B.cr[0],B.cr[1],B.cr[2],q.v};
 copy(B.a.begin(),B.a.end(),AA);AA[26]=q.a;AA[27]=q.b;
 for(int i=0;i<26;i++)AA[i]|=((q.a>>i&1)<<26)|((q.b>>i&1)<<27);
 bool ok=true, pair=true;int c=10-wt(q.v),hh=2-wt(q.h);
 int inc[2]={6-wt(q.a)-hh,6-wt(q.b)-hh};assert(inc[0]+inc[1]+hh==c);
 for(int i=0;i<28;i++){
  int nu=12+8*(int(RR[0]>>i&1)-int(CC[0]>>i&1))+2*(wt(AA[i]&RR[0])-wt(AA[i]&CC[0]));
  int z=14-wt(AA[i])-nu;assert(z>=0);
  for(int k=0;k<3;k++)assert(6+wt(AA[i]&RR[k])+4*(int(RR[k]>>i&1)-int(CC[k]>>i&1))-nu/2-wt(AA[i]&CC[k])==0);
  int x=6+wt(AA[i]&RR[3])+4*(int(RR[3]>>i&1)-int(q.v>>i&1))-nu/2-wt(AA[i]&q.v);
  if(x<max(0,z+c-21)||x>min(c,z))ok=false;
  if(i>=26)continue;
  int lim[2];for(int j=0;j<2;j++)lim[j]=2-int(AA[i]>>(26+j)&1)-wt(AA[i]&AA[26+j]);
  bool s=false;for(int h=0;h<=min(hh,x);h++)for(int a=0;a<=inc[0];a++){int b=x-h-a;if(b<0||b>inc[1]||a+h>lim[0]||b+h>lim[1])continue;s=true;}
  if(!s)pair=false;
 }
 if(!ok)continue;totals[1]++;if(!pair)continue;totals[2]++;
 cout<<B.id<<" "<<q.a<<" "<<q.b<<'\n';
 }}
 assert(N==589&&totals[0]==198925&&totals[1]==0&&totals[2]==0);cerr<<"triangle-iso:"<<totals[0]<<" "<<totals[1]<<" "<<totals[2]<<'\n';}
