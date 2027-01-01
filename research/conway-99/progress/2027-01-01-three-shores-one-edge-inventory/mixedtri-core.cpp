#include <bits/stdc++.h>
using namespace std;using U=uint64_t;U bit(int i){return 1ULL<<i;}int pc(U x){return __builtin_popcountll(x);}int at(U x){return __builtin_ctzll(x);}U g[40];const U DB=127ULL<<21,BB=2047ULL<<28;
#define RCNT 1
#include "max-bbp.h"
#include "anchorB.h"
struct Opt{U v;array<int,6>a;};vector<Opt> opts[40];int mk[5],cnt[6],sel[11],rp[5],fr,ix;long long st[8];
bool one(int i,U u,Opt &op){op.v=u;int rem=14-pc(u);
 for(int k=0;k<5;k++){int j=mk[k],v=(i==j?14:2-int(u>>j&1))-pc(u&g[j]);if(v<0||v>cnt[k])return false;op.a[k]=v;rem-=v;}if(rem<0||rem>cnt[5])return false;op.a[5]=rem;return true;}
bool compat(const Opt&x,int i,const Opt&y,int j){int ed=x.v>>j&1;if(ed!=int(y.v>>i&1))return false;int r=2-ed-pc(x.v&y.v);if(r<0)return false;int lo=0,hi=0;for(int k=0;k<6;k++){lo+=max(0,x.a[k]+y.a[k]-cnt[k]);hi+=min(x.a[k],y.a[k]);}return lo<=r&&r<=hi;}
bool prep(){
 int tri=(g[39]>>21)&127;assert(pc(tri)==3&&pc(tri&3)==1);int x=21+at(tri&3);
 mk[0]=x;mk[1]=43-x;int t=2;for(int s=tri&~3;s;s&=s-1)mk[t++]=21+at(s);mk[4]=39;
 int remain=59;for(int k=0;k<5;k++){cnt[k]=14-pc(g[mk[k]]);remain-=cnt[k];}if(remain<0)return false;cnt[5]=remain;
 for(int i=0;i<40;i++){opts[i].clear();Opt op;if(i<28||i==39){if(!one(i,g[i],op))return false;opts[i].push_back(op);}
 else{int deg=pc(g[i]&DB);for(int b=0;b<2048;b++){if(pc(b)!=deg||(b>>(i-28)&1))continue;U u=g[i]|(U(b)<<28);if(!one(i,u,op))continue;
 bool yes=true;for(int j=0;j<40&&yes;j++)if(j!=i&&pc(u&g[j])+int(u>>j&1)>2)yes=false;
 if(yes)opts[i].push_back(op);}if(opts[i].empty())return false;}}
 for(int i=0;i<40;i++)if(i<28||i==39)for(int j=0;j<i;j++)if((j<28||j==39)&&!compat(opts[i][0],i,opts[j][0],j))return false;
 for(int i=28;i<39;i++){auto&os=opts[i];os.erase(remove_if(os.begin(),os.end(),[&](auto &o){for(int j=0;j<40;j++)if((j<28||j==39)&&!compat(o,i,opts[j][0],j))return true;return false;}),os.end());if(os.empty())return false;}return true;
}
int M[40][40];bool flow(){for(int i=0;i<40;i++)for(int j=0;j<40;j++){M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);if(M[i][j]<0)return false;}
 for(int i=0;i<40;i++){int d=M[i][i],sigma=14*d,tau=12*d+2*d*d,diag=0;for(int j=0;j<40;j++){
 int z=2*M[j][j]-M[i][j];for(U x=g[i];x;x&=x-1)z-=M[at(x)][j];if(z<0)return false;if(i==j)diag=z;sigma-=M[i][j];tau-=M[i][j]*M[i][j];}
 tau-=diag;int c2=(tau-sigma)/2,c1=2*sigma-tau;if((tau-sigma)%2||min(c1,c2)<0||diag>min(c1,d)||c1+c2>59)return false;}return true;}
bool display;void dfs(int done){st[3]++;if(!bp.ok(done))return;if(done==2047){st[4]++;if(!flow())return;st[5]++;if(display){cout<<ix<<' '<<fr;for(auto m:g)cout<<' '<<m;cout<<'\n';}return;}
 int best=-1;vector<int> ls;for(int i=0;i<11;i++)if(!(done>>i&1)){vector<int> q;for(int k=0;k<(int)opts[28+i].size();k++){bool yes=true;for(int j=0;j<11;j++)if((done>>j&1)&&!compat(opts[28+i][k],28+i,opts[28+j][sel[j]],28+j))yes=false;if(yes)q.push_back(k);}if(q.empty())return;if(best<0||q.size()<ls.size())best=i,ls=std::move(q);}
 U old=g[28+best];for(int k:ls){g[28+best]=opts[28+best][k].v;sel[best]=k;dfs(done|1<<best);}g[28+best]=old;
}
int main(int ac,char**av){display=ac>1;while(cin>>ix>>fr){U h[40];for(auto&v:h)cin>>v;auto cv=[](int j){return j<28?j:j==28?39:j-1;};fill(g,g+40,0);for(int i=0;i<40;i++)for(U v=h[i];v;v&=v-1)g[cv(i)]|=bit(cv(at(v)));st[0]++;
 if(!prep())continue;st[1]++;bp.prepare();if(!anchorB())continue;st[2]++;dfs(0);}cerr<<"END";for(auto v:st)cerr<<' '<<v;cerr<<'\n';}

