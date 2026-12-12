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
extern "C" int run(int l,int h,int target){
 need=target;
 for(int i=0;i<48;i++)for(int j=0;j<i;j++){assert(!bad[A[i]^A[j]]);bad[A[i]^A[j]]=true;}
 for(int x=0;x<64;x++){int a=x;for(int t:C)a=min(a,x^((t^C[0])&63));label[x]=a;}
 vector<pair<unsigned,int>> P;
 for(int x=0;x<V;x++)if(label[(x^C[0])&63]){
  unsigned m=0;for(int i=0;i<16;i++)if(!bad[x^C[i]])m|=1u<<i;P.emplace_back(m,x);
 }
 assert(P.size()==1536);
 for(int k=l;k<=h;k++){
  nodes=eligible=0;int large=0;
  for(unsigned m=1;m<65536;m++)if(__builtin_popcount(m)==k){
   vector<int> v;
   for(auto [h,x]:P)if((m&h)==m)v.push_back(x);
   for(int i=0;i<16;i++)if((m>>i)&1){
    int input=C[i]&63;
    for(int j=0;j<32;j++){
     int x=input+(j<<6);if(x==C[i])continue;
     bool ok=true;
     for(int a=0;a<16;a++)if((m>>a)&1)if(x==C[a]||bad[x^C[a]])ok=false;
     if(ok)v.push_back(x);
    }
   }
   large=max(large,(int)v.size());
   if((int)v.size()<need-k)continue;
   ++eligible;
   D.fill(false);Have.clear();
   for(int i=0;i<16;i++)if((m>>i)&1)Have.push_back(C[i]);
   for(int i=0;i<k;i++)for(int j=0;j<i;j++)D[Have[i]^Have[j]]=true;
   if(tail(v)){
    printf("TRUE_B19_SINGLE_SHEET_CARRIER k=%d mask=%u ",k,m);
    for(int x:Have)printf("%d,",x);printf("\n");fflush(stdout);return 0;
   }
  }
  printf("A48_S_SHEET_REPEAT_CARRIER_TERMINAL k=%d elig=%lld largest=%d nodes=%lld zero\n",k,eligible,large,nodes);fflush(stdout);
 }
 return 0;
}
