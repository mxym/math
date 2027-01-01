#include <array>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <unordered_set>
#include <cstdint>
using namespace std;
using L=int64_t;using W=__int128_t;
constexpr L S=L(1)<<36,BOUND=15*S,BIG=L(1)<<61;
constexpr int N=11;
using V=array<L,N>;using C=array<int,N>;using Mtx=array<V,N>;
Mtx M,K,F,H;
L dp(const V &a,const C &b){L x=0;for(int i=0;i<N;i++)x+=a[i]*b[i];return x;}
V prod(const Mtx&A,const C&b){V v;for(int i=0;i<N;i++)v[i]=dp(A[i],b);return v;}
struct Z{C c,r;V m,h;int mask;int form=0,ones=0;int pos[2]{};};
constexpr L ADD=13*(8*(L(1)<<18)+1),DI=13*74;
struct T{array<int32_t,N>w{};L d;};
uint64_t ro(L v){assert(v>=0);L r=sqrt((double)v);while(r*r<v)r++;while(r&&(r-1)*(r-1)>=v)r--;return max<L>(1,r);}
struct Opt{int id;T u[2];};
using Dm=vector<Opt>;vector<Z>Zs;
int dmax=0;L countnodes=0,stop;
L raw(int a,const Z &x,int p){return a==0?K[p][p]-dp(x.m,x.c):S*M[p][p]-dp(x.h,x.r);}
using Dims=array<Dm,N>;array<Dims,N+1> Dstack;
struct Tab{L lo[2][64]{},hi[2][64]{},base[2][N]{};};vector<Tab> Tb;
L hist[13]{};array<int,N> fixedids;L leaves=0;
int ordp[N];Opt pathp[N];L dvs[N][2];int reds[N];Mtx Linv;
struct Row{C x;int b,pos;L d;};vector<Row> rs;L allst=0;
void preps(){
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(abs(M[i][j])==1)reds[i]|=1<<j;
 for(int b=0;b<1<<N;b++){
 int k=__builtin_popcount((unsigned)b);if(k>4)continue;int h=0;
 for(int i=0;i<N;i++)if(b>>i&1){int d=__builtin_popcount((unsigned)(b&~reds[i]))-1;if(d>2){h=-100;break;}h+=d;}if(h<0)continue;h/=2;
 if(4*k-2*h>14||(k>=4&&4*k-4*h<2))continue;
 int p=b?__builtin_ctz((unsigned)b):0;
 for(int g=0;g<(b?2:1);g++){Row t{};t.b=b;bool ok=true;
 for(int i=0;i<N;i++)if(b>>i&1){t.x[i]=((M[p][i]>0)^(g!=0))?1:-1;if(t.x[i]>0)t.pos|=1<<i;}
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(t.x[i]*t.x[j]*M[i][j]<0)ok=false;if(!ok)continue;
 t.d=4*S/9-dp(prod(F,t.x),t.x)+DI;if(t.d>=0)rs.push_back(t);
 }}
}
struct Availability{int pos=0,neg=0,ws=0,pp[N]{},mm[N]{},wp[N]{},wm[N]{},bw[N]{};};
struct Atom{int mask,pos,w;L d;int32_t wgt[N];};vector<Atom> atoms;
#include "shore.hpp"
#include "blind.hpp"
bool physta(int l,const Row&r,L fx[N],int same,int bs,L d,int32_t wgt[N],Availability&av){
 if(l==N){
  C v{};int norm1=0;for(int i=0;i<N;i++){v[i]=((r.b>>i&1)?60:((bs>>i&1)?-28:-6));norm1+=abs(v[i]);}
  L q=dp(prod(Linv,v),v);if(W(11)*q>W(6)*77*77*S+11LL*norm1*norm1)return false;
  auto &x=r;int neg=x.b^x.pos;av.pos|=x.pos;av.neg|=neg;av.ws|=bs;
  for(int bits=x.b;bits;bits&=bits-1){int i=__builtin_ctz((unsigned)bits);(x.x[i]>0?av.pp[i]:av.mm[i])|=x.b;}
  for(int bits=bs;bits;bits&=bits-1){int i=__builtin_ctz((unsigned)bits);av.wp[i]|=x.pos;av.wm[i]|=neg;av.bw[i]|=bs;}
  Atom rec{x.b,x.pos,bs,d};for(int i=0;i<N;i++)rec.wgt[i]=wgt[i];atoms.push_back(rec);return true;
 }
 int p=ordp[l],xf=r.x[p];if(xf&&!(same>>p&1))return false;
 auto&t=pathp[l];L base=-fx[p];for(int j=0;j<l;j++)base-=L(t.u[0].w[j])*wgt[j];
 bool found=false;for(int zz=0;zz<(xf?1:1+(int)((same>>p)&1));zz++){
  int u=xf?5:(zz?14:-4);L a=u*S/63+base;
  if(W(a)*a>W(d)*t.u[0].d)continue;
  L w=a/dvs[l][0],nxt=d-w*w+ADD;assert(abs(w)<=4*(L(1)<<18)&&nxt>=0&&nxt<=16*S);wgt[l]=w;
  found|=physta(l+1,r,fx,same,bs|((int)(u==14)<<p),nxt,wgt,av);
 }return found;
}
#include "pair.hpp"
#include "indshore.hpp"
bool host(){
 atoms.clear();Availability av;int all=(1<<N)-1;
 for(auto&r:rs){L fx[N];int same=0;for(int l=0;l<N;l++){auto&z=Zs[fixedids[l]];fx[l]=dp(z.m,r.x);if(!(r.b&reds[l]&(z.pos[0]^r.pos)))same|=1<<l;}
  int32_t w[N];physta(0,r,fx,same,0,r.d,w,av);}
 allst+=atoms.size();
 if((av.pos&av.neg&av.ws)!=all)return false;
 for(int i=0;i<N;i++){
 if((av.pp[i]|av.mm[i])!=all||((av.pp[i]&av.mm[i])|reds[i])!=all)return false;
 if((av.wp[i]|av.wm[i]|(1<<i))!=all||((av.wp[i]&av.wm[i])|reds[i]|(1<<i))!=all||av.bw[i]!=all)return false;
 }ShoreDP dp;for(int i=0;i<N;i++)for(int s:{1,-1})if(!dp.each(i,s,M,atoms,Zs[fixedids[i]].r.data(),20000))return false;BlindDP bd;for(int i=0;i<N;i++)if(!bd.one(i,M,atoms,500))return false;if(!pairlocal())return false;for(int i=0;i<N;i++)if(!bd.one(i,M,atoms,8000))return false;for(int i=0;i<N;i++)for(int s:{1,-1})if(!dp.each(i,s,M,atoms,Zs[fixedids[i]].r.data(),20000))return false;CliqDP cd;return cd.all(10000);
}
int dfs2(int lev,int mask){
 hist[lev]++;dmax=max(lev,dmax);if(!mask){leaves++;if(!host())return 0;cerr<<"potential "<<atoms.size()<<" masks";for(int i=0;i<N;i++)cerr<<" "<<Zs[fixedids[i]].mask;cerr<<endl;return 1;}if(++countnodes>stop)return 2;
 auto&D=Dstack[lev];auto&E=Dstack[lev+1];int ord[N],no=0;
 for(int i=0;i<N;i++)if(mask>>i&1)ord[no++]=i;
 sort(ord,ord+no,[&](int a,int b){return D[a].size()!=D[b].size()?D[a].size()<D[b].size():a<b;});
 int p=ord[0],idx=-1;
 for(const Opt&t:D[p]){idx++;
  const auto&z=Zs[t.id];const auto&tb=Tb[t.id];bool ok=true;L divs[]={L(ro(t.u[0].d)),L(ro(t.u[1].d))};fixedids[p]=t.id;ordp[lev]=p;pathp[lev]=t;for(int a=0;a<2;a++)dvs[lev][a]=divs[a];
  for(int it=1;it<no&&ok;it++){int i=ord[it];E[i].clear();
   for(const auto&s:D[i]){auto &y=Zs[s.id];if(z.r[i]!=y.c[p]||((z.form&y.form)&(z.ones^y.ones)))continue;
    L di[2],ws[2];bool good=true;
    for(int k=0;k<2&&good;k++){
     L a=tb.base[k][i]-tb.lo[k][y.pos[k]&63]-tb.hi[k][y.pos[k]>>6];
     for(int l=0;l<lev;l++)a-=L(t.u[k].w[l])*s.u[k].w[l];
     if(W(a)*a>W(t.u[k].d)*s.u[k].d){good=false;break;}
     L w=a/divs[k];assert(abs(w)<=4*(L(1)<<18));ws[k]=w;di[k]=s.u[k].d-w*w+ADD;assert(di[k]>=0&&di[k]<=16*S);
    }
    if(good){E[i].push_back(s);auto&v=E[i].back();for(int k=0;k<2;k++)v.u[k].d=di[k],v.u[k].w[lev]=ws[k];}
   }
   if(E[i].empty())ok=false;
  }
  if(ok)if(int b=dfs2(lev+1,mask^(1<<p)))return b;
 }
 return 0;
}
int beta(int n,int m){int a=n/m;return m*a*(a-1)/2+(n%m)*a;}
bool quota(const vector<int>&B,const Z &z){
 int b=B.size(),u=1<<b;int w[2048]{},pos[2048]{};int one[12]{},two[12]{};
 for(int i=0;i<b;i++)for(int j=0;j<b;j++)if(i!=j&&M[B[i]][B[j]]*z.c[B[i]]*z.c[B[j]]>0){
    if(abs(M[B[i]][B[j]])==1)one[i]|=1<<j;else two[i]|=1<<j;
 }
 for(int k=1;k<u;k++){int i=__builtin_ctz(k),l=k^(1<<i),c=__builtin_popcount(k);
  w[k]=w[l]+__builtin_popcount(l&one[i])+2*__builtin_popcount(l&two[i]);
  pos[k]=pos[l]+(z.r[B[i]]>0);
  if(w[k]<beta(3*c,15)+beta(pos[k],7)+beta(c-pos[k],7))return false;
 }
 return true;
}
int main(int argc,char**argv){
 assert(argc>=2);stop=argc>2?atoll(argv[2]):9000000000000000000LL;
 ifstream f(argv[1]);for(auto A:{&M,&K,&F,&H})for(auto&r:*A)for(auto&v:r)f>>v;assert(f);
 struct Fact{int i,j,k,s;};vector<Fact> facts;
 ifstream fac(string(argv[1]).substr(0,string(argv[1]).size()-3)+".local");assert(fac);int k,i0,j0,sign;while(fac>>k>>i0>>j0>>sign)facts.push_back({i0,j0,k,sign});
 auto&D=Dstack[0];
 for(int i=0;i<N;i++){
  vector<int>B;for(int j=0;j<N;j++)if(abs(M[i][j])==1)B.push_back(j);
  for(int k=0;k<(1<<B.size());k++){
   Z z{};for(int j=0;j<int(B.size());j++){int v=B[j];z.c[v]=(k>>j&1)?1:-1;z.r[v]=z.c[v]*M[i][v];}
   z.mask=k;bool agree=true;for(auto h:facts)if(h.i==i||h.j==i){
 int arrow=(h.i==i?z.r[h.j]:z.c[h.i])*h.s,bit=1<<h.k;
 if(z.form&bit){if((arrow>0)!=bool(z.ones&bit))agree=false;}
 else{z.form|=bit;if(arrow>0)z.ones|=bit;}
 }if(!agree)continue;if(!quota(B,z))continue;for(int l=0;l<N;l++)z.pos[0]|=(z.c[l]>0)<<l,z.pos[1]|=(z.r[l]>0)<<l;z.m=prod(F,z.c);z.h=prod(H,z.r);Opt s;s.id=Zs.size();s.u[0].d=raw(0,z,i)+DI;s.u[1].d=raw(1,z,i)+DI;
   if(s.u[0].d<0||s.u[1].d<0)continue;assert(s.u[0].d<15*S&&s.u[1].d<15*S);
   D[i].push_back(s);Zs.push_back(z);Tab tb{};
   for(int a=0;a<2;a++){auto &v=a?z.h:z.m;
    for(int bits=1;bits<64;bits++){int l=__builtin_ctz(bits),b=bits&(bits-1);tb.lo[a][bits]=tb.lo[a][b]+2*v[l];tb.hi[a][bits]=tb.hi[a][b]+2*(l+6<N?v[l+6]:0);}
    for(int j=0;j<N;j++){tb.base[a][j]=a?S*M[i][j]:K[i][j];for(int l=0;l<N;l++)if(abs(M[j][l])==1)tb.base[a][j]+=v[l];}
   }Tb.push_back(tb);
  }
  if(D[i].empty()){cout<<"EMPTY unary"<<endl;return 0;}
 }
 ifstream sy(string(argv[1]).substr(0,string(argv[1]).size()-3)+".sym");assert(sy);
 vector<Dm> roots(N);for(int i=0;i<N;i++){int n0,a;sy>>n0;vector<bool>ok(4096);while(n0--){sy>>a;ok[a]=true;}for(auto&t:D[i])if(ok[Zs[t.id].mask])roots[i].push_back(t);}
 int p=min_element(roots.begin(),roots.end(),[](auto&a,auto&b){return a.size()<b.size();})-roots.begin();D[p]=roots[p];
 cerr<<"starting";for(int i=0;i<N;i++)cerr<<" "<<D[i].size();cerr<<endl;
  ifstream g(string(argv[1]).substr(0,string(argv[1]).size()-3)+".plus");for(auto&r:Linv)for(auto&v:r)g>>v;assert(g);preps();int b=dfs2(0,(1<<N)-1);cout<<"RESULT "<<b<<" "<<countnodes<<" "<<dmax;for(auto k:hist)cout<<" "<<k;cout<<" leaves "<<leaves<<" atom_visits "<<allst<<endl;
 return b;
}
