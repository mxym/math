#include "panels.hpp"
#include <algorithm>
#include <iostream>
#include <map>
#include <cstdint>
#include <numeric>
#include <cassert>
#include <string>
#include <cstdlib>
using namespace std;
using L=uint64_t;using U=unsigned; using Rows=array<L,43>;using Domains=array<vector<L>,43>;
L bit(int x){return 1ULL<<x;}int pc(L m){return __builtin_popcountll(m);}int low(L m){return __builtin_ctzll(m);}
#define FORBITS(a,m) for(L _##a=(m);_##a;_##a&=_##a-1)for(int a=low(_##a),a##once=1;a##once;a##once=0)
U N[16]; int sig(int k){return 1-2*(k>=8);}
struct DSU{int p[64];DSU(){iota(p,p+64,0);}int rt(int i){return p[i]==i?i:p[i]=rt(p[i]);}void j(int x,int y){p[rt(x)]=rt(y);}};
struct Rec{int e[4],id[4][16],s[4][43]={},owner[43]={}; int p,t,c=42; L P[4]={},T[4]={},X=0,PS=0,TS=0;Rows E{},F{},noadj{},cfl[43]{};};
struct PM{int e[2];array<int,4> p,n;};
PM prep(Pair f){PM q;q.e[0]=es[f.i];q.e[1]=es[f.j];int k=0,h=0;for(int i=0;i<2;i++){int t=q.e[i];U used=1u|(1u<<t)|N[0]|N[t];for(int z=0;z<4;z++)used|=1u<<(i?f.y[z]:f.x[z]);for(int x=0;x<16;x++)if(!(used>>x&1)){if(x<8)q.p[k++]=16*i+x;else q.n[h++]=16*i+x;}}assert(k==4&&h==4);return q;}
bool checkrow(Rec& r,int v,L row){if(row&r.noadj[v])return false;FORBITS(a,row)if(row&r.cfl[v][a])return false;return true;}
long long nraw,nbasic,nvalid,nouter,nstar,nprop,nleaf;
bool mother(Rec& r,DSU &d){int ids[64];fill(ids,ids+64,-1);int k=0;
 for(int i=0;i<4;i++)for(int x=0;x<16;x++){int a=d.rt(16*i+x);if(ids[a]==-1)ids[a]=k++;r.id[i][x]=ids[a];}assert(k==42);
 for(int i=0;i<4;i++){L used=0;int t=r.e[i];for(int x=0;x<16;x++){int a=r.id[i][x];if(used&bit(a))return false;used|=bit(a);r.s[i][a]=sig(x);
  if(x!=t&&(N[0]>>x&1)){r.P[i]|=bit(a);r.owner[a]=i;}
  if(x!=0&&(N[t]>>x&1)){r.T[i]|=bit(a);r.owner[a]=i;}
  for(int y=0;y<16;y++)if(x!=y){(N[x]>>y&1?r.E[a]:r.F[a])|=bit(r.id[i][y]);}
 }r.PS|=r.P[i];r.TS|=r.T[i];}
 r.p=r.id[0][0];r.t=r.id[0][r.e[0]];r.X=(bit(42)-1)&~(bit(r.p)|bit(r.t)|r.PS|r.TS);assert(pc(r.X)==16);
 r.E[r.p]|=bit(42);r.E[r.t]|=bit(42);r.E[42]=bit(r.p)|bit(r.t);
 for(int a=0;a<43;a++){if(r.E[a]&r.F[a])return false;for(int b=0;b<a;b++){int x=pc(r.E[a]&r.E[b]);bool edge=r.E[a]&bit(b);if(x>2-int(edge))return false;if(x>=2){r.noadj[a]|=bit(b);r.noadj[b]|=bit(a);}}}++nbasic;
 // For each potential local neighbor x of v, the other neighbor y cannot already have its full codegree with x outside v.
 for(int a=0;a<43;a++)for(int b=0;b<a;b++){L z=r.E[a]&r.E[b];if(pc(z)==2-int(bool(r.E[a]&bit(b)))){L left=(bit(43)-1)&~z;FORBITS(v,left){r.cfl[v][a]|=bit(b);r.cfl[v][b]|=bit(a);}}}
 return true;}
int price(Rec& r,int i,L z){int a=0;FORBITS(x,z)a+=r.s[i][x];return a;}
bool outer(Rec& r,Domains &ds,int v){int active[2],ac=0;L wingP=0,wingT=0,remote=r.X;for(int i=0;i<4;i++){if(r.s[i][v]){for(int x=0;x<16;x++)remote&=~bit(r.id[i][x]);}else{active[ac++]=i;wingP|=r.P[i];wingT|=r.T[i];}}assert(ac==2);
 int m=pc(r.E[v]&r.PS),n=pc(r.E[v]&r.TS);
 assert(m>=1&&m<=2&&n>=1&&n<=2);
 for(int cap=0;cap<2;cap++){
  int cp=2-m-cap,ct=2-n-cap;if(cp<0||ct<0)continue;
  L optsP=cp?wingP:bit(50),optsT=ct?wingT:bit(50);
  FORBITS(a,optsP)FORBITS(b,optsT){
   L base=r.E[v]|(cp?bit(a):0)|(ct?bit(b):0)|(cap?bit(42):0);
   if(!checkrow(r,v,base))continue;int f=price(r,active[0],base),g=price(r,active[1],base);if(f+g)continue;
   for(L S=remote;;S=(S-1)&remote){if(price(r,active[0],S)+f==0&&checkrow(r,v,base|S))ds[v].push_back(base|S);if(!S)break;}
  }
 }
 return !ds[v].empty();}
