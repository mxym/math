#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
U bit(int i){return 1ULL<<i;}int pop(U z){return __builtin_popcountll(z);}int lo(U z){return __builtin_ctzll(z);}
struct Atlas{vector<U>g,w;};
struct Deck{int id,j,t[26];U dom=0,g[26];vector<U>ws;};
map<pair<int,int>,Atlas> m;
int Rt[4][16];int val[4][64];
struct Field{U S,P,N,Nedge;int q;int v[64];};
int idx,n;U all,Ab[64],Fb[64];vector<Deck>side[2];
bool put(U* a,U*f,int u,U on,U off,bool &change){if((on&off)||(on&f[u]&~a[u])||(off&a[u]))return 0;
 U ch=(on|off)&~f[u];if(ch){change=1;f[u]|=ch;a[u]|=on;while(ch){int i=lo(ch);ch&=ch-1;f[i]|=bit(u);if(on&bit(i))a[i]|=bit(u);}}return 1;}
struct Need{int v;U dom;vector<U> vv;}; 

vector<int> ww;long long nleaf=0;
bool run(Deck*x,Deck*y,bool unused,int&pass){
 if((x==nullptr)==(y==nullptr)){pass=5;return true;}Deck*b=x?x:y;
 assert(n==50);bool ch=0;U a[64],f[64];copy(Ab,Ab+n,a);copy(Fb,Fb+n,f);
 for(int j=0;j<26;j++)if(!put(a,f,b->t[j],b->g[j],b->dom&~b->g[j],ch))return false;
 int sg[4][64]={};U dm[4]={};for(int j=0;j<4;j++)for(int k=0;k<16;k++){sg[j][Rt[j][k]]=k<8?1:-1;dm[j]|=bit(Rt[j][k]);}
 U N=0;int ws[64];for(int i=0;i<n;i++){ws[i]=3*(i<2)-pop(a[i]&3)-sg[0][i]-sg[2][i];if(ws[i]<0)N|=bit(i);}
 assert(pop(N)==22);for(int p=0;p<4;p++)assert(pop(a[p])==12);int cells[4]={5,9,6,10};for(int i=0;i<2;i++)for(int j=2;j<4;j++)assert(pop(a[i]&a[j])==1);
 int l=x?1:0,r=l+2;vector<U> dw[3];U dom[3]={b->dom,dm[l],dm[r]};
 dw[0]=b->ws;for(int j=1;j<3;j++)for(int v:ww){U h=0;for(int k=0;k<16;k++)if(v>>k&1)h|=bit(Rt[j==1?l:r][k]);dw[j].push_back(h);}
 int K[4];for(int i=0;i<4;i++)K[i]=0;
 vector<U> ds[54];
 for(int v=0;v<54;v++){
  int pcell=v>=n?cells[v-n]:-1;U on=v<n?a[v]:pcell,no=v<n?(f[v]&~a[v]):(15^pcell);
  U bad[64]={};for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pop(a[i]&a[j]&~(v<n?bit(v):0))>=2-int(bool(a[i]&bit(j)))){bad[i]|=bit(j);bad[j]|=bit(i);}
  auto ok=[&](U h){
   if(pop(h)>14)return false;U z=h;while(z){int j=lo(z);z&=z-1;if(z&bad[j])return false;}
   for(int i=0;i<n;i++)if(i!=v&&pop(a[i]&h)>2-int(bool(h&bit(i))))return false;
   return true;};
  array<vector<U>,3> dd;array<int,3> ord{0,1,2};
  for(int h=0;h<3;h++){
    if(v<n&&(dom[h]&bit(v)))dd[h]={on&dom[h]};else for(U w:dw[h])if(!(w&no)&&(w&on)==(on&dom[h])&&ok(w|on))dd[h].push_back(w);
  }sort(ord.begin(),ord.end(),[&](int i,int j){return dd[i].size()<dd[j].size();});int dv=0;
  function<void(int,U,U)>go=[&](int t,U h,U cov){
   if(t<3){int i=ord[t];U k=dom[i]&cov;for(U z:dd[i])if(!((z^h)&k)&&ok(z|h))go(t+1,z|h,cov|dom[i]);return;}
   if(v<4){int k=0;for(int i=0;i<4;i++)if(cells[i]>>v&1)k|=1<<i;ds[v].push_back(h|((U)k<<n));return;}
   // No extra positive or negative outside the four new negative sites other than known N.
   int wb=(v<n?ws[v]:-1);int wn=4+4*wb+pop(h&15)-pop(h&N);int d[4];for(int p=0;p<4;p++)d[p]=2-int(bool(h&bit(p)))-pop(h&a[p]);
   int pat=0;for(int k=0;k<16;k++){if(pop(k)!=wn||(v>=n&&(k>> (v-n)&1)))continue;bool yes=1;for(int p=0;p<4&&yes;p++){int z=0;for(int c=0;c<4;c++)if(cells[c]>>p&k>>c&1)z++;yes=z==d[p];}if(yes)pat|=1<<k;}
   if(!pat)return;dv|=pat;for(int t=pat;t;t&=t-1){int k=__builtin_ctz(t);ds[v].push_back(h|((U)k<<n));}

  };go(0,on,no|on);
  if(ds[v].empty())return false;
 }

 pass=2;
 for(;;){bool ch=0;
 for(int i=0;i<54;i++)for(int j=0;j<54;j++)if(i!=j){auto&x=ds[i];auto&y=ds[j];int k=0;
  for(U h:x){int link=bool(h&bit(j));if(any_of(y.begin(),y.end(),[&](U z){return bool(z&bit(i))==link&&pop(h&z)<=2-link;}))x[k++]=h;}
  if(k==0)return false;if(k<(int)x.size()){ch=1;x.resize(k);}
 }if(!ch)break;
 }
 pass=5;return true;
}
int main(){ifstream wfile("words");int nw;wfile>>nw;ww.resize(nw);for(auto &z:ww)wfile>>z;ifstream rin("rt");assert(rin);ios::sync_with_stdio(false);int k;cin>>k;for(int b=0;b<k;b++){int id,j,nw;cin>>id>>j;Atlas z;z.g.resize(26);for(U&w:z.g)cin>>w;cin>>nw;z.w.resize(nw);for(U&w:z.w)cin>>w;m[{id,j}]=move(z);}
 int cnt;cin>>cnt;map<int,array<int,9>>stats;for(int b=0;b<cnt;b++){cin>>idx>>n;int ir;rin>>ir;assert(ir==idx);for(auto&r:Rt)for(auto&t:r)rin>>t;all=bit(n)-1;for(int i=0;i<n;i++)cin>>Ab[i];for(int i=0;i<n;i++)cin>>Fb[i];int ty=0;
 for(int j=0;j<2;j++){int nopt;cin>>nopt;side[j].clear();if(nopt)ty++;for(int oc=0;oc<nopt;oc++){Deck o;cin>>o.id>>o.j;
 for(int &i:o.t){cin>>i;o.dom|=bit(i);}auto &z=m.at({o.id,o.j});auto mov=[&](U s){U w=0;while(s){int j=lo(s);s&=s-1;w|=bit(o.t[j]);}return w;};for(int u=0;u<26;u++)o.g[u]=mov(z.g[u]);for(U w:z.w)o.ws.push_back(mov(w));side[j].push_back(move(o));}}
 auto &st=stats[ty];st[0]++;int nh=0;for(int u=0;u<max(1,(int)side[0].size());u++)for(int v=0;v<max(1,(int)side[1].size());v++){int stage=0;
 bool ok=run(side[0].empty()?nullptr:&side[0][u],side[1].empty()?nullptr:&side[1][v],true,stage);st[1+stage]++;if(ok){nh++;cout<<idx<<' '<<u<<' '<<v<<'\n';}}
 if(nh)st[7]++;if(b%100==0)cerr<<b<<" "<<idx<<" b22/22 "<<stats[2][7]<<" configs "<<stats[2][6]<<endl;}
 cerr<<"leaves "<<nleaf<<endl;for(auto [i,a]:stats){cerr<<"type "<<i;for(auto v:a)cerr<<" "<<v;cerr<<endl;}}
