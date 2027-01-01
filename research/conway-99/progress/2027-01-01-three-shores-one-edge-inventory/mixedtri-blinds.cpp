#include <bits/stdc++.h>
using namespace std;using U=uint64_t;U bit(int i){return 1ULL<<i;}int pc(U x){return __builtin_popcountll(x);}int fr,ix,mk[5],rest[3],qorig[11],lbl[11],dw[5],A[7][7],B[5][5];U g[40],old[6000][28],Mset;long long stat[8];
bool marg(int i,U v){int deg=14-pc(v),take=0;if(deg<0)return false;bool is=bool(Mset>>i&1);
 for(int k=0;k<5;k++){int j=mk[k],c=(i==j?14:2-int(v>>j&1))-pc(v&g[j]);
 if(c<0||c>dw[k]||(is&&c!=(j==i?dw[k]:0)))return false;take+=c;}
 int nempty=59-accumulate(dw,dw+5,0);return 0<=deg-take&&deg-take<=nempty&&(!is||take==deg);}
bool ok(){for(int i=0;i<29;i++){if(!marg(i,g[i]))return false;
 for(int j=0;j<i;j++)if(pc(g[i]&g[j])+((g[i]>>j)&1)>2)return false;}for(int i=29;i<40;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])+((g[i]>>j)&1)>2)return false;return true;}
void gen(int k){if(k==3){stat[1]++;
 if(!ok())return;stat[2]++;cout<<ix<<' '<<fr;for(auto v:g)cout<<' '<<v;cout<<'\n';return;}
 int d=rest[k];vector<tuple<int,int,int>>p;
 for(int a=0;a<11;a++)for(int b=a+1;b<11;b++){
  // An orbit of two neighbors within the current equal-label blocks is represented by the first eligible indices.
  bool yes=true;for(int j=0;j<a;j++)if(lbl[j]==lbl[a])yes=false;for(int j=0;j<b;j++)if(j!=a&&lbl[j]==lbl[b])yes=false;if(!yes)continue;
  U n=g[d]|bit(29+a)|bit(29+b);if(!marg(d,n))continue;for(int j=0;j<29;j++)if(j!=d&&pc(n&g[j])+((n>>j)&1)>2)yes=false;if(!yes)continue;
  for(int p:{a,b}){U v=g[29+p]|bit(d);for(int j=0;j<29;j++)if(j!=d&&pc(v&g[j])+((v>>j)&1)>2)yes=false;}if(!yes)continue;
  U od=g[d];g[d]=n;g[29+a]|=bit(d);g[29+b]|=bit(d);lbl[a]|=1<<(5+k);lbl[b]|=1<<(5+k);gen(k+1);
  lbl[a]^=1<<(5+k);lbl[b]^=1<<(5+k);g[29+a]^=bit(d);g[29+b]^=bit(d);g[d]=od;
 }}
int main(int ac,char**av){ifstream f(av[1]);int h;while(f>>h)for(int j=0;j<28;j++)f>>old[h][j];int x,y,z,a,b,c;while(cin>>fr>>x>>y>>z>>a>>b>>c){ix++;for(int &t:qorig)cin>>t;memcpy(g,old[fr],28*sizeof(U));fill(g+28,g+40,0);
 int v=43-x;mk[0]=x;mk[1]=v;mk[2]=y;mk[3]=z;mk[4]=28;int k=0;for(int j=23;j<28;j++)if(j!=y&&j!=z)rest[k++]=j;Mset=bit(x)|bit(y)|bit(z)|bit(v)|bit(28);
 g[28]=bit(x)|bit(y)|bit(z)|bit(a)|bit(b)|bit(c);for(int j=0;j<28;j++)if(g[28]>>j&1)g[j]|=bit(28);
 for(int i=0;i<11;i++){lbl[i]=qorig[i];for(int j=0;j<5;j++)if(lbl[i]>>j&1){g[29+i]|=bit(mk[j]);g[mk[j]]|=bit(29+i);}}
 for(int j=0;j<5;j++)dw[j]=14-pc(g[mk[j]]);bool yes=true;for(int i=0;i<29;i++)if(find(rest,rest+3,i)==rest+3&&!marg(i,g[i]))yes=false;
 if(yes){stat[0]++;gen(0);}}
 cerr<<"END "<<ix;for(auto v:stat)cerr<<' '<<v;cerr<<'\n';}
