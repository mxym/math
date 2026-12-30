// Only two actual high 121s and a partially identified Hoffman set. No LP or rank test.
#include <iostream>
#include <string>
#include <cstdint>
#include <algorithm>
#include <array>
#include <map>
#include <cassert>
using namespace std;using bits=__uint128_t;
bits bit(int j){return bits(1)<<j;}
bits universe=bit(99)-1;
int sizeb(bits x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}
int fst(bits x){assert(x);return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}
bits readmask(){string s;cin>>s;auto k=s.find(':');return (bits(stoull(s.substr(0,k),nullptr,16))<<64)|stoull(s.substr(k+1),nullptr,16);}
struct Board{array<bits,99>lo,hi;};
struct Field{bits pos,neg,ends;};
int reject(Board b,bits c0,const array<Field,3>&orig){
 array<Field,6>fields;fields[0]=orig[0];fields[1]=orig[1];fields[2]=orig[2];for(int j=0;j<3;j++){auto f=orig[j];int a=2*j+1;bits P=0,N=0;for(int i=0;i<99;i++){int u=3*(i==0||i==a)-!!(b.lo[0]&bit(i))-!!(b.lo[a]&bit(i))-!!(f.pos&bit(i))+!!(f.neg&bit(i));assert(u>=-1&&u<=1);if(u==1)P|=bit(i);if(u==-1)N|=bit(i);}assert(sizeb(P)==5&&sizeb(N)==16);fields[3+j]={P,N,f.ends};}

 bits c1=universe;for(auto f:orig)c1&= ~((f.pos|f.neg)&~c0);
 for(int round=0;round<110;round++){
 int changes=0;
 auto force=[&](int i,bits yes,bits no){if((yes&~b.hi[i])||(no&b.lo[i])||(yes&no))return false;
 yes&=~b.lo[i];no&=b.hi[i];changes+=sizeb(yes)+sizeb(no);b.lo[i]|=yes;b.hi[i]&=~no;
 for(;yes;yes&=yes-1)b.lo[fst(yes)]|=bit(i);for(;no;no&=no-1)b.hi[fst(no)]&=~bit(i);return true;};
 auto mark=[&](bits yes,bits no){if((yes&~c1)||(no&c0)||(yes&no))return false;changes+=sizeb(yes&~c0)+sizeb(no&c1);c0|=yes;c1&=~no;return true;};
 auto quota=[&](int i,bits X,int low,int high){int l=sizeb(b.lo[i]&X),u=sizeb(b.hi[i]&X);if(l>high||u<low)return false;return force(i,u==low?b.hi[i]&X:0,l==high?X&~b.lo[i]:0);};
 if(sizeb(c0)>22||sizeb(c1)<22||!mark(sizeb(c1)==22?c1:0,sizeb(c0)==22?(universe&~c0):0))return 1;
 for(int i=0;i<99;i++){bits known=b.lo[i]&c0,possible=b.hi[i]&c1;int l=sizeb(known),u=sizeb(possible);
 if(l>4||!mark(u<4?bit(i):0,l>0?bit(i):0))return 1;
 if(c0&bit(i)){if(!mark(0,b.lo[i])||!force(i,0,c0))return 1;}
 else if(!(c1&bit(i))){if(l==4&&(!mark(0,b.lo[i]&~c0)||!force(i,0,c0&~b.lo[i])))return 1;
 if(u==4&&(!mark(possible,0)||!force(i,possible,0)))return 1;}
 if(!quota(i,universe,14,14))return 2;}
 for(auto f:fields)for(int i=0;i<99;i++){
  int sg=!!(f.pos&bit(i))-!!(f.neg&bit(i)),d=2+4*sg;
  int lo=max(sizeb(b.lo[i]&f.pos),sizeb(b.lo[i]&f.neg)-d),hi=min(sizeb(b.hi[i]&f.pos),sizeb(b.hi[i]&f.neg)-d);
  if(sg>0){int a=!!(f.ends&bit(i));lo=max(lo,a);hi=min(hi,a);}
  if(sg<0){lo=max(lo,2);hi=min(hi,2);}
  if(sg==0)hi=min(hi,(b.lo[i]&f.ends)?1:2);
  if(lo>hi||!quota(i,f.pos,lo,hi)||!quota(i,f.neg,lo+d,hi+d))return 3;
 }
 for(int f1=0;f1<3;f1++)for(int f2=f1+1;f2<3;f2++){auto a=fields[f1],b1=fields[f2];bits P=(a.pos&~b1.pos)|(b1.neg&~a.neg),M=(b1.pos&~a.pos)|(a.neg&~b1.neg);
 assert(!(a.pos&b1.neg)&&!(b1.pos&a.neg)&&sizeb(P)==11&&sizeb(M)==11);
 for(int i=0;i<99;i++){
 int sg=!!(P&bit(i))-!!(M&bit(i)),d=4*sg;
 int lo=max(sizeb(b.lo[i]&P),sizeb(b.lo[i]&M)-d),hi=min(sizeb(b.hi[i]&P),sizeb(b.hi[i]&M)-d);
 if(sg>0)hi=min(hi,1);if(sg<0)hi=min(hi,5);
 if(lo>hi||!quota(i,P,lo,hi)||!quota(i,M,lo+d,hi+d))return 5;
 }
 }
 for(auto f:fields){
   bits a=f.pos;while(a){int i=fst(a);a&=a-1;bits v=a;while(v){int j=fst(v);v&=v-1;
    int k=1+(sizeb(f.ends&(bit(i)|bit(j)))==1);
    bits l=b.lo[i]&b.lo[j]&f.neg,h=b.hi[i]&b.hi[j]&f.neg;
    if(sizeb(l)>k||sizeb(h)<k)return 6;if(sizeb(l)==k&&(!force(i,0,b.lo[j]&f.neg&~l)||!force(j,0,b.lo[i]&f.neg&~l)))return 6;
    if(sizeb(h)==k&&(!force(i,h,0)||!force(j,h,0)))return 6;
   }}}
 for(int i=1;i<99;i++)for(int j=0;j<i;j++){
  bits l=b.lo[i]&b.lo[j],h=b.hi[i]&b.hi[j];int n=sizeb(l),m=sizeb(h);
  if(n>2||m<1)return 4;
  if(n==2&&!force(i,0,bit(j)))return 4;if(m==1&&!force(i,bit(j),0))return 4;
  int lo=2-!!(b.hi[i]&bit(j)),hi=2-!!(b.lo[i]&bit(j));
  if(n>hi||m<lo)return 4;
  if(n==hi&&(!force(i,0,b.lo[j]&~l)||!force(j,0,b.lo[i]&~l)))return 4;
  if(m==lo&&(!force(i,h,0)||!force(j,h,0)))return 4;
 }
 if(!changes)return 0;
 }return 0;
}
int main(){Board root{};for(int i=0;i<99;i++)root.hi[i]=universe^bit(i);
 auto edge=[&](int u,int v){root.lo[u]|=bit(v);root.lo[v]|=bit(u);};
 for(int i=0;i<14;i++){edge(0,1+i);if(!(i%2))edge(1+i,2+i);}
 int x=15;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if(i/2!=j/2){edge(x,1+i);edge(x,1+j);x++;}assert(x==99);
 for(int i=0;i<15;i++)root.hi[i]=root.lo[i];for(int i=15;i<99;i++)root.hi[i]=(root.hi[i]&~(bit(15)-1))|root.lo[i];
 int key,n,N=0,good=0;map<int,int>hist;while(cin>>key){bits C=readmask();cin>>n;assert(n==3);array<Field,3>fields;
 for(int i=0;i<3;i++){int q,k,p;cin>>q>>k;bits a=readmask(),b=readmask();cin>>p;assert(q==1&&k==-1&&p==2*i+1&&sizeb(a)==5&&sizeb(b)==16&&!(a&b));
 fields[i]={a,b,bit(0)|bit(p)};}
 int v=reject(root,C,fields);hist[v]++;N++;if(!v){good++;cerr<<key<<" "<<(uint64_t)(C>>64)<<" "<<(uint64_t)C<<"\n";}}
 cout<<N<<" "<<good;for(auto [v,k]:hist)cout<<" "<<v<<":"<<k;cout<<"\n";return good?1:0;}

