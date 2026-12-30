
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

U scope(int w){U g=0;for(int i=0;i<N;i++)if(w>>i&1)for(int j=0;j<i;j++)if(w>>j&1)g|=U(1)<<pos(i,j);return g;}

vector<L> big(int n){
 // Orbit of each unlabelled pattern under consecutive label swaps. No assumed graph symmetry.
 assert(n==10);vector<L>v{207552266244ull,3320211046400ull};unordered_set<L>S(v.begin(),v.end());L left[10]{},right[10]{},a[10][10]{};for(int k=0;k+1<n;k++)for(int i=0;i<n;i++)if(i!=k&&i!=k+1)a[k][i]=(1ull<<pos(i,k))|(1ull<<pos(i,k+1));
 for(size_t j=0;j<v.size();j++){L g=v[j];for(int k=0;k+1<n;k++){L h=g;for(int i=0;i<n;i++)if(__builtin_parityll(g&a[k][i]))h^=a[k][i];if(S.insert(h).second)v.push_back(h);}}
 fprintf(stderr,"lift%d %zu\n",n,v.size());return v;}
Set table(int w){Set T;vector<int>a;for(int i=0;i<N;i++)if(w>>i&1)a.push_back(i);int n=a.size();if(n==10){static map<int,vector<L>>Y;if(!Y.count(n))Y[n]=big(n);U b[45];for(int i=0;i<n;i++)for(int j=0;j<i;j++)b[pos(i,j)]=U(1)<<pos(a[i],a[j]);for(L g:Y[n]){U x=0;for(;g;g&=g-1)x|=b[__builtin_ctzll(g)];T.insert(x);}return T;}vector<unsigned>src;if(n==6)src={0};else src={0,6402816,31965120,33150580};do{for(auto h:src){U g=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(n==6?i/3==j/3:h>>pos(i,j)&1)g|=U(1)<<pos(a[i],a[j]);T.insert(g);}}while(next_permutation(a.begin(),a.end()));return T;}
void print(U g){printf("%llu %llu\n",(L)(g>>64),(L)g);}

#include <numeric>
int rankgen(U g,int n){I T[16][16];for(int i=0;i<n;i++)for(int j=0;j<n;j++)T[i][j]=i==j?22:(g>>pos(i,j)&1)?-5:4;
 I prev=1;for(int i=0;i<n;i++){int j=i;for(int k=i;k<n;k++)if(T[k][k]<0)return -1;while(j<n&&!T[j][j])j++;if(j==n){for(int k=i;k<n;k++)for(int l=i;l<n;l++)if(T[k][l])return -1;return i;}if(j!=i){for(int k=0;k<n;k++)swap(T[i][k],T[j][k]);for(int k=0;k<n;k++)swap(T[k][i],T[k][j]);}I p=T[i][i];for(int k=i+1;k<n;k++)for(int l=i+1;l<n;l++){I q=T[k][l]*p-T[k][i]*T[i][l];assert(q%prev==0);T[k][l]=q/prev;}prev=p;}return n;}
int main(int ac,char**av){assert(ac==4);int p=atoi(av[1]),a=atoi(av[2]),b=atoi(av[3]),n=p+a+b,z=16-n;assert(n<=13&&p&&a&&b);int Z=(1<<z)-1,P=((1<<p)-1)<<z,A=((1<<a)-1)<<(z+p),B=((1<<b)-1)<<(z+p+a);col={Z,P,A,B};
 vector<int>word{P|A,P|B,A|B};sort(word.begin(),word.end(),[](int i,int j){return pop(i)<pop(j)||(pop(i)==pop(j)&&i<j);});U kn=0;Set Q{0};
 for(int w:word){U sc=scope(w),same=kn&sc;auto K=table(w);unordered_map<U,vector<U>,Hash>m;for(U g:K)m[g&same].push_back(g);Set T;long long raw=0;for(U h:Q){auto i=m.find(h&same);if(i==m.end())continue;for(U g:i->second){U t=g|h;bool ok=true;for(int v:word){U prior=scope(v);if(prior&~(kn|sc))continue;for(int j=z;j<N&&ok;j++){U d=0;for(int m=v&~(1<<j);m;m&=m-1)d|=U(1)<<pos(j,__builtin_ctz(m));if(!(d&~(kn|sc))&&(pop(t&d)&1))ok=false;}if(!ok)break;}if(!ok)continue;raw++;T.insert(can.run(t));}}kn|=sc;Q.swap(T);fprintf(stderr,"word%d raw%lld separate%zu\n",pop(w),raw,Q.size());}
 vector<U>v;int minr=13,maxr=0;for(U g:Q){U h=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(g>>pos(i+z,j+z)&1)h|=U(1)<<pos(i,j);int r=rankgen(h,n);if(r>=0){minr=min(minr,r);maxr=max(maxr,r);v.push_back(h);}}sort(v.begin(),v.end());for(U g:v)print(g);fprintf(stderr,"final %zu PSD %zu rank%d..%d\n",Q.size(),v.size(),minr,maxr);}

