
#include <array>
#include <vector>
#include <algorithm>
#include <unordered_set>
#include <unordered_map>
#include <cstdio>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <string>
#include <map>
using namespace std; using U=__uint128_t;using I=__int128_t;static const int N=16;using L=unsigned long long;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int pop(U a){return __builtin_popcountll((L)a)+__builtin_popcountll((L)(a>>64));}
struct Hash{size_t operator()(U x)const{return (L)x^((L)(x>>64)*0x9e3779b97f4a7c15ull);}};
using Set=unordered_set<U,Hash>;int c[N];vector<int>col,word;U all=(U(1)<<120)-1;
struct Canon{int A[N]{};U best;void rec(vector<int>P){while(true){vector<int>Q;for(auto u:P){vector<pair<L,int>>S;for(int v=u;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);L z=0;for(int j:P)z=(z<<4)+pop(A[i]&j);S.emplace_back(z,b);}sort(S.begin(),S.end());for(int k=0;k<(int)S.size();){int m=k+1,t=S[k].second;while(m<(int)S.size()&&S[m].first==S[k].first)t|=S[m++].second;Q.push_back(t);k=m;}}if(Q.size()==P.size())break;P.swap(Q);}
 int r=-1;for(int i=0;i<(int)P.size();i++)if(pop(P[i])>1&&(r<0||pop(P[i])<pop(P[r])))r=i;
 if(r<0){U g=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if(A[__builtin_ctz(P[i])]&P[j])g|=U(1)<<pos(i,j);best=min(best,g);return;}int old=P[r],used=0;for(int v=old;v;v&=v-1){int b=v&-v,i=__builtin_ctz(b);bool du=false;for(int x=used;x;x&=x-1){int t=x&-x;if(!((A[i]^A[__builtin_ctz(t)])&~(b|t))){du=true;break;}}if(du)continue;used|=b;auto Q=P;Q[r]=b;Q.insert(Q.begin()+r+1,old^b);rec(Q);}}
 U run(U g, bool uncolor=false){for(int i=0;i<N;i++)A[i]=0;for(int j=0;j<N;j++)for(int i=0;i<j;i++)if((g>>pos(i,j))&1){A[i]|=1<<j;A[j]|=1<<i;}best=all;rec(uncolor?vector<int>{(1<<N)-1}:col);return best;}}can;

void print(U g){printf("%llu %llu\n",(L)(g>>64),(L)g);}

#include <numeric>
int m[7],H8[8][8]{},rn[7],tw[7],pc[7][64],t8[8]={0,6,7,8,9,10,11,12};
long long lefts,good,tagged;Set seen;int rankmin=13,rankmax=0;
int rank13(U g){
 I T[13][13];for(int i=0;i<13;i++)for(int j=0;j<13;j++)T[i][j]=i==j?22:(g>>pos(i,j)&1)?-5:4;
 I prev=1;for(int i=0;i<13;i++){int j=i;for(int k=i;k<13;k++)if(T[k][k]<0)return -1;while(j<13&&!T[j][j])j++;if(j==13){for(int k=i;k<13;k++)for(int l=i;l<13;l++)if(T[k][l])return -1;return i;}if(j!=i){for(int k=0;k<13;k++)swap(T[i][k],T[j][k]);for(int k=0;k<13;k++)swap(T[k][i],T[k][j]);}I p=T[i][i];for(int k=i+1;k<13;k++)for(int l=i+1;l<13;l++){I q=T[k][l]*p-T[k][i]*T[i][l];assert(q%prev==0);T[k][l]=q/prev;}prev=p;}return 13;}
vector<array<int,64>> pm;
U seed;
void go(int i,int par,int autos){if(i==7){assert(!par);lefts++;U g=seed;for(int j=0;j<7;j++)for(int t=0;t<6;t++)if(m[j]>>t&1)g|=U(1)<<pos(j+6,t);int r=rank13(g);if(r<0)return;assert(r<=12);rankmin=min(rankmin,r);rankmax=max(rankmax,r);good++;U ext=0;for(int z=0;z<13;z++)for(int j=0;j<z;j++)if(g>>pos(j,z)&1)ext|=U(1)<<pos(j+3,z+3);U c=can.run(ext);if(seen.insert(c).second){U h=0;for(int j=0;j<13;j++)for(int k=0;k<j;k++)if(c>>pos(k+3,j+3)&1)h|=U(1)<<pos(k,j);print(h);}return;}
for(int z=0;z<rn[i];z++){int x=pc[i][z];if(i==6&&x!=par)continue;if(tw[i]>=0&&x<m[tw[i]])continue;
int na=autos;bool ok=true;for(int j=autos;j;j&=j-1){int k=__builtin_ctz(j),y=pm[k][x];if(y<x){ok=false;break;}if(y>x)na&=~(1<<k);}if(!ok)continue;m[i]=x;go(i+1,par^x,na);}}
int main(){col={7,8,31<<4,127<<9};int p[]={0,1,2,3,4,5};do{if(p[0]||max(p[1],p[2])>=3)continue;array<int,64> z{};for(int a=0;a<64;a++)for(int i=0;i<6;i++)if(a>>i&1)z[a]|=1<<p[i];pm.push_back(z);}while(next_permutation(p,p+6));assert(pm.size()==12);
for(L w:{0u,6402816u,31965120u,33150580u}){lefts=good=0;seed=0;for(int i=0;i<6;i++)for(int j=0;j<i;j++)if(i/3==j/3)seed|=U(1)<<pos(i,j);for(int i=0;i<8;i++)for(int j=0;j<i;j++){H8[i][j]=H8[j][i]=w>>pos(j,i)&1;if(H8[i][j])seed|=U(1)<<pos(t8[i],t8[j]);}for(int i=0;i<7;i++){rn[i]=0;tw[i]=-1;for(int k=0;k<i;k++){bool same=true;for(int j=0;j<8;j++)if(j!=i+1&&j!=k+1&&H8[i+1][j]!=H8[k+1][j])same=false;if(same)tw[i]=k;}for(int a=0;a<64;a++)if(pop(a&7)==pop(a>>3)&&((a&1)==H8[0][i+1]))pc[i][rn[i]++]=a;}go(0,6,(1<<12)-1);fprintf(stderr,"G%llu complete%lld psd%lld cumulative%zu rank%d..%d\n",w,lefts,good,seen.size(),rankmin,rankmax);} }