bool star(Rec& r,Domains &ds,int v){
 int i=r.owner[v];L rem=r.X;
 for(int x=0;x<16;x++)rem&=~bit(r.id[i][x]);assert(pc(rem)==8);
 L ps=r.E[v]&r.PS,ts=r.E[v]&r.TS;if(!ps)ps=r.PS&~r.P[i];if(!ts)ts=r.TS&~r.T[i];
 for(L S=rem;;S=(S-1)&rem){
  L base=S|r.E[v];if(checkrow(r,v,base)){
    int s[4];for(int j=0;j<4;j++)s[j]=price(r,j,base)+4*r.s[j][v];
    FORBITS(a,ps)FORBITS(b,ts){bool ok=true;for(int j=0;j<4;j++)if(s[j]+(!(r.E[v]&bit(a))?r.s[j][a]:0)+(!(r.E[v]&bit(b))?r.s[j][b]:0)){ok=false;break;}
      L z=base|bit(a)|bit(b);if(ok&&checkrow(r,v,z))ds[v].push_back(z);}
  }
  if(!S)break;
 }return !ds[v].empty();}
bool propagate(Rec&r,Domains &ds){L vars=r.X|r.PS|r.TS;for(;;){Rows f{},s{},can1{},must1{};FORBITS(v,vars){auto &a=ds[v];if(a.empty())return false;f[v]=a.front();for(L z:a){f[v]&=z;s[v]|=z;}FORBITS(w,s[v]&vars)can1[w]|=bit(v);FORBITS(w,f[v]&vars)must1[w]|=bit(v);}
 bool change=false;FORBITS(v,vars){auto&a=ds[v];auto stop=remove_if(a.begin(),a.end(),[&](L z){if((z&vars&~can1[v])||(must1[v]&~z))return true;FORBITS(w,vars&~bit(v))if(pc(z&f[w])>2-int(z>>w&1))return true;return false;});if(stop!=a.end()){a.erase(stop,a.end());change=true;if(a.empty())return false;}}
 if(!change)return true;}}
void solve(Rec&r,Domains ds,bool first){if(!propagate(r,ds))return;if(first)nprop++;int j=-1;L vars=r.X|r.PS|r.TS;FORBITS(v,vars)if(ds[v].size()>1&&(j<0||ds[v].size()<ds[j].size()))j=v;
 if(j>=0){auto cand=ds[j];for(L z:cand){ds[j]={z};solve(r,ds,false);}return;}
 Rows A=r.E;FORBITS(v,vars){A[v]=ds[v][0];if(A[v]&bit(42))A[42]|=bit(v);}for(int i=0;i<4;i++)if(price(r,i,A[42]))return;
 for(int v=0;v<43;v++){if(pc(A[v])>14)return;for(int w=0;w<v;w++)if(pc(A[v]&A[w])>2-int(A[v]>>w&1))return;}
 nleaf++;cout<<"B";for(L x:A)cout<<" "<<x;cout<<"\n";
}
int main(int argc,char**argv){
 int lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):panels.size();
 for(int x=0;x<8;x++)for(int j=0;j<8;j++)if((R[x]>>j)&1){N[x]|=1u<<(8+j);N[8+j]|=1u<<x;}
 for(int a=lo;a<hi;a++)for(int b=a;b<int(panels.size());b++){
  auto f=panels[a],g=panels[b];auto A=prep(f),B=prep(g);
  DSU init;int e[]={A.e[0],A.e[1],B.e[0],B.e[1]};for(int i=1;i<4;i++){init.j(0,16*i);init.j(e[0],16*i+e[i]);}
  for(int z=0;z<4;z++){init.j(f.x[z],16+f.y[z]);init.j(32+g.x[z],48+g.y[z]);}
  auto u=B.n;sort(u.begin(),u.end());do{
   auto v=B.p;sort(v.begin(),v.end());do{nraw++;DSU d=init;int pm[2][2]={},nm[2][2]={};for(int j=0;j<4;j++){d.j(A.p[j],32+u[j]);pm[A.p[j]/16][u[j]/16]++;d.j(A.n[j],32+v[j]);nm[A.n[j]/16][v[j]/16]++;}
    bool bad=false;for(int i=0;i<2;i++)for(int j=0;j<2;j++){int x=pm[i][j],y=nm[i][j];if(x+y==2&&x!=1)bad=true;}if(bad)continue;
    Rec r;copy(e,e+4,r.e);if(!mother(r,d))continue;nvalid++;Domains ds;FORBITS(x,r.X)if(!outer(r,ds,x)){bad=true;break;}if(bad)continue;nouter++;
    FORBITS(x,r.PS|r.TS)if(!star(r,ds,x)){bad=true;break;}if(bad)continue;nstar++;solve(r,ds,true);
   }while(next_permutation(v.begin(),v.end()));
  }while(next_permutation(u.begin(),u.end()));
 }
 cerr<<"DONE "<<lo<<" "<<hi<<" / "<<panels.size()<<" stats "<<nraw<<" "<<nbasic<<" "<<nvalid<<" "<<nouter<<" "<<nstar<<" "<<nprop<<" "<<nleaf<<"\n";
}

