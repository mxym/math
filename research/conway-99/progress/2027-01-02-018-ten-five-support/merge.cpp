#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;typedef __uint128_t W;using Bits=bitset<160>;int pc(int v){return __builtin_popcount(v);}int pw(W v){return __builtin_popcountll(U(v))+__builtin_popcountll(U(v>>64));}
int P=511,N=511*512,A[18],H[5],eff[18][18],nr,T[1200],LM[160],pk[1<<18],idx[1<<18],sg[5],first_sol=1;
Bits quota1,qb[1200];vector<int> tb[160],rows;vector<int> inside[1<<18];int nlab;struct State{Bits once,full;};
bool add(State&v,int h){if((v.full&qb[h]).any())return false;v.full|=qb[h]&(v.once|quota1);v.once|=qb[h];return true;}
struct Chart{array<int,8> f;vector<array<int,4>> g;Bits units;};struct Gp{pair<int,int> hs;vector<Chart> cs;};
vector<Gp> groups[5];vector<int> marked,used;vector<char> sel;
bool mark(int h,State&s){if(sel[h])return true; if(!add(s,h))return false;for(int k:marked)if(pc(T[k]&T[h])>2)return false;marked.push_back(h);sel[h]=1;return true;}
void back(int n){while((int)marked.size()>n){sel[marked.back()]=0;marked.pop_back();}}
long long batches=0,nd=0,nfc=0,nj=0,vis=0,npool=0;int cas;
struct Name{W a,b;int ci;};vector<Name>C[5];array<Name,5>sol;
int orn[5];
bool allowed(int i,Name x,int j,Name y){
 int meet=H[i]&H[j],p=pc(P&meet),n=pc(N&meet),u=pw(x.a&y.a),v=pw(x.b&y.b),r=pw(x.a&y.b),s=pw(x.b&y.a);
 if(max(r,s)>1)return false;int t=p+n+u+v-r-s;if(t!=1&&t!=2&&t!=4)return false;
 if(t<4&&u+v)return false;if(t==4&&(p+u!=2||n+v!=2||r+s||max(u,v)>1))return false;
 return true;
}
int foot[112],ifoot[1<<18];array<W,112> twin; // every distinct single has one or two possible names
bool finalphysical();
bool namewalk(int d){
 if(d==5){nj++;return finalphysical();}
 int i=orn[d];
 for(auto x:C[i]){
  bool ok=1;for(int j=0;j<d;j++)if(!allowed(i,x,orn[j],sol[orn[j]])){ok=0;break;}
  if(ok){sol[i]=x;if(namewalk(d+1))return true;}
 }return false;
}
void finaldeck(State st){
 nd++;for(int j=0;j<5;j++){bool ok=false;for(auto&c:groups[j][sg[j]].cs)if((c.units&st.full).none()){ok=true;break;}if(!ok)return;}
 nfc++;int V=0; for(int h:marked){int m=T[h];ifoot[m]=V;foot[V]=m;twin[V++]=0;}
 for(int pp=0;pp<9;pp++)for(int qq=9;qq<18;qq++){int f=(1<<pp)|(1<<qq),i=idx[f],k=eff[pp][qq]-int(st.once[i])-int(st.full[i]&&!quota1[i]);if(!eff[pp][qq]||!k)continue;assert(k==1||k==2);ifoot[f]=V;foot[V]=f;twin[V]=k==2?W(1)<<(V+1):0;V++;if(k==2){foot[V]=f;twin[V++]=0;}}
 for(int j=0;j<5;j++){
  C[j].clear();auto &G=groups[j][sg[j]].cs;
  for(int ci=0;ci<G.size();ci++){auto&c=G[ci];if((c.units&st.full).any())continue;
   vector<pair<W,W>>lst(1);for(int i=0;i<8;i++){int n=ifoot[c.f[i]];W b=W(1)<<n,bt=twin[n];int sz=lst.size();for(int u=0;u<sz;u++){auto pq=lst[u];auto &p=i<4?pq.first:pq.second;if(bt){p|=bt;lst.push_back(pq);p^=bt;}p|=b;lst[u]=pq;}}
   for(auto [a,b]:lst)C[j].push_back({a,b,ci});
  }
 }
 iota(orn,orn+5,0);sort(orn,orn+5,[](int i,int j){return C[i].size()<C[j].size();});
 if(namewalk(0)){cerr<<"UNRESOLVED "<<cas<<endl;exit(3);}
}
int low[160];
bool advance(int r,int h,const State&st){if(sel[h]||h<=low[r]||(st.full&qb[h]).any())return false;for(int j:marked)if(pc(T[h]&T[j])>2)return false;return true;}
void extend(State st){
 vis++;int ix=-1,mn=10000;for(int r:rows){if(st.full[r])continue;int n=0;for(auto h:tb[r])if(advance(r,h,st))if(++n>=mn)break;if(n<mn){ix=r;mn=n;if(!n)return;}}
 if(ix<0){finaldeck(st);return;}
 int old=low[ix];for(auto h:tb[ix])if(advance(ix,h,st)){State cur=st;int sz=marked.size();if(!mark(h,cur))abort();low[ix]=h;extend(cur);low[ix]=old;back(sz);}
}
void high(int d,State st){
 if(d==5){batches++;if(batches%10000==0)cerr<<"b "<<batches<<" v "<<vis<<" d "<<nd<<" c "<<nfc<<" j "<<nj<<endl;extend(st);return;}
 int j=d;for(int gi=0;gi<groups[j].size();gi++){auto&g=groups[j][gi];State cur=st;int n=marked.size();auto [a,b]=g.hs;
  if(a>=0&&(!mark(a,cur)||!mark(b,cur))){back(n);continue;}
  sg[j]=gi;bool ok=1;for(int i=0;i<=d;i++){bool good=false;for(auto&c:groups[i][sg[i]].cs)if((cur.full&c.units).none()){good=true;break;}if(!good){ok=0;break;}}
  if(ok)high(d+1,cur);back(n);
 }
}
struct Core{U A[62],non[62];int sz;
 bool add(int i,int j,bool e){U bi=1ULL<<i,bj=1ULL<<j;if(e){if(non[i]&bj)return false;A[i]|=bj;A[j]|=bi;}
 else{if(A[i]&bj)return false;non[i]|=bj;non[j]|=bi;}return true;}
};
using Fields=array<pair<U,U>,16>;
bool coreok(Core&c,const Fields&S){
 for(int x=0;x<c.sz;x++){
  if(__builtin_popcountll(c.A[x])>14)return false;
  for(int y=0;y<x;y++)if(__builtin_popcountll(c.A[x]&c.A[y])>2-int(c.A[x]>>y&1))return false;
 }
 for(int k=0;k<10;k++){auto [p,m]=S[k];int mx=k<5?2:3,tp=0;U hi=0;
  for(int x=0;x<c.sz;x++){int a=__builtin_popcountll(c.A[x]&p),b=__builtin_popcountll(c.A[x]&m),sg=(p>>x&1)-(m>>x&1),up=__builtin_popcountll(p&~c.non[x]&~(1ULL<<x)),un=__builtin_popcountll(m&~c.non[x]&~(1ULL<<x));if(b>up+4*sg||a>un-4*sg)return false;
   if(!sg){if(max(a,b)>mx)return false;if(max(a,b)==mx){tp++;hi|=1ULL<<x;}}else if(sg>0?a>0||b>4:b>0||a>4)return false;
  }
  if(k>=5&&tp>1)return false;if(k<5)for(U z=hi;z;z&=z-1)if(c.A[__builtin_ctzll(z)]&hi)return false;
 }
 return true;
}
long long extra=0;bool finalphysical(){
 Core C{};int nn[112];memset(nn,-1,sizeof(nn));C.sz=18;for(int i=0;i<18;i++){C.A[i]=A[i];C.non[i]=((1<<18)-1)^A[i];}
 Fields fs{};int mapq[5][8],seq[5];vector<array<int,4>>opts[5];
 for(int i=0;i<5;i++){
  auto n=sol[i];auto &c=groups[i][sg[i]].cs[n.ci];U u=H[i]&P,v=H[i]&N;
  for(int t=0;t<8;t++){int b=ifoot[c.f[t]];if(!(((t<4?n.a:n.b)>>b)&1))b++;
   if(nn[b]<0){int id=nn[b]=C.sz++;for(int a=0;a<18;a++)if(!C.add(a,id,(c.f[t]>>a)&1))abort();}
   mapq[i][t]=nn[b];(t<4?u:v)|=1ULL<<nn[b];}
  fs[i]={u,v};fs[i+5]={U(P^(u&P))|(v&~U((1<<18)-1)),U(N^(v&N))|(u&~U((1<<18)-1))};opts[i]=c.g;
 }
 for(int i=0;i<10;i++)for(U v:{fs[i].first,fs[i].second})for(U u=v;u;u&=u-1){int a=__builtin_ctzll(u);for(U vv=u&(u-1);vv;vv&=vv-1)if(!C.add(a,__builtin_ctzll(vv),0))return false;}
 for(int i=1;i<5;i++)for(int j=0;j<i;j++){
  auto [p,m]=fs[i];auto [p2,m2]=fs[j];int t=2+__builtin_popcountll(p&p2)+__builtin_popcountll(m&m2)-__builtin_popcountll(m&p2)-__builtin_popcountll(p&m2);
  if(t==6){for(U v=p&p2;v;v&=v-1)for(U w=m&m2;w;w&=w-1)if(!C.add(__builtin_ctzll(v),__builtin_ctzll(w),1))return false;}
  if((m&p2)&&(p&m2)){if(!C.add(__builtin_ctzll(m&p2),__builtin_ctzll(p&m2),1))return false;}
 }
 iota(seq,seq+5,0);sort(seq,seq+5,[&](int i,int j){return opts[i].size()<opts[j].size();});
 function<bool(int,const Core&)> dfs=[&](int k,const Core&T){
  if(k==5){extra++;return true;}
  int i=seq[k];for(auto g:opts[i]){Core c=T;bool ok=1;for(int s=0;s<4;s++)for(int u=0;u<4;u++)if(!c.add(mapq[i][s],mapq[i][u+4],(g[s]>>u)&1))ok=0;
   if(ok&&coreok(c,fs)&&dfs(k+1,c))return true;
  }return false;
 };
 return dfs(0,C);
}

