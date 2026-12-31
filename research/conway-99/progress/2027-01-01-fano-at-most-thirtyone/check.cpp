// Necessary test for five Fano supports through a vertex with no strong pair.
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
U cores;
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
  if(!tips)choices[j].push_back({0,0,0});
  for(int v:positive[j])if(!(label[v]&avoid)){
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
 sort(choices,choices+5,[](const auto& x,const auto& y){return x.size()<y.size();});
 extend(0,one,two,0,out);
}
bool search(int left,const Domains&d){
 ++nodes;
 if(!left)return true;
 int a=-1;
 for(int r=14;r>=0;--r)if((left>>r&1)&&(a<0||d[r].size()<d[a].size()))a=r;
 left^=1<<a;
 int x=n[a];
 Domains next;
 for(U row:d[a]){
  bool live=true;
  for(int p=left;p;p&=p-1){
   int r=__builtin_ctz(p),y=n[r];
   bool e=(row&bit(y))!=0;
   int common=2-e-pop(label[x]&label[y]);
   auto& v=next[r];v.clear();
   for(U s:d[r])if(bool(s&bit(x))==e&&size84(s&row)==common)v.push_back(s);
   if(v.empty()){live=false;break;}
  }
  if(live&&search(left,next))return true;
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
   positive[i].clear();
   for(int x=0;x<84;x++)if(pop(f[i]&label[x])==2){
    positive[i].push_back(x);cores|=bit(x);
   }
   int free=16383^(mate(f[i])|f[i]);assert(positive[i].size()==6);
   for(int j=0;j<3;j++){
    int x;cin>>x;assert(cin&&0<=x&&x<84&&(label[x]&free)==label[x]);
    free^=label[x];cores|=bit(x);n[3*i+j]=x;
   }
   assert(!free);
  }
  assert(size84(cores)==45);
  Domains d;bool ok=true;
  for(int r=14;r>=0;r--){make(r,d[r]);if(d[r].empty()){ok=false;break;}}
  if(ok&&search(32767,d)){cerr<<"OPEN "<<idx<<" "<<nodes<<endl;return 1;}
  peak=max(peak,nodes);total+=nodes;++count;
  if(count%250==0)cerr<<"checked "<<count<<" "<<total<<" "<<peak<<endl;
 }
 assert(cin.eof());
 cout<<"PASS "<<count<<" "<<total<<" "<<peak<<endl;
}

