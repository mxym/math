#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using G=array<U,39>;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}const U DB=(U(127)<<21),BB=(U(2047)<<28);
G g;int h[7],ban[11],n,jj,id;vector<int>ll;long long nfull,limit,ns;int mode;
#include "bbproject.h"
int rem(int i,int j){return (i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);}
bool row(int i){for(int j=0;j<39;j++)if(rem(i,j)<0)return false;return true;}
void add(int x,int y){g[x]|=U(1)<<y;g[y]|=U(1)<<x;}void und(int x,int y){g[x]^=U(1)<<y;g[y]^=U(1)<<x;}
int t0[7][7],bm[7];
void bflow0(){U sv[11];for(int i=0;i<11;i++){sv[i]=g[28+i];g[28+i]&=~BB;}
 for(int i=0;i<7;i++){bm[i]=int(g[21+i]>>28)&2047;for(int j=0;j<7;j++){int z=2*rem(21+j,21+j)-rem(21+i,21+j);for(U w=g[21+i];w;w&=w-1)z-=rem(at(w),21+j);t0[i][j]=z;}}
 for(int i=0;i<11;i++)g[28+i]=sv[i];}
bool fbound(int done,int *req,int *forb){int cc[11][7];
 for(int i=0;i<11;i++){int ed=(g[28+i]>>28)&2047,mand=req[i]&~ed,avail=2047&~(done|ban[i]|forb[i]|ed|mand|1<<i);
  int n=pc(g[28+i]&DB)-pc(ed|mand);if(n<0||pc(avail)<n)return false;
  for(int k=0;k<7;k++)cc[i][k]=pc((ed|mand)&bm[k])+min(n,pc(avail&bm[k]));}
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(t0[i][j]<0){int v=t0[i][j];for(int z=bm[i];z;z&=z-1)v+=cc[at(z)][j];if(v<0)return false;}return true;}
bool terminalflow(){int M[39][39];for(int i=0;i<39;i++)for(int j=0;j<=i;j++)M[i][j]=M[j][i]=rem(i,j);
 for(int i=0;i<39;i++)for(int j=0;j<39;j++){int z=2*M[j][j]-M[i][j];for(U w=g[i];w;w&=w-1)z-=M[at(w)][j];if(z<0)return false;}
 return true;}

#include "whist.h"
void terminal(){if(!bp.ok(2047)||!whist())return;for(int i=21;i<28;i++){U v=g[i];int missing=14-pc(v),unpaired=0;
 for(U q=v;q;q&=q-1){int t=pc(v&g[at(q)]);if(t>1)return;unpaired+=t==0;}
 if(unpaired>missing||(missing-unpaired)%2)return;}
nfull++;if(mode&&(!limit||nfull<=limit)){cout<<"K "<<id<<' '<<jj;for(auto m:g)cout<<' '<<m;cout<<' '<<ll.size();for(int w:ll)cout<<' '<<w;cout<<'\n';}}
#include "bddue.h"
#include "flexwing.h"
#include "anchorB.h"
void dfs(int done){ns++;int n=pc(done);
 if(n==2||n==4||n==6||n==8){if(!bp.ok(done))return;for(int i=0;i<11;i++)if(!(done>>i&1)&&!bp.ok(done|(1<<i)))return;}
int must[11]={},forb[11]={};if(n==0||n==2||n==4||n==6||n==8){if(!biprop(done,must,forb)||!fbound(done,must,forb))return;}int best=-1,opts[1024],no=0,key=1025;
for(int i=0;i<11;i++)if(!(done>>i&1)){int old=(g[28+i]>>28)&2047;
 int need=must[i]|old,bad=ban[i]|forb[i]|(done&~old)|1<<i;
 for(int j=0;j<11;j++)if(!(old>>j&1)&&(pc(g[28+j]&DB)==pc(g[28+j]&BB)||rem(i+28,j+28)<=0))bad|=1<<j;
 int nn=0;for(int v:wings[i])if(!(v&bad)&&(v&need)==need)nn++;
 if(!nn)return;if(nn<key){best=i;key=nn;no=0;for(int v:wings[i])if(!(v&bad)&&(v&need)==need)opts[no++]=v&~old;}
}
if(best<0){terminal();return;}int x=28+best;
for(int z=0;z<no;z++){int s=opts[z];for(int t=s;t;t&=t-1)add(x,28+at(t));bool ok=row(x);for(int t=s;t&&ok;t&=t-1)ok=row(28+at(t));if(ok)dfs(done|1<<best);for(int t=s;t;t&=t-1)und(x,28+at(t));}}

int main(int argc,char**argv){mode=argc>=2;limit=argc>=3?atoll(argv[2]):0;while(cin>>id>>jj){for(int &q:h)cin>>q;for(U &q:g)cin>>q;for(int &q:ban)cin>>q;int n;cin>>n;ll.resize(n);for(int &q:ll)cin>>q;nfull=ns=0;bool ok=true;for(int i=0;i<39;i++)if(!row(i))ok=false;if(ok&&winginit()){bflow0();bp.prepare();if(anchorB())dfs(0);}cerr<<id<<' '<<jj<<' '<<ns<<' '<<nfull<<'\n';}}
