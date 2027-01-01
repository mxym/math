#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using G=array<U,39>;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}const U DB=(U(127)<<21),BB=(U(2047)<<28);
G g;int h[7],ban[11],n,jj,id;vector<int>ll;long long nfull,limit,ns;int mode;
#include "bbproject.h"
int rem(int i,int j){return (i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);}
bool row(int i){for(int j=0;j<39;j++)if(rem(i,j)<0)return false;return true;}
void add(int x,int y){g[x]|=U(1)<<y;g[y]|=U(1)<<x;}void und(int x,int y){g[x]^=U(1)<<y;g[y]^=U(1)<<x;}
void terminal(){if(!bp.ok(2047))return;for(int i=0;i<7;i++){int t=0,cap=0,j=i^1;U bx=g[21+i]&BB;for(U b=bx;b;b&=b-1)t+=pc(g[at(b)]&bx);if(i<4)cap=pc(g[21+j]&bx);if(t%2||t/2+cap<h[i]-(i>=4?2:0))return;}
nfull++;if(mode&&(!limit||nfull<=limit)){cout<<"K "<<id<<' '<<jj;for(auto m:g)cout<<' '<<m;cout<<' '<<ll.size();for(int w:ll)cout<<' '<<w;cout<<'\n';}}
void dfs(int done){ns++;int n=pc(done);
 if(n==2||n==4||n==6||n==8){if(!bp.ok(done))return;for(int i=0;i<11;i++)if(!(done>>i&1)&&!bp.ok(done|(1<<i)))return;}
int best=-1,rneed=0,opts=0,key=1000;for(int i=0;i<11;i++)if(!(done>>i&1)){U t=g[28+i];int r=pc(t&DB)-pc(t&BB);if(r<0)return;int q=(2047&~((int)(t>>28)|ban[i]|done|1<<i));for(int j=0;j<11;j++)if((q>>j&1)&&(pc(g[28+j]&DB)==pc(g[28+j]&BB)||rem(i+28,j+28)<=0))q^=1<<j;
 if(pc(q)<r)return;int n=1;for(int j=1;j<=r;j++)n=n*(pc(q)-r+j)/j;if(n<key){best=i;key=n;rneed=r;opts=q;}}if(best<0){terminal();return;}int x=best+28;for(int s=opts;;s=(s-1)&opts){if(pc(s)==rneed){for(int t=s;t;t&=t-1)add(x,28+at(t));bool ok=row(x);for(int t=s;t&&ok;t&=t-1)ok=row(28+at(t));if(ok)dfs(done|1<<best);for(int t=s;t;t&=t-1)und(x,28+at(t));}if(!s)break;}}
int main(int argc,char**argv){mode=argc>=2;limit=argc>=3?atoll(argv[2]):0;while(cin>>id>>jj){for(int &q:h)cin>>q;for(U &q:g)cin>>q;for(int &q:ban)cin>>q;int n;cin>>n;ll.resize(n);for(int &q:ll)cin>>q;nfull=ns=0;bool ok=true;for(int i=0;i<39;i++)if(!row(i))ok=false;if(ok){bp.prepare();dfs(0);}cerr<<id<<' '<<jj<<' '<<ns<<' '<<nfull<<'\n';}}
