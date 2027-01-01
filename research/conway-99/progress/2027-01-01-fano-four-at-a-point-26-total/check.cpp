// Necessary test for five Fano supports through a vertex with up to four strong pairs.
// Input: four tip mask + three negative remote vertex indices (0-based) per axis.
#include <array>
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=__uint128_t;
constexpr U bit(int i){return U(1)<<i;}
int size84(U x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
int pop(int a){return __builtin_popcount(a);}
int mate(int a){return ((a&0x1555)<<1)|((a&0x2aaa)>>1);}
int label[84],id[14][14],f[5],n[15];
vector<int> positive[5];
U cores,home[5],shared;
long long nodes,total,peak;
using Domains=array<vector<U>,15>;

// Pending multiplicities are 0, 1 or 2 for each tip.
// At the first tip of positive demand, take the required other endpoints
// from the admissible exterior labels, choosing each subset exactly once.
int allowed[14];
void finish(int one,int two,U row,vector<U>&out){
 int left=one|two;
 if(!left){assert(size84(row)==12);out.push_back(row);return;}
 int a=__builtin_ctz(left),p=allowed[a]&left;
 bool twice=(two>>a)&1;one&=~(1<<a);two&=~(1<<a);
 while(p){
  int b=__builtin_ctz(p);p&=p-1;
  int B=1<<b;
  if(!twice)finish(one^B,two&~B,row|bit(id[a][b]),out);
  else for(int q=p;q;q&=q-1){
   int c=__builtin_ctz(q),D=B|(1<<c);
   finish(one^D,two&~D,row|bit(id[a][b])|bit(id[a][c]),out);
  }
 }
}
struct Piece{int odd,twice;U row;};
vector<Piece> choices[5];
void extend(int lev,int one,int two,U row,vector<U>&out){
 if(lev==5){finish(one,two,row,out);return;}
 for(auto t:choices[lev]){
  if((t.odd&~(one|two))||(t.twice&~two))continue;
  extend(lev+1,one^t.odd,two&~(t.odd|t.twice),row|t.row,out);
 }
}
void make(int r,vector<U>&out){
 int i=r/3,u=n[r],avoid=f[i];
 for(int a=0;a<14;a++)allowed[a]=0;
 for(int v=0;v<84;v++)if(!(cores&bit(v))&&!(label[v]&avoid)){
  int x=__builtin_ctz(label[v]),y=__builtin_ctz(label[v]&(label[v]-1));
  allowed[x]|=1<<y;allowed[y]|=1<<x;
 }
 for(auto &v:choices)v.clear();
 for(int j=0;j<5;j++)if(j!=i){
  int tips=pop(f[j]&label[u]);assert(tips<=1);
  // For a red pair the blind roots are all on the positive shore.
  if(!tips && (avoid&f[j]))choices[j].push_back({0,0,0});
  for(int v:positive[j])if(!(label[v]&avoid)||(bit(v)&shared&home[i])){
   if(tips)choices[j].push_back({label[v],0,bit(v)});
   else for(int b=3*j;b<3*j+3;b++){
    int w=n[b];if(label[w]&avoid)continue;
    choices[j].push_back({label[v]^label[w],label[v]&label[w],bit(v)|bit(w)});
   }
  }
 }
 int one=label[u]|mate(label[u]);
 assert((one&avoid)==0);
 int two=16383^(one|avoid);
 // In the home four-set each tip must be used twice; omit a perfect matching.
 for(int v:positive[i])for(int w:positive[i])if(v<w&&!(label[v]&label[w])){
  U row=0;for(int x:positive[i])if(x!=v&&x!=w)row|=bit(x);
  choices[i].push_back({0,0,row});
 }
 // Guess which of the shared positives are used. All incident blocks
 // must agree. Non-home shared vertices are debited in the initial assignment;
 // home ones are already accounted for by their saturated tips.
 array<vector<Piece>,5> init;
 for(int j=0;j<5;j++)init[j].swap(choices[j]);
 auto charge=[](int& o,int& t,U m){
  for(;m;m&=m-1){
   int x=((uint64_t)m)?__builtin_ctzll((uint64_t)m):64+__builtin_ctzll((uint64_t)(m>>64));
   if(t&label[x])return false;
   t|=o&label[x];o^=label[x];
  }
  return true;
 };
 for(U bits=shared;;bits=(bits-1)&shared){
  int o=0,t=0;
  if(charge(o,t,bits&~home[i]) && !(o&~(one|two)) && !(t&~two)){
   bool ok=true;
   for(int j=0;j<5;j++){
    choices[j].clear();
    for(Piece a:init[j]){
     if((a.row^bits)&home[j]&shared)continue;
     int s=0,d=0;
     if(charge(s,d,a.row&~(shared|home[i])))choices[j].push_back({s,d,a.row});
    }
    if(choices[j].empty()){ok=false;break;}
   }
   if(ok){
    sort(choices,choices+5,[](const auto& x,const auto& y){return x.size()<y.size();});
    extend(0,one^o,two&~(o|t),bits,out);
   }
  }
  if(!bits)break;
 }
 // Bits above the physical 84 positions give blind memberships.
 for(U& s:out)for(int j=0;j<5;j++)if(j!=i&&!(s&home[j]))s|=bit(84+j);
}
bool search(int left,const Domains&d,int *need){
 ++nodes;
 if(!left)return true;
 int a=-1;
 for(int r=14;r>=0;--r)if((left>>r&1)&&(a<0||d[r].size()<d[a].size()))a=r;
 left^=1<<a;
 int x=n[a];
 Domains next;
 int seq[15],k=0;
 for(int p=left;p;p&=p-1)seq[k++]=__builtin_ctz(p);
 sort(seq,seq+k,[&](int x,int y){return pair<size_t,int>{d[x].size(),x}<pair<size_t,int>{d[y].size(),y};});
 for(int t=0;t<k;t++)next[seq[t]].reserve(d[seq[t]].size());
 for(U row:d[a]){
  bool live=true;
  int todo[5];copy(need,need+5,todo);
  int fl=row>>84;
  if(fl&~need[a/3])continue;
  todo[a/3]^=fl;
  if(!(left&(7<<(3*(a/3))))&&todo[a/3])continue;
  int avail[5]={};
  for(int t=0;t<k;t++){
   int r=seq[t],y=n[r];
   bool e=(row&bit(y))!=0;
   int common=2-e-pop(label[x]&label[y]);
   auto& v=next[r];v.clear();
   int xj=r/3;
   bool last=pop(left&(7<<(3*xj)))==1;
   for(U s:d[r]){
    if(last&&int(s>>84)!=todo[xj])continue;
    if(bool(s&bit(x))!=e)continue;
    U z=s&row;
    if((z>>84)&&(e || a/3==r/3))continue;
    if(size84(z&(bit(84)-1))==common){v.push_back(s);avail[xj]|=int(s>>84);}
   }
   if(v.empty()){live=false;break;}
  }
  if(live)for(int j=0;j<5;j++)if(todo[j]&~avail[j])live=false;
  if(live&&search(left,next,todo))return true;
 }
 return false;
}
int main(){
 int m=0;
 for(int a=0;a<14;a++)for(int b=a+1;b<14;b++)if((a^1)!=b){
  label[m]=(1<<a)|(1<<b);id[a][b]=id[b][a]=m++;
 }
 assert(m==84);
 int idx;long long count=0;
 while(cin>>idx){
  nodes=0;cores=0;
  for(int i=0;i<5;i++){
   cin>>f[i];assert(pop(f[i])==4&&!(mate(f[i])&f[i]));
   positive[i].clear();home[i]=0;
   for(int x=0;x<84;x++)if(pop(f[i]&label[x])==2){
    positive[i].push_back(x);cores|=bit(x);home[i]|=bit(x);
   }
   int free=16383^(mate(f[i])|f[i]);assert(positive[i].size()==6);
   for(int j=0;j<3;j++){
    int x;cin>>x;assert(cin&&0<=x&&x<84&&(label[x]&free)==label[x]);
    free^=label[x];cores|=bit(x);n[3*i+j]=x;
   }
   assert(!free);
  }
  shared=0;for(int x=0;x<5;x++)for(int y=0;y<x;y++)shared|=home[x]&home[y];
  assert(size84(shared)<=4 && size84(cores)==45-size84(shared));
  Domains d;bool ok=true;
  for(int r=14;r>=0;r--){make(r,d[r]);if(d[r].empty()){ok=false;break;}}
  int need[5]={};
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i!=j&&(f[i]&f[j]))need[i]|=1<<j;
  if(ok&&search(32767,d,need)){cerr<<"OPEN "<<idx<<" "<<nodes<<endl;return 1;}
  peak=max(peak,nodes);total+=nodes;++count;
  if(count%100==0)cerr<<"checked "<<count<<" "<<total<<" "<<peak<<endl;
 }
 assert(cin.eof());
 cout<<"PASS "<<count<<" "<<total<<" "<<peak<<endl;
}

