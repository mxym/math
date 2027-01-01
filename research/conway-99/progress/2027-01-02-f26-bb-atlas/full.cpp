#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cstdlib>
#include <cassert>
#include <cstdint>
using namespace std;
using V=array<int,6>;using M=array<V,6>;using U=uint64_t;
int dot(V a,V b){int t=0;for(int i=0;i<6;i++)t+=a[i]*b[i];return t%7;}
int mag(int x){return min(x,7-x);}
struct Set{U v[48]{};};
struct State{Set zero,bin[26];int own[26],nb;};
struct Solver{
 M B{},base{};vector<V> pts,dual;vector<Set> weak,strong,blue,red;
 vector<array<Set,4>> signc; Set br[4],brunion[16];vector<vector<int8_t>> A,actual;int W,N,sel[26],deg[26]{},dr[26]{},ini;
 long long nodes=0,limit=0,stages[27]{};bool found=false,stop=false;
 V dualof(V x){V y{};for(int i=0;i<6;i++)for(int j=0;j<6;j++)y[i]+=B[i][j]*x[j];for(auto&t:y)t%=7;return y;}
 void put(Set&x,int j){x.v[j/64]|=1ULL<<(j%64);}int has(Set const&x,int j){return (x.v[j/64]>>(j%64))&1;}
 int size(Set const &x){int t=0;for(int w=0;w<W;w++)t+=__builtin_popcountll(x.v[w]);return t;}
 int its(Set const&x,Set const&y){int t=0;for(int w=0;w<W;w++)t+=__builtin_popcountll(x.v[w]&y.v[w]);return t;}
 bool meets(Set const&x,Set const&y){for(int w=0;w<W;w++)if(x.v[w]&y.v[w])return true;return false;}
 int cap(Set const&x,Set const&y,Set&z){int t=0;for(int w=0;w<W;w++)t+=__builtin_popcountll(z.v[w]=x.v[w]&y.v[w]);return t;}
 bool initialize(){
  int paired[6]{};for(int i=0;i<6;i++){pts.push_back(base[i]);dual.push_back(dualof(base[i]));sel[i]=i;}
  for(int i=0;i<6;i++)for(int j=0;j<i;j++){int v=mag(dot(pts[i],dual[j]));if(v==3){paired[i]++;paired[j]++;}if(v==2){deg[i]++;deg[j]++;}if(v==1){dr[i]++;dr[j]++;}}
  state.nb=0;for(int i=0;i<6;i++)if(!paired[i])state.own[state.nb++]=i;
  for(int z=0;z<117649;z++){V p{};int t=z;for(int i=0;i<6;i++){p[i]=t%7;t/=7;}int a=dot(p,dual[0]);if(a!=1&&a!=2)continue;
   int b=dot(p,dual[1]);if(!b||mag(b)==3)continue;V q=dualof(p);if(dot(p,q))continue;
   int sp=-1;bool ok=true;for(int i=2;i<6;i++){int v=mag(dot(p,dual[i]));if(!v||v==3&&(sp>=0||paired[i])){ok=false;break;}if(v==3)sp=i;}
   if(!ok)continue;int k=pts.size();assert(k<3072);pts.push_back(p);dual.push_back(q);
   if(sp<0)put(state.zero,k);else{int i=0;while(state.own[i]!=sp)i++;put(state.bin[i],k);}
   if(a+b==3 && (b==1||b==2))for(int i=0;i<4;i++)if(dot(p,dual[i+2])==2)put(br[i],k);
  }
  N=pts.size();W=(N+63)/64;assert(W<=48);weak.resize(N);strong.resize(N);blue.resize(N);red.resize(N);A.assign(N,vector<int8_t>(N));actual=A;signc.resize(N);for(int v=1;v<16;v++)for(int a=0;a<4;a++)if(v>>a&1)for(int w=0;w<W;w++)brunion[v].v[w]|=br[a].v[w];
  for(int i=0;i<N;i++)for(int j=0;j<i;j++){
   int rr=dot(pts[i],dual[j]),real=rr<=2?rr:rr==3?-4:rr==4?4:rr-7;actual[i][j]=actual[j][i]=real;int v=mag(rr);A[i][j]=A[j][i]=v;if(v==1||v==2){int ix=2*(v-1)+(real<0);put(signc[i][ix],j);put(signc[j][ix],i);}if(!v)continue;
   if(v==3){put(strong[i],j);put(strong[j],i);}else{put(weak[i],j);put(weak[j],i);auto&c=v==1?red:blue;put(c[i],j);put(c[j],i);}
  }return true;
 }
 State state{};

