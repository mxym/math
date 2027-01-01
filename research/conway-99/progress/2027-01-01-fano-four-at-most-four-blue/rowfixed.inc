using namespace std;
using U=__uint128_t;
constexpr U bit(int i){return U(1)<<i;}
int size84(U x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
int pop(int a){return __builtin_popcount(a);}
int mate(int a){return ((a&0x1555)<<1)|((a&0x2aaa)>>1);}
int label[84],id[14][14],f[4],n[12];
vector<int> positive[4];
U cores,home[4],shared;
long long nodes,total,peak;
using Domains=array<vector<U>,12>;

// Pending multiplicities are 0, 1 or 2 for each tip.
// At the first tip of positive demand, take the required other endpoints
// from the admissible exterior labels, choosing each subset exactly once.
int allowed[14];U negbit[4];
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
vector<Piece> choices[4];
void extend(int lev,int one,int two,U row,vector<U>&out){
 if(lev==4){finish(one,two,row,out);return;}
 for(auto t:choices[lev]){
  if((t.odd&~(one|two))||(t.twice&~two))continue;
  extend(lev+1,one^t.odd,two&~(t.odd|t.twice),row|t.row,out);
 }
}
U rowlo,rowhi;int rowfl;
void make(int r,vector<U>&out){
 U force=rowlo&~cores;if(force&~rowhi)return;
 for(U u=force;u;u&=u-1){int i=(uint64_t)u?__builtin_ctzll((uint64_t)u):64+__builtin_ctzll((uint64_t)(u>>64));if(label[i]&f[r/3])return;}
 int i=r/3,u=n[r],avoid=f[i];
 for(int a=0;a<14;a++)allowed[a]=0;
 for(int v=0;v<84;v++)if((bit(v)&rowhi)&&!(force&bit(v))&&!(cores&bit(v))&&!(label[v]&avoid)){
  int x=__builtin_ctz(label[v]),y=__builtin_ctz(label[v]&(label[v]-1));
  allowed[x]|=1<<y;allowed[y]|=1<<x;
 }
 for(auto &v:choices)v.clear();
 for(int j=0;j<4;j++)if(j!=i){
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
 array<vector<Piece>,4> init;
 for(int j=0;j<4;j++)init[j].swap(choices[j]);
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
  if(charge(o,t,(bits&~home[i])|force) && !(o&~(one|two)) && !(t&~two)){
   bool ok=true;
   for(int j=0;j<4;j++){
    choices[j].clear();
    for(Piece a:init[j]){
     if((a.row&~rowhi)||((rowlo&(home[j]|negbit[j]))&~a.row)||(j!=i&&bool((rowfl>>j)&1)!=(!a.row)))continue;
     if((a.row^bits)&home[j]&shared)continue;
     int s=0,d=0;
     if(charge(s,d,a.row&~(shared|home[i])))choices[j].push_back({s,d,a.row});
    }
    if(choices[j].empty()){ok=false;break;}
   }
   if(ok){
    sort(choices,choices+4,[](const auto& x,const auto& y){return x.size()<y.size();});
    extend(0,one^o,two&~(o|t),bits|force,out);
   }
  }
  if(!bits)break;
 }
 // Bits above the physical 84 positions give blind memberships.
 for(U& s:out)for(int j=0;j<4;j++)if(j!=i&&!(s&home[j]))s|=bit(84+j);
}

int lim=50000000;
int nwant[4];
U saved[12];
int N;
bool okpair(int a,int b,U row,U s){
 bool e=(row&bit(n[b]))!=0;
 if(bool(s&bit(n[a]))!=e)return false;
 U z=s&row;
 if((z>>84)&&(e||a/3==b/3))return false;
 if(size84(z&(bit(84)-1))!=2-e-pop(label[n[a]]&label[n[b]]))return false;
 return true;
}

U distant[4],masks[4][4],Far[4][4];
int shifted[16];
// For each other j seeing u as blind, its unique blind positive of i
// must be among the two positives missed by u; this fixes the positive.
U mono[4][4];
inline U posmiss(U row,int i,int j){return Far[i][j]&~row;}
inline bool missok(int i,int j,U row,U s){
  if(i==j)return true;
  int x=row>>84,y=s>>84;
  if((x>>j&1)&&((s&posmiss(row,i,j))!=0))return false;
  if((y>>i&1)&&((row&posmiss(s,j,i))!=0))return false;
  for(int l=x&y;l;l&=l-1){
   int k=__builtin_ctz(l);
   if((s&posmiss(row,i,k))||(row&posmiss(s,j,k)))return false;
  }
  return true;
}
void init(Domains&d){
 for(int i=0;i<4;i++){
   U dis=0;
   for(int t=0;t<84;t++)if(!(label[t]&f[i]))dis|=bit(t);
   distant[i]=dis&~negbit[i];
 }
 for(int i=0;i<4;i++){
  for(int j=0;j<4;j++)Far[i][j]=home[i]&distant[j];
  for(int a=3*i;a<3*i+3;a++){
    auto& v=d[a]; auto end=remove_if(v.begin(),v.end(),[&](U z){
      int b=z>>84;
      for(int j=0;j<4;j++)if(b>>j&1){
        U y=posmiss(z,i,j);
        if(size84(y)!=1)return true;
      }
      return false;
    });
    v.erase(end,v.end());
  }
 }
}

using Word=uint64_t;
struct Active{int cnt;vector<Word> masks;vector<int> idx;void clear(){cnt=0;idx.clear();}};
using Grid=array<Active,12>;
Grid levels[13];
using Row=vector<Word>;
struct Table{array<Row,16> exact;array<Row,4> flags;};
array<Table,12> keyed;
struct Arc{vector<Word> rows;};
array<vector<array<Arc,12>>,12> arcs;
int common[12][12];
inline bool compatible(int a,int b,U row,U z){
 int e=!!(row&bit(n[b]));
 U y=z&row;
 if(!!(z&bit(n[a]))!=e)return false;
 if(y>>84&&(e||a/3==b/3))return false;
 U two=y&(bit(84)-1);int zc=size84(two);if(zc+e!=common[a][b])return false;
 // A shared pair of remote neighbours has already spent both codegrees
 // on the two current rows. They cannot ALSO see a common physical tip.
 if(zc==2){
    int z=(uint64_t)two?__builtin_ctzll((uint64_t)two):64+__builtin_ctzll((uint64_t)(two>>64));
    U w=two&(two-1);int t=(uint64_t)w?__builtin_ctzll((uint64_t)w):64+__builtin_ctzll((uint64_t)(w>>64));
    if(label[z]&label[t])return false;
 }
 return missok(a/3,b/3,row,z);
}
int nwords[12];
void initialize(const Domains& d){
 for(int a=0;a<12;a++){
  for(int j=0;j<12;j++)common[a][j]=2-pop(label[n[a]]&label[n[j]]);
  int n=d[a].size(),W=(n+63)>>6;
  nwords[a]=W;
  arcs[a].clear();arcs[a].resize(n);
  for(auto& z:levels){
    auto& r=z[a];r.clear();r.masks.resize(W);r.idx.reserve(W);
  }
  auto& k=keyed[a];for(auto& z:k.exact)z.assign(W,0);for(auto&z:k.flags)z.assign(W,0);
  auto& r=levels[12][a];r.cnt=n;
  for(int i=0;i<W;i++){
   r.idx.push_back(i);r.masks[i]=~Word(0);
  }
  if(n%64)r.masks[W-1]=(Word(1)<<(n%64))-1;
  for(int i=0;i<n;i++){
   int f=d[a][i]>>84;
   k.exact[f][i>>6]|=Word(1)<<(i%64);
   for(int j=0;j<4;j++)if((f>>j)&1)k.flags[j][i>>6]|=Word(1)<<(i%64);
  }
 }
}
#include "flagprobe.inc"
#include "commonledger.inc"
#include "arcs-reduce.inc"
vector<int> opt84[84];
U obsrows[12];
struct ColRules{
 U must{},can{};
 bool valid{};
};
ColRules admiss(int a,int known){
  U need=0,may=0;
  for(int v=0;v<84;v++){if(opt84[v].empty()){may|=bit(v);continue;}
   int seen=0;for(int prev=known;prev;prev&=prev-1){int k=__builtin_ctz(prev);if(obsrows[k]&bit(v))seen|=1<<k;}
   int ok=0;
   for(int m:opt84[v])if((m&known)==seen){
    ok|=1<<((m>>a)&1);if(ok==3)break;
   }
   if(!ok)return {0,0,false};
   if(ok==2)need|=bit(v);if(ok&2)may|=bit(v);
  }
  return {need,may,true};
}
bool search(int left,const Domains&d,int *pending){
 if(++nodes>lim)return true;
 if(!left)return true;
 int p=pop(left);
 auto& curr=levels[p];if(!flag_reduce(left,curr,pending)||!short_arcs(left,curr,d,pending))return false;
 int seq[12],k=0;
 for(int t=left;t;t&=t-1){
   int v=__builtin_ctz(t),i=k++;
   while(i&&curr[seq[i-1]].cnt>=curr[v].cnt)seq[i]=seq[i-1],i--;
   seq[i]=v;
 }
 int a=seq[0];const bool check=(p<12);ColRules rules;if(check){rules=admiss(a,4095^left);if(!rules.valid)return false;}left^=1<<a;
 int i=a/3;
 Grid& next=levels[p-1];
 int st[4];copy(pending,pending+4,st);
 auto& A=curr[a];
 int remain[4];
 for(int j=0;j<4;j++)remain[j]=pop(left&(7<<(3*j)));
 for(int group:A.idx)for(Word bits=A.masks[group];bits;bits&=bits-1){
  int ia=group*64+__builtin_ctzll(bits);
  U row=d[a][ia];if(check&&((row&rules.must)!=rules.must || (row&(bit(84)-1)&~rules.can)))continue;obsrows[a]=row;int flag=row>>84;
  if((flag&~pending[i])||(!remain[i]&&flag!=pending[i]))continue;
  if(!spend(p,a,left,row))continue;
  st[i]=pending[i]^flag;
  bool live=true;
  int avail[4]={};
  for(int t=1;t<p;t++){
   int b=seq[t],j=b/3;
   auto& src=curr[b];auto& dst=next[b];dst.clear();
   bool last=remain[j]==1;
   auto& table=arcs[a][ia][b].rows;
   if(table.empty()&&src.cnt*12>=int(d[b].size())){
     table.resize(nwords[b]);
     for(int q=0;q<int(d[b].size());q++)if(compatible(a,b,row,d[b][q]))table[q>>6]|=Word(1)<<(q%64);
   }
   for(int id:src.idx){
    Word w=src.masks[id];
    if(last)w&=keyed[b].exact[st[j]][id];
    if(!table.empty())w&=table[id];
    else{
     Word out=0;
     for(Word z=w;z;z&=z-1){
       int q=64*id+__builtin_ctzll(z);
       if(compatible(a,b,row,d[b][q]))out|=z&-z;
     }
     w=out;
    }
    if(w){
      dst.masks[id]=w;dst.idx.push_back(id);dst.cnt+=__builtin_popcountll(w);
      if(!last)for(int r=st[j]&~avail[j];r;r&=r-1){
       int h=__builtin_ctz(r);
       if(keyed[b].flags[h][id]&w)avail[j]|=1<<h;
      }
    }
   }
   if(dst.cnt==0){live=false;break;}
  }
  if(live){
    for(int j=0;j<4;j++)if(remain[j]>1 && (st[j]&~avail[j]))live=false;
    if(live&&search(left,d,st))return true;
  }
 }
 return false;
}

void initlabels(){
 int m=0;
 for(int a=0;a<14;a++)for(int b=a+1;b<14;b++)if((a^1)!=b){
  label[m]=(1<<a)|(1<<b);id[a][b]=id[b][a]=m++;
 }
 assert(m==84);

}
Domains base;
void prepare(int *F,int*NN){
  nodes=0;cores=0;
  for(int i=0;i<4;i++){f[i]=F[i];
   positive[i].clear();home[i]=0;
   for(int x=0;x<84;x++)if(pop(f[i]&label[x])==2){
    positive[i].push_back(x);cores|=bit(x);home[i]|=bit(x);
   }
   for(int j=3*i;j<3*i+3;j++){n[j]=NN[j];cores|=bit(n[j]);}
  }
  shared=0;for(int x=0;x<4;x++)for(int y=0;y<x;y++)shared|=home[x]&home[y];
  assert(size84(shared)<=4 && size84(cores)==36-size84(shared));
  Domains d;

  for(int i=0;i<4;i++){
    nwant[i]=0;negbit[i]=0;
    for(int j=0;j<4;j++)if(j!=i&&(f[i]&f[j]))nwant[i]|=1<<j;
    for(int j=0;j<3;j++)negbit[i]|=bit(n[3*i+j]);
  }
  init(d);
}
bool complete(int *D,int *W,const int*mb,const int*ub){
 Domains d;for(int r=0;r<12;r++){
  U lo=0,hi=0;for(int j=0;j<12;j++)if(D[r]>>j&1)lo|=bit(n[j]);hi=lo;
  for(int v=0;v<84;v++){if(mb[v]>>r&1)lo|=bit(v);if(ub[v]>>r&1)hi|=bit(v);}
  rowlo=lo;rowhi=hi;rowfl=W[r];make(r,d[r]);
  auto&v=d[r];v.erase(remove_if(v.begin(),v.end(),[&](U z){
     U mask=z&(bit(84)-1);return (mask&lo)!=lo||(mask&~hi)||(z>>84)!=W[r];}),v.end());
  if(d[r].empty())return false;
 }
 init(d);for(auto&v:d)if(v.empty())return false;nodes=0;initialize(d);resetcounts();return search(4095,d,nwant);
}
