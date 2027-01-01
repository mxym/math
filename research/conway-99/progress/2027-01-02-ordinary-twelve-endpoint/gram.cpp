#include <algorithm>
#include <set>
#include <string>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;using U=uint64_t;
struct V{array<int,3>v;int s,a,b,c,cl,id;};struct D{U w[32]{};};
int mod(int x){return (x%7+7)%7;}int N,X[16],M[16],anchor[3],as[16],cl[16],arg,remtest;long long calls,leaf,sol;
vector<V>vs;vector<int>ids[8];int words[8];D full[8];vector<array<array<D,8>,2>> C;
int prod(const V&x,const V&y){int z=3*x.s*y.s+x.a*y.b+x.b*y.a+x.c*y.c;for(int i=0;i<3;i++)z+=3*x.v[i]*y.v[i];return mod(z);}
void init(){
 for(int x:{0,1,2,4})for(int y:{0,1,2,4})for(int z:{0,1,2,4})for(int a=0;a<7;a++)for(int b=0;b<7;b++)for(int c=0;c<7;c++){int s=x+y+z,k=(x==4)+2*(y==4)+4*(z==4),num=ids[k].size();V v{{x,y,z},s,a,b,c,k,int(vs.size())};
 if(prod(v,v)!=2)continue;assert(num<2048);full[k].w[num>>6]|=U(1)<<(num%64);ids[k].push_back(v.id);vs.push_back(v);}
 for(int k=0;k<8;k++)words[k]=(ids[k].size()+63)/64;
 C.resize(vs.size());for(auto&u:vs)for(int k=0;k<8;k++)for(int l=0;l<(int)ids[k].size();l++){int v=ids[k][l],p=prod(u,vs[v]);if(p==4||p<=2)C[u.id][p==4][k].w[l/64]|=U(1)<<(l%64);}
}
int actual(int i,int j){for(int k=0;k<3;k++)if(i==anchor[k]||j==anchor[k]){int l=i==anchor[k]?j:i;for(int k=0;k<3;k++)if(l==anchor[k])return 4;return vs[as[l]].v[k];}return prod(vs[as[i]],vs[as[j]]);}
set<string>grams;
bool finish(){leaf++;if(!remtest)return true;int U=0,r[16]{};for(int i=0;i<N;++i)for(int j=0;j<i;j++)if(!(M[i]>>j&1)){int c=2-actual(i,j);assert(0<=c&&c<=2);r[i]+=c;r[j]+=c;U+=c;}if(U<8*N-72)return false;for(int i=0;i<N;i++)if(r[i]>8||U-r[i]<8*(N-1)-72)return false;string s;for(int i=0;i<N;i++)for(int j=0;j<i;j++)s+=char('0'+actual(i,j));grams.insert(s);return false;}
bool dfs(int A,array<D,16>const&d,bool first){calls++;if(!A)return finish();int i=-1,best=2001;for(int r=A;r;r&=r-1){int j=__builtin_ctz(r),cnt=0;for(int k=0;k<words[cl[j]];k++)cnt+=__builtin_popcountll(d[j].w[k]);if(!cnt)return false;if(cnt<best){i=j;best=cnt;}}A^=1<<i;int g=cl[i];
 for(int k=0;k<words[g];k++)for(U z=d[i].w[k];z;z&=z-1){int h=ids[g][64*k+__builtin_ctzll(z)];auto&v=vs[h];
 if(first&&(v.c||!(v.a==1||(!v.a&&!v.b))))continue;
 as[i]=h;array<D,16>D2;for(int t=A;t;t&=t-1){int j=__builtin_ctz(t);for(int p=0;p<words[cl[j]];p++)D2[j].w[p]=d[j].w[p]&C[h][bool(M[i]>>j&1)][cl[j]].w[p];}if(dfs(A,D2,false))return true;
 }return false;
}
bool test(){int best=9999999,R=0;for(int u=0;u<(1<<N);u++)if(__builtin_popcount(u)==3){bool yes=true;int k=0;for(int i=0;i<N;i++)if(u>>i&1)yes&=!(u&~M[i]);else {int n=__builtin_popcount(u&~M[i]);k+=n==3?27:n==2?9:n==1?3:1;}if(yes&&k<best){best=k;R=u;}}assert(R);int z=0;for(int i=0;i<N;i++)if(R>>i&1)anchor[z++]=i;array<D,16>d;for(int i=0;i<N;i++){int g=0;for(int k=0;k<3;k++)g|=((M[i]>>anchor[k])&1)<<k;cl[i]=g;d[i]=full[g];}return dfs(((1<<N)-1)^R,d,true);}
int main(int argc,char**argv){N=atoi(argv[1]);remtest=argc>2?atoi(argv[2]):1;init();int n=0,good=0;while(scanf("%d",&X[0])==1){for(int i=1;i<N;i++)assert(scanf("%d",&X[i])==1);for(int i=0;i<N;i++){M[i]=0;for(int j=0;j<N;j++)if(X[i]&X[j])M[i]|=1<<j;}grams.clear();bool b=test();for(auto &s:grams)printf("%d %s\n",n,s.c_str());good+=b;n++;if(b){for(int i=0;i<N;i++)printf("%d ",X[i]);puts("");fflush(stdout);}}
 fprintf(stderr,"total %d feasible %d nodes %lld leaves %lld\n",n,good,calls,leaf);}
