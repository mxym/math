#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
#include <utility>
#include <fstream>
using namespace std;
using VI=vector<int>;
using I64=long long;
constexpr int V=30, NR=1+30+435+2*(2+30);
constexpr int b(int i){return 1<<i;}
int pc(int x){return __builtin_popcount((unsigned)x);}
int first(int x){return __builtin_ctz((unsigned)x);}
const int core[2]={b(16)-1,7+(b(29)-b(16))};
const int pos[2]={b(9)-1-4,3+(b(22)-b(16))};
int pairrow[V][V],last;
VI words(const int s){
 VI ans;for(int w=core[s];;w=(w-1)&core[s]){if(pc(w&pos[s])<=2&&pc(w&pos[s])*2==pc(w))ans.push_back(w);if(!w)break;}return ans;
}
int main(int argc,char**argv){
 if(argc!=3) return 2;
 ifstream is(argv[1]),prices(argv[2]);assert(is&&prices);
 last=31;for(int i=0;i<V;i++)for(int j=i+1;j<V;j++)pairrow[i][j]=pairrow[j][i]=last++;
 const auto f=words(0),g=words(1);VI W;for(int p:f)for(int q:g)if(((p^q)&7)==0){int u=p|q;if((u&3)!=3){W.push_back(u);if(!(u&3))W.push_back(u|b(29));}}int A[V],price[NR];I64 nboards=0,nt=0,margin=1LL<<58;
 while(is>>A[0]){for(int j=1;j<V;j++)assert(is>>A[j]);for(int&v:price)assert(prices>>v);nboards++;
 int dead[V]={},HC[2]{},ZC[2]{}; VI zcomp[2];int rhs[NR]={69};
 for(int i=0;i<V;i++){rhs[1+i]=14-pc(A[i]);assert(rhs[1+i]>=0);for(int j=i+1;j<V;j++){int x=2-bool(A[i]&b(j))-pc(A[i]&A[j]);assert(x>=0);rhs[pairrow[i][j]]=x;if(!x){dead[i]|=b(j);dead[j]|=b(i);}}}
 for(int s=0;s<2;s++){
  int R=last+32*s;for(int i=0;i<V;i++)if(!(core[s]&b(i))){int h=pc(A[i]&pos[s]);assert(h==pc(A[i]&(core[s]^pos[s])));if(h==2)HC[s]|=b(i);if(!h)ZC[s]|=b(i);}
  rhs[R]=8-pc(HC[s]);rhs[R+1]=11-pc(ZC[s]);for(int i=0;i<V;i++)rhs[R+2+i]=3*((core[s]&b(i))?0:pc(A[i]&pos[s]))-2-pc(A[i]&ZC[s])+pc(A[i]&HC[s]);
  int z=ZC[s];while(z){int q=z&-z,comp=0;while(q){int j=first(q);q&=q-1;comp|=b(j);q|=(A[j]&z&~comp);}z^=comp;if(pc(comp)>=2)zcomp[s].push_back(comp);}
 }
 I64 tgt=0;for(int i=0;i<NR;i++)tgt+=(I64)price[i]*rhs[i];if(tgt>=0){cerr<<"nonstrict target "<<nboards<<' '<<tgt<<endl;return 1;}margin=min(margin,-tgt);
 for(int w:W){
  bool ok=true;for(int q=w;q;q&=q-1)if(w&dead[first(q)]){ok=false;break;}if(!ok)continue;
  for(int j=0;j<V;j++)if(pc(w&A[j])+bool(w&b(j))>2){ok=false;break;}if(!ok)continue;
  int h[2];for(int s=0;s<2;s++){h[s]=pc(w&pos[s]);if(h[s]==2&&(w&HC[s])){ok=false;break;}if(!h[s])for(int c:zcomp[s])if(pc(w&c)>=2)ok=false;}if(!ok)continue;
  I64 score=price[0];for(int q=w;q;q&=q-1){int i=first(q);score+=price[1+i];for(int t=q&(q-1);t;t&=t-1)score+=price[pairrow[i][first(t)]];}
  for(int s=0;s<2;s++)if(h[s]!=1){int R=last+32*s,t=h[s]==0?1:-1;score+=price[R+(h[s]==0)];for(int q=w;q;q&=q-1)score+=t*price[R+2+first(q)];}
  if(score<0){cerr<<"negative column "<<nboards<<' '<<w<<' '<<score<<endl;return 1;}nt++;
 }
 }
 int end;assert(!(prices>>end));cout<<nboards<<" boards, "<<nt<<" true-superset columns, least strict certificate margin "<<margin<<"\n";
}
