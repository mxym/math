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

const int ROOTS[16][16]={{33,35,37,39,40,42,44,46,49,51,53,55,56,58,60,62},{33,35,1381,1383,1512,1514,172,174,1073,1075,373,375,504,506,1212,1214},{33,163,869,999,872,1002,44,174,1521,1395,1717,1591,1720,1594,1532,1406},{33,163,1573,1703,1704,1578,172,46,497,371,2037,1911,1912,2042,380,510},{33,355,613,807,1128,1322,1580,1902,817,627,373,55,1912,1594,1340,1150},{33,355,1829,1639,424,234,1708,2030,1841,1651,53,375,1720,2042,444,254},{33,483,293,231,1832,1770,1580,2030,1777,1843,2037,1591,504,58,252,318},{33,483,1125,1447,744,810,1708,1902,753,819,1717,1911,56,506,1148,1470},{33,1059,613,1639,1832,810,1388,366,1073,51,1653,631,824,1850,380,1406},{33,1059,1829,807,744,1770,1516,494,49,1075,1845,823,760,1786,1532,510},{33,1187,293,1447,1128,234,1388,494,497,1395,245,1143,1464,314,1212,62},{33,1187,1125,231,424,1322,1516,366,1521,371,437,1335,1144,250,60,1214},{33,1379,37,1383,872,1578,876,1582,1841,627,1845,631,1144,314,1148,318},{33,1379,1381,39,1704,1002,1004,1710,817,1651,1653,823,1464,250,252,1470},{33,1507,869,1703,40,1514,876,1710,753,1843,437,1143,760,1850,444,1150},{33,1507,1573,999,1512,42,1004,1582,1777,819,245,1335,824,1786,1340,254}};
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
 for(int r=l;r<=h;r++){
 const int *S=ROOTS[r]; vector<pair<unsigned,int>> P;
 for(int x=0;x<V;x++)if(label[(x^S[0])&63]){
  unsigned m=0;for(int i=0;i<16;i++)if(!bad[x^S[i]])m|=1u<<i;P.emplace_back(m,x);
 }
 assert(P.size()==1536);
 for(int k=5;k<=6;k++){
  nodes=eligible=0;int large=0;
  long long scans=0; for(unsigned m=1;m<65536;m++)if(__builtin_popcount(m)==k){
   int X[6],cnt=0;for(int i=0;i<16;i++)if((m>>i)&1)X[cnt++]=S[i];
   array<bool,V> sig{};bool clean=true;
   for(int i=0;i<k&&clean;i++)for(int j=0;j<i;j++){auto x=X[i]^X[j];if(sig[x]||bad[x]){clean=false;break;}sig[x]=true;}
   if(!clean)continue;
   ++scans;vector<int> v;
   for(auto [h,x]:P)if((m&h)==m)v.push_back(x);
   for(int i=0;i<16;i++)if((m>>i)&1){
    int input=S[i]&63;
    for(int j=0;j<32;j++){
     int x=input+(j<<6);if(x==S[i])continue;
     bool ok=true;
     for(int a=0;a<16;a++)if((m>>a)&1)if(x==S[a]||bad[x^S[a]])ok=false;
     if(ok)v.push_back(x);
    }
   }
   large=max(large,(int)v.size());
   if((int)v.size()<need-k)continue;
   ++eligible;
   D.fill(false);Have.clear();
   for(int i=0;i<16;i++)if((m>>i)&1)Have.push_back(S[i]);
   for(int i=0;i<k;i++)for(int j=0;j<i;j++)D[Have[i]^Have[j]]=true;
   if(tail(v)){
    printf("TRUE_B19_SINGLE_SHEET_CARRIER k=%d mask=%u ",k,m);
    for(int x:Have)printf("%d,",x);printf("\n");fflush(stdout);return 0;
   }
  }
  printf("A48_L_SHEET_REPEAT_CARRIER_TERMINAL root=%d k=%d scans=%lld elig=%lld largest=%d nodes=%lld zero\n",r,k,scans,eligible,large,nodes);fflush(stdout);
 }
 }
 return 0;
}