int main(int argc,char**argv){cin>>cas>>nr;for(int&i:A)cin>>i;for(int i=0;i<nr;i++){cin>>T[i];pk[T[i]]=i;}sel.assign(nr,0);memset(low,-1,sizeof(low));
 State init;
 for(int i=0;i<18;i++)for(int j=i+1;j<18;j++){int m=(1<<i)|(1<<j),n=nlab++;LM[n]=m;idx[m]=n;int e=2-((A[i]>>j)&1)-pc(A[i]&A[j]);eff[i][j]=e;if(e<0)abort();if(e==1)quota1.set(n);if(!e)init.full.set(n);if(j<9&&e>0)rows.push_back(n);}
 for(int h=0;h<nr;h++){for(int j=0;j<nlab;j++)if((LM[j]&T[h])==LM[j])qb[h].set(j);tb[idx[T[h]&P]].push_back(h);}
 for(int i=0;i<5;i++){int num;cin>>H[i]>>num;map<pair<int,int>,map<array<int,8>,vector<array<int,4>>>>mp;
  for(int j=0;j<num;j++){array<int,8>f;array<int,4>g;for(int&m:f)cin>>m;for(int&m:g)cin>>m;pair<int,int>hs(-1,-1);for(int z=0;z<8;z++)if(pc(f[z])==4)(z<4?hs.first:hs.second)=pk[f[z]];for(int v:f)if(pc(v)==4)assert(T[pk[v]]==v);mp[hs][f].push_back(g);}
  for(auto&[ab,t]:mp){Gp group;group.hs=ab;for(auto&[f,g]:t){Chart c{f,g};for(int m:f)if(pc(m)==2)c.units.set(idx[m]);group.cs.push_back(c);}groups[i].push_back(group);}
 }
 high(0,init);cout<<"CLOSED "<<cas<<" batches "<<batches<<" visit "<<vis<<" decks "<<nd<<" local "<<nfc<<" named "<<nj<<endl;
}
