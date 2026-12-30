#include <algorithm>
#include <array>
#include <cstdio>
#include <cassert>
#include <numeric>
#include <set>
#include <vector>
#include <cstdlib>
using namespace std;using L=unsigned long long;
constexpr int n=11;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int edge(L g,int i,int j){return i!=j&&(g>>pos(i,j)&1);}
int pop(L g){return __builtin_popcountll(g);}
struct Canon{int A[n]{};L best;void rec(vector<int>P){while(true){vector<int>Q;for(auto u:P){vector<pair<L,int>>S;for(int v=u;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);L z=0;for(int j:P)z=(z<<4)+pop(A[i]&j);S.emplace_back(z,b);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int m=k+1,t=S[k].second;while(m<(int)S.size()&&S[m].first==S[k].first)t|=S[m++].second;Q.push_back(t);k=m;}}if(Q.size()==P.size())break;P.swap(Q);}
 int r=-1;for(int i=0;i<(int)P.size();i++)if(pop(P[i])>1&&(r<0||pop(P[i])<pop(P[r])))r=i;
 if(r<0){L g=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(A[__builtin_ctz(P[i])]&P[j])g|=L(1)<<pos(i,j);best=min(best,g);return;}int old=P[r],used=0;for(int v=old;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);bool du=false;for(int x=used;x;x&=x-1){int t=x&-x;if(!((A[i]^A[__builtin_ctz(t)])&~(b|t))){du=true;break;}}if(du)continue;used|=b;auto Q=P;Q[r]=b;Q.insert(Q.begin()+r+1,old^b);rec(Q);}}
 L run(L g){for(int i=0;i<n;i++)A[i]=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if((g>>pos(i,j))&1){A[i]|=1<<j;A[j]|=1<<i;}best=(1ull<<55)-1;rec(vector<int>{(1<<n)-1});return best;}}can;


int main(int argc,char**av){assert(argc==4);FILE*f=fopen(av[1],"rb");assert(f);
 int lo=atoi(av[2]),hi=atoi(av[3]);assert(fseek(f,8ll*lo,SEEK_SET)==0);
 array<vector<L>,6> cuts;for(int i=0;i<2048;i++)if(pop(i)<=5){L g=0;for(int j=0;j<n;j++)for(int k=0;k<j;k++)if((i>>j^i>>k)&1)g|=1ull<<pos(k,j);cuts[pop(i)].push_back(g);}
 int req[6][56];for(int i=0;i<=5;i++)for(int m=0;m<=55;m++){int h=11-2*i;req[i][m]=99;for(int z=0;z<=m;z+=2){int e=77+4*h*h-7*m+14*z;bool ok=true;for(int t=-1;t<=2;t++){int q=h-9*t,v=e-44*t*h+198*t*t;ok&=v>=22*abs(q)&&(!(v&1))&&((v/2-11*q)%2==0)&&(!(!q&&v&&v<56))&&(abs(q)!=1||v>=42);}if(ok){req[i][m]=z;break;}}}
 set<L>S;long long stage[4]={};for(int id=lo;id<hi;id++){
 L g;assert(fread(&g,8,1,f)==1);int d=0;for(int i=0;i<9;i++){int s=0;for(int j=0;j<9;j++)s+=edge(g,i,j);d|=(s%2)<<i;}
 for(int t=0;t<512;t++){int v=d^t,tw=pop(t);if(v<t)continue;L b=g|(L(t)<<36)|(L(v+512*(tw&1))<<45);int m=pop(b);if(m%4!=1||m>33)continue;stage[0]++;bool ok=true;
  for(int i=0;i<=5&&ok;i++)for(L cut:cuts[i]){int h=11-2*i,z=pop(cut&b);if(z<req[i][m]){ok=false;break;}if(h==9){int e=77+4*h*h-7*m+14*z-44*h+198;if(e&&e<56){ok=false;break;}}}
  if(!ok)continue;stage[1]++;S.insert(can.run(b));}}
 fprintf(stderr,"%d %d parity%lld signs%lld uniq%zu\n",lo,hi,stage[0],stage[1],S.size());for(auto g:S)printf("%llu\n",g);}

