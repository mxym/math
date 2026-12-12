#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
constexpr int V=2048, F=16;
const int A[48]={0,65,514,963,644,1989,1478,263,1672,1609,202,395,588,1933,334,1295,912,1169,1426,787,1556,1045,1366,1751,152,1817,730,1243,860,477,1118,1887,32,1122,804,550,169,299,237,1071,1712,1778,692,1974,1273,379,957,895};
const int C[16]={97,1443,1637,1767,104,106,1324,110,433,115,181,1079,888,1914,316,126};
array<bool,V> bad;
array<array<uint16_t,F>,V> E;
array<int,64> label;

vector<int> Have;array<bool,V> D;
long long nodes,eligible;
int need;
bool tail(const vector<int>&pool){
 ++nodes;
 int k=need-(int)Have.size();if(k<=0)return true;
 vector<int> d;
 for(int i=0;i+k<=(int)pool.size();i++){
  int x=pool[i];d.clear();bool ok=true;
  for(int y:Have){int z=x^y;if(bad[z]||D[z]){ok=false;break;}d.push_back(z);}
  if(!ok)continue;
  for(int z:d)D[z]=true;
  Have.push_back(x);
  vector<int> nxt;
  for(int j=i+1;j<(int)pool.size();j++){
   int y=pool[j];if(bad[x^y]||D[x^y])continue;
   if(none_of(Have.begin(),Have.end(),[&](int a){return bad[a^y]||D[a^y];}))nxt.push_back(y);
  }
  if(tail(nxt))return true;
  Have.pop_back();for(int z:d)D[z]=false;
 }
 return false;
}

array<uint32_t,64> allowed,lin;
vector<int> R;
array<vector<int>,V> cacheP;
array<bool,V> fresh;
vector<int> pts,base,poss;
long long supports,baseFrames,goodFrames,heads,enough,tailNodes0;
int mode,top=0;
int nn;
uint32_t move(uint32_t m,int t){uint32_t p=0;for(;m;m&=m-1)p|=1u<<(__builtin_ctz(m)^t);return p;}
void external(const vector<int>&pool){
 ++heads;top=max(top,(int)pool.size());
 if((int)pool.size()<need-(int)Have.size())return;
 ++enough;
 if(tail(pool)){
  printf("A48_B19_SMALL_SUPPORT k=%d target=%d points=",mode,need);
  for(int x:Have)printf("%d,",x);printf("\n");fflush(stdout);
  assert(false && "FOUND WITNESS");
 }
}
void fill(const vector<int>& pool, const vector<int>& opts,int i){
 if((int)Have.size()>=5)external(pool);
 if((int)Have.size()+(int)opts.size()-i<5)return;
 vector<int>d;
 for(;i<int(opts.size());i++){
  int x=opts[i];d.clear();bool ok=true;
  for(int y:Have){int z=x^y;if(D[z]||bad[z]||!z){ok=false;break;}d.push_back(z);}
  if(!ok)continue;
  for(int z:d)D[z]=true;
  Have.push_back(x);
  vector<int> np;
  for(int y:pool)if(!bad[x^y])np.push_back(y);
  fill(np,opts,i+1);
  Have.pop_back();
  for(int z:d)D[z]=false;
 }
}
void rootsdone(){
 ++baseFrames;
 D.fill(false);Have=base;
 for(int i=0;i<mode;i++)for(int j=0;j<i;j++){
  int z=Have[i]^Have[j];if(D[z]||bad[z]||!z)return;D[z]=true;
 }
 vector<int> opts;
 for(int i=0;i<mode;i++){
  int y=base[i]>>6,x=base[i]&63;
  uint32_t S=0xffffffffu;
  for(int j=0;j<mode;j++)if(i!=j)S&=lin[x^(base[j]&63)];
  S=move(S,y);
  for(;S;S&=S-1){int t=__builtin_ctz(S);
   if(t>y)opts.push_back(x+(t<<6));
  }
 }
 if((int)opts.size()+mode<5)return;
 ++goodFrames;
 vector<int> pool;
 for(int x:cacheP[0])if(all_of(Have.begin()+1,Have.end(),[&](int p){return !bad[x^p];}))pool.push_back(x);
 if((int)pool.size()<need-(int)opts.size()-mode)return;
 fill(pool,opts,0);
}
void roots(int i){
 if(i==mode){rootsdone();return;}
 uint32_t p=0xffffffffu;
 int x=pts[i];
 for(int j=0;j<i;j++){
  int y=base[j]>>6,z=base[j]&63;
  p&=move(allowed[x^z],y);
 }
 for(;p;p&=p-1){
  int z=__builtin_ctz(p);base[i]=x|(z<<6);roots(i+1);
 }
}
void inputs(int i,int begin){
 if(i==mode){++supports;roots(1);return;}
 for(int j=begin;j<int(R.size());j++){pts[i]=R[j];inputs(i+1,j+1);}
}
extern "C" int run(int l,int h,int target){
 need=target;
 for(int i=0;i<48;i++)for(int j=0;j<i;j++){assert(!bad[A[i]^A[j]]);bad[A[i]^A[j]]=true;}
 for(int x=0;x<64;x++){int a=x;for(int t:C)a=min(a,x^((t^C[0])&63));label[x]=a;if(!a)R.push_back(x);}
 assert(R.size()==16&&R[0]==0);
 for(int t=1;t<64;t++){
  uint32_t v=0;for(int i=0;i<32;i++)if(!bad[t|(i<<6)])v|=1u<<i;
  allowed[t]=v;lin[t]=move(v,__builtin_ctz(v));
  assert(__builtin_popcount(v)==(label[t]?16:8));
 }
 for(int x=0;x<V;x++)if(!label[x&63]){
  for(int y=0;y<V;y++)if(label[y&63]&&!bad[x^y])cacheP[x].push_back(y);
 }
 for(mode=l;mode<=h;mode++){
  assert(mode>=2&&mode<=4);
  nodes=supports=baseFrames=goodFrames=heads=enough=0;top=0;
  pts.assign(mode,0);base.assign(mode,0);
  inputs(1,1);
  printf("A48_SMALL_SUPPORT_TERMINAL k=%d supports=%lld frames=%lld good_frames=%lld heads=%lld enough=%lld peak=%d nodes=%lld zero\n",mode,supports,baseFrames,goodFrames,heads,enough,top,nodes);
  fflush(stdout);
 }
 return 0;
}
