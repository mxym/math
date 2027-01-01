#include <algorithm>
#include <set>
#include <string>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
struct V{int s,x,y,z,a,b,c,cls,idx;};
struct D{U f[32];};
struct Store{vector<V> rows;vector<array<array<D,16>,2>> C;D full[16]{};int len[16]{},words[16]{};vector<int>ids[16];};Store bank[2];
int mod(int a){return (a%7+7)%7;}
int N,X[18],M[18],anc[4],h[18],calls,idx;long long total=0;
void init(int nz){auto&B=bank[nz];
 for(int x:{0,1,2,4})for(int y:{0,1,2,4})for(int z:{0,1,2,4}){int s=x+y+z;
 for(int b=0;b<7;b++){int w=mod(6*s+nz*b);if(w==3||w>4)continue;
 int m=(x==4)+2*(y==4)+4*(z==4)+8*(w==4);
 for(int a=0;a<7;a++)for(int c=0;c<7;c++)if(mod(3*(x*x+y*y+z*z+s*s)+2*a*b+c*c)==2){
 int i=B.len[m]++;assert(i<2048);B.full[m].f[i/64]|=U(1)<<(i%64);
 B.ids[m].push_back(B.rows.size());B.rows.push_back({s,x,y,z,a,b,c,m,i});
 }}}
 for(int g=0;g<16;g++)B.words[g]=(B.len[g]+63)/64;B.C.resize(B.rows.size());
 for(int i=0;i<(int)B.rows.size();i++){auto&x=B.rows[i];for(auto&y:B.rows){
 int z=mod(3*(x.x*y.x+x.y*y.y+x.z*y.z+x.s*y.s)+x.a*y.b+x.b*y.a+x.c*y.c);
 if(z<=2||z==4)B.C[i][z==4][y.cls].f[y.idx/64]|=U(1)<<(y.idx%64);}}
}
int asg[18];int vv(int i,int j){
 int ak=-1,bk=-1;for(int k=0;k<4;k++){if(i==anc[k])ak=k;if(j==anc[k])bk=k;}if(ak>=0&&bk>=0)return 4;
 if(ak>=0||bk>=0){int k=ak>=0?ak:bk,which=ak>=0?j:i;auto&v=bank[idx].rows[asg[which]];return k==0?v.x:k==1?v.y:k==2?v.z:mod(6*v.s+idx*v.b);}
 auto&x=bank[idx].rows[asg[i]];auto&y=bank[idx].rows[asg[j]];return mod(3*(x.x*y.x+x.y*y.y+x.z*y.z+x.s*y.s)+x.a*y.b+x.b*y.a+x.c*y.c);
}
set<string> mats;
bool budget(){
 int U=0,dr[18]{};for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(!(M[i]>>j&1)){int c=2-vv(i,j);assert(c>=0&&c<=2);dr[i]+=c;dr[j]+=c;U+=c;}
 if(U<8*N-72)return false;for(int i=0;i<N;i++)if(dr[i]>8||U-dr[i]<8*(N-1)-72)return false;
 string v; for(int i=0;i<N;i++)for(int j=0;j<i;j++) v+=char('0'+vv(i,j)); mats.insert(v);return false;
}
bool solve(int avail,array<D,18>const&dom,array<int,18>const&ct){calls++;
 if(!avail)return budget();
 int i=__builtin_ctz((unsigned)avail);for(int k=avail;k;k&=k-1){int j=__builtin_ctz((unsigned)k);if(ct[j]<ct[i])i=j;}
 auto&B=bank[idx];int gg=h[i];avail^=1<<i;
 for(int k=0;k<B.words[gg];k++)for(U b=dom[i].f[k];b;b&=b-1){int v=B.ids[gg][k*64+__builtin_ctzll(b)];
 array<D,18>d;array<int,18>cnt;bool ok=true;for(int z=avail;z;z&=z-1){int j=__builtin_ctz((unsigned)z),w=h[j];auto&bb=B.C[v][(M[i]>>j)&1][w];int sum=0;for(int p=0;p<B.words[w];p++){d[j].f[p]=dom[j].f[p]&bb.f[p];sum+=__builtin_popcountll(d[j].f[p]);}
 if(!sum){ok=false;break;}cnt[j]=sum;}asg[i]=v;if(ok&&solve(avail,d,cnt))return true;
 }
 return false;
}
int test(){
 int best=1<<29,sel=0;for(int k=0;k<16;k++){int u=0;for(int i=0;i<N;i++)if((X[i]>>k)&1)u|=1<<i;if(__builtin_popcount((unsigned)u)!=4)continue;int cost=0;
 for(int i=0;i<N;i++)if(!(u>>i&1)){int c=1,v=__builtin_popcount((unsigned)(u&~M[i]));while(v-->0)c*=3;cost+=c;}if(cost<best){best=cost;sel=u;}}
 if(!sel)return 2;int j=0;for(int i=0;i<N;i++)if(sel>>i&1)anc[j++]=i;
 int avail=((1<<N)-1)^sel;for(int i=0;i<N;i++){h[i]=0;for(int k=0;k<4;k++)h[i]|=((M[i]>>anc[k])&1)<<k;}
 for(idx=0;idx<2;idx++){auto&B=bank[idx];array<D,18>dom;array<int,18>ct;
 for(int i=0;i<N;i++){dom[i]=B.full[h[i]];ct[i]=B.len[h[i]];}
 if(solve(avail,dom,ct))return 1;
 }return 0;
}
int main(int argc,char**argv){N=atoi(argv[1]);init(0);init(1);int st[3]{},mx=0,ln=0;while(scanf("%d",&X[0])==1){
 for(int i=1;i<N;i++)assert(scanf("%d",&X[i])==1);for(int i=0;i<N;i++){M[i]=0;for(int j=0;j<N;j++)if(X[i]&X[j])M[i]|=1<<j;}
 mats.clear();calls=0;int b=test(); for(auto&v:mats)printf("%d %s\n",ln,v.c_str());total+=calls;st[b]++;if(b){printf("%d",b);for(int i=0;i<N;i++)printf(" %d",X[i]);puts("");fflush(stdout);}mx=max(mx,calls);if(++ln%100000==0)fprintf(stderr,"%d %d %d %d %d\n",ln,st[0],st[1],st[2],mx);
}fprintf(stderr,"total %d %d %d calls %lld peak %d\n",st[0],st[1],st[2],total,mx);}

