using A39=array<ll,39>;using Col=ll;
int pop(ll v){return __builtin_popcountll(v);}int ind(ll v){return __builtin_ctzll(v);}
#include "proj.hpp"
#include "xcols.hpp"
struct Ext{
 A39 a{};int site[39],pos[99],left[60];Proj pr;unique_ptr<XGen>X;long long h2;
 Ext(const int*qid,const int*did,const B*adjH){site[0]=98;site[1]=13;site[2]=12;
 for(int i=0;i<12;i++)site[3+i]=i,site[15+i]=qid[i],site[27+i]=did[i];
 for(int i=0;i<39;i++){pos[site[i]]=i;for(int j=0;j<39;j++)if(adjH[site[i]]&one(site[j]))a[i]|=1ull<<j;}
 pr.init(a);h2=pr.h*pr.h;X=make_unique<XGen>(a,pr);
 for(int i=0;i<60;i++)if(!X->by[i].empty()){auto &xx=X->cols[X->by[i][0]];int u=(xx.m>>3)&4095;
 int a=__builtin_ctz(u);int b=__builtin_popcount(u)==1?12:__builtin_ctz(u&(u-1));left[i]=14+tags[a][b];}
 }
 struct S{long long rows[37],sum,b7;};
 S init(B P,B N){
 int c[37];S r{};for(int k=0;k<37;k++){int x=site[2+k];c[k]=2+9*(int(bool(P&one(x)))-int(bool(N&one(x))));}
 for(int i=0;i<37;i++){for(int j=0;j<37;j++)r.rows[i]+=pr.d[i][j]*c[j];r.sum+=r.rows[i];}
 long long w=0;for(int i=0;i<37;i++)w+=r.rows[i]*c[i];r.b7=190*h2-7*w;return r;}
 bool passes(const XCol&x, const S&r,int want){long long t=r.sum;for(Col m=x.m;m;m&=m-1)t-=9*r.rows[ind(m)-2];
 long long d=(9*want+2)*h2-t;return (__int128)7*d*d<=(__int128)r.b7*x.b;}
 bool good(int i,B qrow,B P,B N,B P2,B N2){
 S r=init(P,N),r2=init(P2,N2);if(r.b7<0||r2.b7<0)return false;
 Col nm[2]={},pm[2]={};int target[2][39]={};
 for(int j=0;j<39;j++)for(int k=0;k<2;k++){
 B p=k?P2:P,n=k?N2:N;if(p&one(site[j]))pm[k]|=1ull<<j;if(n&one(site[j]))nm[k]|=1ull<<j;}
 for(int k=0;k<2;k++)for(int j=0;j<39;j++){int val=int(pm[k]>>j&1)-int(nm[k]>>j&1);
 target[k][j]=4*val+4+pop(a[j]&pm[k])-pop(a[j]&nm[k]);
 if(target[k][j]<0||target[k][j]>14-pop(a[j]))return false;}
 int can[2][39]{},must[2][39]{};Col vy=0;
 for(int u=0;u<60;u++){
 if(X->by[u].empty())return false;
 int y=left[u];int qi=bool(qrow&one(y)),w=-int(bool(N&one(y))),w2=-int(bool(N2&one(y)));
 Col uni=0,inter=(1ull<<39)-1;
 for(int n:X->by[u]){auto &x=X->cols[n];if(((x.m>>(15+i))&1)!=qi)continue;
 bool ok=true;for(int k=0;k<2;k++){
 int deg=14-pop(x.m),t=4*(1+(k?w2:w))+pop(x.m&pm[k])-pop(x.m&nm[k]);if(t<0||t>deg){ok=false;break;}}
 if(!ok||!passes(x,r,w)||!passes(x,r2,w2))continue;uni|=x.m;inter&=x.m;vy|=1ull<<x.vr;
 }
 if(!uni)return false;
 for(int k=0;k<2;k++)if(k?w2:w){for(Col m=uni;m;m&=m-1)can[k][ind(m)]++;for(Col m=inter;m;m&=m-1)must[k][ind(m)]++;}
 }
 if(pop(vy)<60)return false;
 for(int k=0;k<2;k++)for(int j=0;j<39;j++)if(can[k][j]<target[k][j]||must[k][j]>target[k][j])return false;
 return true;}
 bool joint(int i,int j,const B ns[4],const B ps[4],const B qr[2]){
 S rr[4];Col nm[4]{},pm[4]{};int target[4][39]{};
 for(int k=0;k<4;k++){rr[k]=init(ps[k],ns[k]);if(rr[k].b7<0)return false;
 for(int h=0;h<39;h++){if(ps[k]&one(site[h]))pm[k]|=1ull<<h;if(ns[k]&one(site[h]))nm[k]|=1ull<<h;}
 for(int h=0;h<39;h++){int val=int(pm[k]>>h&1)-int(nm[k]>>h&1);target[k][h]=4*val+4+pop(a[h]&pm[k])-pop(a[h]&nm[k]);}}
 auto cp=[&](int k,int h){return pc(ps[k]&ps[h])+pc(ns[k]&ns[h])-pc(ps[k]&ns[h])-pc(ns[k]&ps[h]);};
 long long cross7[4][4]{};for(int k=0;k<4;k++)for(int t=0;t<k;t++){
 long long v=0;for(int h=2;h<39;h++)v+=rr[k].rows[h-2]*(2+9*(int(pm[t]>>h&1)-int(nm[t]>>h&1)));
 cross7[k][t]=(9*cp(k,t)-44)*h2-7*v;if((__int128)cross7[k][t]*cross7[k][t]>(__int128)rr[k].b7*rr[t].b7)return false;
 }
 int maxN[4][39]{},minN[4][39]{},dem[39]{},canPair[39][39]{};
 Col allV=0;array<Col,60> mat{},un{},it{};
 for(int u=0;u<60;u++){
 if(X->by[u].empty())return false;int y=left[u];int q0=int(bool(qr[0]&one(y))),q1=int(bool(qr[1]&one(y)));int w[4];for(int k=0;k<4;k++)w[k]=-int(bool(ns[k]&one(y)));Col uni=0,inter=(1ull<<39)-1;
 Col cand[39]{};
 for(int n:X->by[u]){auto &x=X->cols[n];if(int(x.m>>(15+i)&1)!=q0||int(x.m>>(15+j)&1)!=q1)continue;
 bool ok=true;for(int k=0;k<4;k++){
 int deg=14-pop(x.m),t=4*(1+w[k])+pop(x.m&pm[k])-pop(x.m&nm[k]);if(t<0||t>deg||!passes(x,rr[k],w[k])){ok=false;break;}}
 if(!ok)continue;uni|=x.m;inter&=x.m;mat[u]|=1ull<<x.vr;for(Col m=x.m;m;m&=m-1)cand[ind(m)]|=m;
 }if(!uni)return false;un[u]=uni;it[u]=inter;allV|=mat[u];for(int h=0;h<39;h++){for(Col m=cand[h];m;m&=m-1)canPair[h][ind(m)]++;}
 for(int k=0;k<4;k++)if(w[k]){for(Col m=uni;m;m&=m-1)maxN[k][ind(m)]++;for(Col m=inter;m;m&=m-1)minN[k][ind(m)]++;}
 }
 if(pop(allV)<60)return false;
 for(int h=0;h<39;h++){for(int k=0;k<4;k++)if(target[k][h]<minN[k][h]||target[k][h]>maxN[k][h])return false;
 if(canPair[h][h]<14-pop(a[h]))return false;for(int s=h+1;s<39;s++)if(canPair[h][s]<2-int(a[h]>>s&1)-pop(a[h]&a[s]))return false;}
 int mt[60];fill(mt,mt+60,-1);function<bool(int,Col&)> aug=[&](int v,Col&vis){for(Col m=mat[v]&~vis;m;m&=m-1){int t=ind(m);if(vis>>t&1)continue;vis|=1ull<<t;if(mt[t]<0||aug(mt[t],vis)){mt[t]=v;return true;}}return false;};
 for(int u=0;u<60;u++){Col s=0;if(!aug(u,s))return false;}return true;
 }
 template<class F> bool colsforce(F& f){
  for(int pass=0;pass<4;pass++){
   int touched=0;Col mat[60]{},un[60]{},in[60]{};
   for(int u=0;u<60;u++){if(X->by[u].empty())return false;int y=left[u];Col req=0,pm=0;
    for(int j=0;j<39;j++){if(f.yes[y]&one(site[j]))req|=1ull<<j;if(f.may[y]&one(site[j]))pm|=1ull<<j;}
    Col sel=(1ull<<39)-1,any=0;for(int k:X->by[u]){auto&x=X->cols[k];if((x.m&req)!=req||x.m&~pm)continue;sel&=x.m;any|=x.m;mat[u]|=1ull<<x.vr;}
    if(!any)return false;un[u]=any;in[u]=sel;
    for(Col m=pm&~any;m;m&=m-1){f.set(y,site[ind(m)],false);touched++;}for(Col m=sel&~req;m;m&=m-1){f.set(y,site[ind(m)],true);touched++;}
    if(!f.ok)return false;
   }
   if(!touched)break;
  }
  return true;
 }
};
