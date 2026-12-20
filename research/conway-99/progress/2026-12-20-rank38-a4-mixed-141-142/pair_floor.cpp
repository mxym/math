#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct Word{int h,dx;array<int,36>c{},nb{};array<int,6>sites;U mask=0;};
int d[36],r[36],Q[36][36],W[36][36],k,n,sg0;vector<Word> words;
int tri(int a){return a*(a+1)/2;}
struct Cert{int sg,t,v;U S;};
bool neg(int i,int j,int e,int ov,Cert&cert){
 auto&x=words[i];auto&y=words[j];
 for(int s:{1,-1}) for(auto [t,v]:vector<pair<int,int>>{{1,1},{1,0},{0,1},{0,0},{-1,1},{1,-1}}){
  int L=k-tri(s*x.h)-tri(s*y.h)-s*(t*(x.dx-e*y.h)+v*(y.dx-e*x.h))+(8-e)*(tri(-t)+tri(-v))+t*v*(2-e-ov);
  U used=0;int gain=0;
  if(L<0){cert={s,t,v,0};return 1;}
  int h[36];for(int a=0;a<36;a++)h[a]=s*(d[a]-x.h*x.c[a]-y.h*y.c[a])-t*(x.nb[a]-e*y.c[a])-v*(y.nb[a]-e*x.c[a]);
  for(int count=0;count<36;count++){int a=max_element(h,h+36)-h;if(h[a]<=0)break;gain+=h[a];used|=1ULL<<a;
    if(gain>L){cert={s,t,v,used};return 1;}
    h[a]=INT_MIN/2;for(int b=0;b<36;b++)if(!(used>>b&1)) h[b]-=Q[a][b]-x.c[a]*x.c[b]-y.c[a]*y.c[b];
  }
 }return 0;
}
int main(int ac,char**av){ifstream f(av[1]);k=stoi(av[2]);sg0=stoi(av[3]);int npos;f>>n>>npos;for(int&i:d)f>>i;for(int&i:r)f>>i;words.resize(n);for(auto&w:words)f>>w.h;int z;for(int i=0;i<36;i++)f>>z;
 for(auto&w:words)for(int&a:w.sites){f>>a;w.c[a]=1;w.mask|=1ULL<<a;}
 for(auto&row:Q)for(int&x:row)f>>x;for(auto&row:W)for(int&x:row)f>>x;assert(f);
 vector<int> opt;for(int i=0;i<n;i++){auto&w=words[i];int signw=0;for(int a:w.sites)signw+=r[a];w.dx=-4*w.h-signw;for(int a=0;a<36;a++){w.nb[a]=2-w.c[a];for(int b:w.sites)w.nb[a]-=W[a][b];}if(w.h==sg0&&4+sg0*signw<=k&&4+sg0*signw>=1-k)opt.push_back(i);}
 int all=0,poss[4]{},phys=0,post=0;for(int u=0;u<(int)opt.size();u++)for(int t=0;t<u;t++){
 int i=opt[t],j=opt[u];auto&x=words[i];auto&y=words[j];int ov=__builtin_popcountll(x.mask&y.mask);if(ov>2)continue;bool ok=true;for(int a:x.sites)for(int b:x.sites)if(a<b&&y.c[a]&&y.c[b]&&Q[a][b]<2)ok=false;if(!ok)continue;
 int mask=0,mask0=0;++all;for(int e=0;e<=1;e++){if(ov+e>2)continue;
 if(e){bool good=true;for(int a:x.sites)if(!y.nb[a])good=false;for(int a:y.sites)if(!x.nb[a])good=false;if(!good)continue;}
 mask0|=1<<e;Cert c;if(neg(i,j,e,ov,c)){if(ac>4)cout<<i<<' '<<j<<' '<<e<<' '<<c.sg<<' '<<c.t<<' '<<c.v<<' '<<c.S<<'\n';}else mask|=1<<e;
 }if(mask0)phys++;if(mask0&&!mask)post++;poss[mask]++;}
 cerr<<"source="<<opt.size()<<" pairs="<<all<<" old="<<phys<<" newKilled="<<post<<" masks=";for(int x:poss)cerr<<x<<",";cerr<<"\n";
}
