#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
struct R{int v[3];int s,a,b,c,n;};int N,X[21],M[21],anc[4],cnt,maxcalls;long long calls;
int mod(int x){return (x%7+7)%7;}
bool ok(int x,int y,int dot){dot=mod(dot);return (M[x]>>y&1)?dot==4:dot<=2;}
vector<R>L[20];
bool run(vector<vector<int>> const&D,int used,bool first,bool nz){
 calls++;int i=-1;for(int j=0;j<N;j++)if(!(used>>j&1)&&(i<0||D[j].size()<D[i].size()))i=j;
 if(i<0)return true;
 for(int t:D[i]){auto&x=L[i][t]; auto DX=D;bool pass=true;for(int j=0;j<N&&pass;j++)if(i!=j&&!(used>>j&1)){DX[j].clear();for(int h:D[j]){auto&y=L[j][h];int e=3*x.s*y.s+x.a*y.b+x.b*y.a+x.c*y.c;for(int k=0;k<3;k++)e+=3*x.v[k]*y.v[k];if(ok(i,j,e))DX[j].push_back(h);}if(!DX[j].size())pass=false;}
 if(pass&&run(DX,used|(1<<i),false,nz))return true;
 }return false;}
int solve(){
 int best=100000000,sel=0;
 for(int k=0;k<16;k++){int u=0;for(int i=0;i<N;i++)if((X[i]>>k)&1)u|=1<<i;if(__builtin_popcount((unsigned)u)!=4)continue;int cost=0;
 for(int i=0;i<N;i++)if(!(u>>i&1)){int c=1,v=__builtin_popcount((unsigned)(u&~M[i]));while(v-->0)c*=3;cost+=c;}if(cost<best){best=cost;sel=u;}}if(!sel)return 2;
 int p=0;for(int i=0;i<N;i++)if(sel>>i&1)anc[p++]=i;
 for(int nz=0;nz<=1;nz++){vector<vector<int>>D(N);for(int i=0;i<N;i++)if(!(sel>>i&1)){L[i].clear();for(int x=0;x<5;x++)for(int y=0;y<5;y++)for(int z=0;z<5;z++){
 if(!ok(i,anc[0],x)||!ok(i,anc[1],y)||!ok(i,anc[2],z))continue;int s=x+y+z,q=3*(x*x+y*y+z*z+s*s);
 for(int b=0;b<7;b++)if(ok(i,anc[3],6*s+nz*b))for(int a=0;a<7;a++)for(int c=0;c<7;c++)if(mod(q+2*a*b+c*c)==2){D[i].push_back(L[i].size());L[i].push_back({{x,y,z},s,a,b,c,mod(2*a*b+c*c)});}}}
 if(run(D,sel,true,nz))return 1;
 }return 0;
}
int main(int argc,char**argv){N=argc>1?atoi(argv[1]):14;int st[3]{},line=0;long long total=0,mx=0;while(scanf("%d",&X[0])==1){for(int i=1;i<N;i++)assert(scanf("%d",&X[i])==1);for(int i=0;i<N;i++){M[i]=0;for(int j=0;j<N;j++)if(X[i]&X[j])M[i]|=1<<j;}calls=0;int b=solve();line++;st[b]++;total+=calls;mx=max(mx,calls);if(b){printf("%d",b);for(int i=0;i<N;i++)printf(" %d",X[i]);puts("");fflush(stdout);}if(line%50==0)fprintf(stderr,"%d %d %d %d %lld\n",line,st[0],st[1],st[2],mx);}fprintf(stderr,"total %d %d %d calls %lld peak %lld\n",st[0],st[1],st[2],total,mx);}

