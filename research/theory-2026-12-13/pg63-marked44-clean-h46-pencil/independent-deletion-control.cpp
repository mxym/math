#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <cstdint>
#include <cassert>
#include <string>
using namespace std;
using U=uint64_t;
int wt(U x){return __builtin_popcountll(x);}
int add5(int a,int b,int s){int c=0;for(int p=1;p<243;p*=3)c+=p*((a/p+s*(b/p))%3);return c;}
int dot(int a,int b){int c=0;for(int p=1;p<243;p*=3)c+=(a/p)*(b/p);return c%3;}
int norm(int a){return min(a,add5(0,a,2));}
struct Mask{
 U d[4]={};
 void set(int x){d[x/64]|=1ULL<<(x%64);}
 int count()const{return wt(d[0])+wt(d[1])+wt(d[2])+wt(d[3]);}
 int first()const{for(int k=0;k<4;k++)if(d[k])return k*64+__builtin_ctzll(d[k]);return -1;}
 void drop(int x){d[x/64]^=1ULL<<(x%64);}
 void meet(const Mask&r){for(int i=0;i<4;i++)d[i]&=r.d[i];}
 void subtract(const Mask&r){for(int i=0;i<4;i++)d[i]&=~r.d[i];}
};
int K[18],A[36],B[26],chart,label;

bool inside[243];
vector<U> cuts;Mask edges[243],holes[2][4][512];
long long ntests,nraw,ncolor,nodes;
long long nlimits[2]={};
U fingerprint=1469598103934665603ULL;unsigned controls=0;
int upper(Mask m,int limit){
 int c=0;
 while(m.count()){
  Mask q=m;
  do{
   int t=q.first();m.drop(t);q.meet(edges[t]);
  }while(q.count());
  if(++c>=limit)break;
 }
 return c;
}
void init(){
 fill(inside,inside+243,false);
 for(int a:K)inside[a]=true;
 cuts.clear();
 for(int p=1;p<243;p++)if(p==norm(p)){
  int lo=0;for(int x:K)lo+=!dot(p,x);
  for(int t=0;t<3;t++){
   U c=0;
   for(int i=0;i<36;i++)if((dot(p,A[i])+t)%3==0)c|=1ULL<<i;
   assert(lo+wt(c)<=20);
   if(lo+wt(c)==20)cuts.push_back(c);
  }
 }
 sort(cuts.begin(),cuts.end(),[](U x,U y){return wt(x)!=wt(y)?wt(x)<wt(y):x<y;});
 cuts.erase(unique(cuts.begin(),cuts.end()),cuts.end());
 for(int i=0;i<243;i++){
  edges[i]=Mask{};
  for(int j=0;j<243;j++)if(inside[norm(add5(i,j,2))])edges[i].set(j);
 }
 Mask full;for(int x=0;x<243;x++)full.set(x);
 for(int s=0;s<2;s++)for(int h=0;h<4;h++){
  Mask forb[9];
  for(int k=0;k<9;k++)for(int b:B)forb[k].set(add5(A[9*h+k],b,1+s));
  for(int u=0;u<512;u++){
   Mask m=full;
   for(int k=0;k<9;k++)if(!(u>>k&1))m.subtract(forb[k]);
   holes[s][h][u]=m;
  }
 }
}
void check(U r){
 Mask m[2];
 for(int s=0;s<2;s++){
  m[s]=holes[s][0][r&511];
  for(int h=1;h<4;h++)m[s].meet(holes[s][h][(r>>(9*h))&511]);
 }
 assert(wt(r)==8&&r<(1ULL<<36));
 fingerprint=(fingerprint^r)*1099511628211ULL;
 if(!ntests||ntests%65537==0){
  // Independently test every cell for both signs on periodic actual masks.
  for(int s=0;s<2;s++){
   bool available[243];fill(available,available+243,true);
   for(int i=0;i<36;i++)if(!(r>>i&1))for(int b:B)available[add5(A[i],b,s+1)]=false;
   for(int j=0;j<243;j++)assert(bool(m[s].d[j/64]>>(j%64)&1)==available[j]);
  }
  for(U c:cuts)assert(c&r);
  controls++;
 }
 ++ntests;
 int x=m[0].count(),y=m[1].count();
 if(min(x,y)<18||x+y<46)return;
 ++nraw;
 int s=(x>y);
 int a=upper(m[s],100);
 if(a<18)return;
 nlimits[0]++;
 int b=upper(m[1-s],100);
 if(b<18||a+b<46)return;
 nlimits[1]++;
 ncolor++;cout<<"COLOR "<<label<<" "<<r<<" "<<x<<" "<<y<<" "<<s<<" "<<a<<" "<<b<<endl;
}
void gen(U d,U pool,int k){

 if(wt(pool)<k)return;
 ++nodes;
 U avail=pool;
 for(U c:cuts)if(!(c&d)){
  if(k==0||!(avail=pool&c))return;
  break;
 }
 if(k==0){check(d);return;}
 for(;avail;avail&=avail-1){
  U bit=avail&-avail;pool^=bit;
  gen(d|bit,pool,k-1);
 }
}
#ifdef NDEBUG
#error Assertions required
#endif
int main(){
 cin>>label>>chart;
 for(int&x:K)cin>>x;
 for(int&x:B)cin>>x;
 for(int&x:A)cin>>x;
 assert(cin.good());
 string extra;assert(!(cin>>extra));
 init();
 assert(cuts.size()==126);
 // Positive controls: both artificial pools admit 18 and 28 labels summing
 // to 46. This does not assert compatibility between the two banks.
 for(int n:{18,28}){
  Mask m;
  for(int i=0;i<n;i++){
   assert(0<=A[i]&&A[i]<243);
   m.set(A[i]);
   for(int j=0;j<i;j++){
    assert(A[i]!=A[j]&&!inside[norm(add5(A[i],A[j],2))]);
    for(int k=0;k<j;k++)assert(add5(add5(A[i],A[j],1),A[k],1)!=0);
   }
  }
  assert(upper(m,100)==n);
 }
 cout<<"START "<<label<<" "<<chart<<" HITS "<<cuts.size()<<" CONTROLS 18 28"<<endl;
 for(U d=(1ULL<<8)-1;d<(1ULL<<36);){
  ++nodes;
  bool ok=true;
  for(U c:cuts)if(!(c&d)){ok=false;break;}
  if(ok)check(d);
  U l=d&-d, p=d+l;
  d=p|(((d^p)/l)>>2);
 }
 cout<<"END "<<label<<" "<<chart<<" NODES "<<nodes<<" SEEN "<<ntests<<" RAW "<<nraw
     <<" FIRST "<<nlimits[0]<<" OPEN "<<ncolor<<" DIRECT "<<controls<<" HASH "<<fingerprint<<endl;
 assert(ntests>0&&ncolor==nlimits[1]);
}