 long long terminalCalls=0,terminalBoxes=0,terminalMates=0;
 bool finalgood(){
  for(int i=0;i<26;i++){int d=0,p=0;for(int j=0;j<26;j++){int x=A[sel[i]][sel[j]];d+=x==2;p+=x==3;}if(d!=14||p!=1)return false;}
  for(int v=1;v<16;v++){int ct=0;for(int j=6;j<26;j++)ct+=has(brunion[v],sel[j]);if(ct<__builtin_popcount(v))return false;}
  for(int i=0;i<26;i++)for(int j=0;j<i;j++)if(A[sel[i]][sel[j]]==3){
   int f=sel[i],g=sel[j],sgn=actual[f][g]>0?1:-1;int p[26],q[26],b=0,l=0;
   for(int a=0;a<26;a++){int v=actual[f][sel[a]],u=actual[g][sel[a]]*sgn;if(v*u<=0)continue;if(abs(v)==2&&abs(u)==2)p[b++]=sel[a];else if(abs(v)+abs(u)==3)q[l++]=sel[a];}
   if(min(b,l)<4)return false;int match[26];fill(match,match+l,-1);int m=0,flag;
   auto aug=[&](auto&& rec,int id)->bool{for(int v=0;v<l;v++){if(flag>>v&1)continue;if(actual[p[id]][q[v]]*(actual[f][p[id]]<0?-1:1)*(actual[f][q[v]]<0?-1:1)!=2)continue;
     flag|=1<<v;if(match[v]==-1||rec(rec,match[v])){match[v]=id;return true;}}return false;};
   for(int a=0;a<b&&m<4;a++){flag=0;m+=aug(aug,a);}if(m<4)return false;
  }return true;
 }
 void terminal(State const&s,int k){
  terminalCalls++;int n=0;int ix[64],m=26-k-s.nb;U ww[64]{},sw[64]{};
  for(int w=0;w<W;w++)for(U bs=s.zero.v[w];bs;bs&=bs-1)ix[n++]=64*w+__builtin_ctzll(bs);
  for(int i=0;i<n;i++)for(int j=0;j<i;j++){int b=A[ix[i]][ix[j]];if(!b)continue;U* z=b==3?sw:ww;z[i]|=1ULL<<j;z[j]|=1ULL<<i;}
  auto tails=[&](auto&&self,U used,int nb,int at)->void{
   terminalMates++;if(found)return;if(!nb){if(finalgood()){found=true;cerr<<"WITNESS";for(int a:sel)cerr<<" "<<a;cerr<<endl;}return;}
   int best=-1,mi=1000000;Set opts;
   for(int b=0;b<s.nb;b++)if(!(used>>b&1)){
    Set op=s.bin[b];for(int i=k;i<at;i++)for(int w=0;w<W;w++)op.v[w]&=weak[sel[i]].v[w];
    int cost=size(op);if(!cost)return;if(cost<mi){mi=cost;best=b;opts=op;}
   }
   for(int i=0;i<at;i++){
    int d=0,r=0;for(int j=0;j<at;j++){int v=A[sel[i]][sel[j]];d+=v==2;r+=v==1;}
    if(d>14||d+nb<14||r>10||r+nb<10)return;
   }
   each(opts,[&](int v){sel[at]=v;self(self,used|(1ULL<<best),nb-1,at+1);});
  };
  auto parts=[&](auto&&self,U alive,int nn,int at)->void{
   terminalBoxes++;if(found)return;if(nn==0){tails(tails,0,s.nb,at);return;}
   while(__builtin_popcountll(alive)>=nn&&!found){
    int i=__builtin_ctzll(alive);alive&=alive-1;U bs=alive&sw[i],nx=alive&ww[i];
    while(bs&&!found){int j=__builtin_ctzll(bs);bs&=bs-1;U nt=nx&ww[j];if(__builtin_popcountll(nt)<nn-2)continue;sel[at]=ix[i];sel[at+1]=ix[j];self(self,nt,nn-2,at+2);}
   }
  };
  parts(parts,n==64?~0ULL:(1ULL<<n)-1,m,k);
 }
 bool valid(State const&s,int k){
  int rem=26-k-s.nb;if(rem<0||size(s.zero)<rem)return false;
  for(int i=0;i<s.nb;i++)if(!size(s.bin[i]))return false;
  for(int i=0;i<k;i++){int b=14-deg[i],r=10-dr[i];if(b<0||r<0)return false;int ib=min(rem,its(s.zero,blue[sel[i]])),ir=min(rem,its(s.zero,red[sel[i]]));
   if(ib+s.nb<b||ir+s.nb<r)return false;
   for(int j=0;j<s.nb&&(ib<b||ir<r);j++){if(ib<b)ib+=meets(s.bin[j],blue[sel[i]]);if(ir<r)ir+=meets(s.bin[j],red[sel[i]]);}
   if(ib<b||ir<r)return false;
  }return true;
 }
 template<class Fn> void each(Set const &m,Fn f){for(int w=0;w<W;w++)for(U bits=m.v[w];bits;bits&=bits-1){if(found||stop)return;f(w*64+__builtin_ctzll(bits));}}
 void add(State const&s,int k,int v,int owner,int todo,int lo){
  if(found||stop)return;State t;t.nb=0;int rem=26-(k+1)-(s.nb+(owner<0?1:-1));
  if(rem<0||cap(s.zero,weak[v],t.zero)<rem)return;
  for(int i=0;i<s.nb;i++)if(i!=owner){if(!cap(s.bin[i],weak[v],t.bin[t.nb]))return;t.own[t.nb++]=s.own[i];}
  if(owner<0){assert(t.nb<26);if(!cap(s.zero,strong[v],t.bin[t.nb]))return;t.own[t.nb++]=v;}
  sel[k]=v;deg[k]=dr[k]=0;for(int i=0;i<k;i++){int a=A[sel[i]][v];deg[k]+=a==2;dr[k]+=a==1;deg[i]+=a==2;dr[i]+=a==1;}
  walk(t,k+1,todo,lo);
  for(int i=0;i<k;i++){int a=A[sel[i]][v];deg[i]-=a==2;dr[i]-=a==1;}
 }
 void walk(State const&s,int k,int todo,int lo){
  if(found||stop)return;nodes++;stages[k]++;if(limit&&nodes>limit){stop=true;return;}
  if(!valid(s,k))return;if(k==26){if(finalgood()){found=true;cerr<<"WITNESS";for(int a:sel)cerr<<" "<<a;cerr<<endl;}return;}

  int best=200000,own=-1;Set target{};int rem=26-k-s.nb;
  for(int i=0;i<s.nb;i++){int ct=size(s.bin[i]);if(ct<best){best=ct;own=i;}}
  auto consider=[&](Set const&q,int need){
   if(need<=0)return true; int c0=its(q,s.zero),ct=c0,avail=min(rem,c0);
   for(int a=0;a<s.nb;a++){int v=its(q,s.bin[a]);ct+=v;avail+=v>0;}
   if(avail<need)return false;if(ct<best){best=ct;own=-1;target=q;}return true;
  };
  // Hall for distinct BR guests associated with the four fixed BBs.
  for(int v=1;v<16;v++){int seen=0;for(int j=6;j<k;j++)seen+=has(brunion[v],sel[j]);
   if(!consider(brunion[v],__builtin_popcount(v)-seen))return;}
  for(int i=0;i<k;i++)if(!consider(blue[sel[i]],14-deg[i])||!consider(red[sel[i]],10-dr[i]))return;
  for(int i=0;i<k;i++)for(int j=0;j<i;j++)if(A[sel[i]][sel[j]]==3){
   int f=sel[i],g=sel[j],flip=actual[f][g]<0;
   for(int role=0;role<2;role++){
    Set q;int ct=0;for(int w=0;w<W;w++){auto F=[&](int a){return signc[f][a].v[w];};auto G=[&](int a){return signc[g][a^flip].v[w];};
     q.v[w]= role==0?(F(2)&G(2))|(F(3)&G(3)):(F(0)&G(2))|(F(1)&G(3))|(F(2)&G(0))|(F(3)&G(1));}
    for(int a=0;a<k;a++)ct+=has(q,sel[a]);
    if(!consider(q,4-ct))return;
   }
  }
  if(k>=8&&size(s.zero)<=56&&rem>=2){terminal(s,k);return;}
  if(own>=0){each(s.bin[own],[&](int v){add(s,k,v,own,0,0);});return;}
  assert(best<200000);State t=s;Set m;cap(t.zero,target,m);
  each(m,[&](int v){t.zero.v[v/64]&=~(1ULL<<(v%64));add(t,k,v,-1,0,0);});
  for(int j=0;j<s.nb;j++){cap(t.bin[j],target,m);
   each(m,[&](int v){t.bin[j].v[v/64]&=~(1ULL<<(v%64));add(t,k,v,j,0,0);});}

 }
};
int main(int ac,char**av){int z,h,r,j=0;while(cin>>z>>h>>r){Solver x;for(auto&v:x.base)for(int&i:v)cin>>i;for(auto&v:x.B)for(int&i:v)cin>>i;
 if(j++<atoi(av[1])||j>atoi(av[2]))continue;x.limit=atoll(av[3]);x.initialize();x.walk(x.state,6,15,0);cout<<j-1<<" "<<z<<" "<<h<<" "<<r<<" "<<x.N<<" "<<x.found<<" "<<x.stop<<" "<<x.nodes<<" "<<x.terminalCalls<<" "<<x.terminalBoxes<<" "<<x.terminalMates;
 for(int k=6;k<=26;k++)cout<<" "<<x.stages[k];cout<<endl;
}}
