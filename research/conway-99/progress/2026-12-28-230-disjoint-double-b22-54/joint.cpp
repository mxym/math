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
int dp4[64];long long Leaves=0,Quads=0,Wired=0;function<bool(array<U,4>)> finish;
bool solve(array<vector<U>,4> v){U A=(1UL<<(n-4))-1;bool change;do{change=0;U le[4],hi[4],no[4]={},yes[4]={};
 for(int k=0;k<4;k++){if(v[k].empty())return 0;le[k]=A;hi[k]=0;for(U x:v[k]){le[k]&=x;hi[k]|=x;}}
 for(int i=0;i<n-4;i++){if(!dp4[i])return 0;int l=0,h=0,lc=15,hc=0;for(int k=0;k<4;k++){l|=((le[k]>>i)&1)<<k;h|=((hi[k]>>i)&1)<<k;}
 bool ok=0;for(int j=dp4[i];j;j&=j-1){int w=__builtin_ctz(j);if((w&l)==l && !(w&~h)){ok=1;lc&=w;hc|=w;}}
 if(!ok)return 0;for(int k=0;k<4;k++){if(lc>>k&1)yes[k]|=1UL<<i;if(!(hc>>k&1))no[k]|=1UL<<i;}}
 for(int k=0;k<4;k++){int j=0;for(U w:v[k])if((w&yes[k])==yes[k]&&!(w&no[k]))v[k][j++]=w;if(j<(int)v[k].size()){change=1;v[k].resize(j);}}
 }while(change);
 int k=-1;for(int i=0;i<4;i++)if(v[i].size()>1&&(k<0||v[i].size()<v[k].size()))k=i;
 if(k<0){array<U,4>q;for(int i=0;i<4;i++)q[i]=v[i][0];Leaves++;return finish(q);}
 vector<U>try0=v[k];for(U z:try0){v[k]={z};if(solve(v))return 1;}return 0;}

bool run(Deck*x,Deck*y, bool arc,int&pass){
 U a[64],f[64];copy(Ab,Ab+n,a);copy(Fb,Fb+n,f);bool ch=0;vector<Need>ds;
 for(Deck*b:{x,y})if(b)for(int j=0;j<26;j++)if(!put(a,f,b->t[j],b->g[j],b->dom&~b->g[j],ch))return 0;
 pass=1;
 for(Deck*b:{x,y})if(b)for(int u=0;u<n;u++)if(!(b->dom&bit(u))){U on=a[u]&b->dom,ky=f[u]&b->dom;Need t{u,b->dom,{}};
 for(U w:b->ws)if((w&ky)==on)t.vv.push_back(w);if(t.vv.empty())return 0;ds.push_back(move(t));}
 pass=2;
 for(;;){ch=0;
 for(int u=0;u<n;u++){if(pop(a[u])>14)return 0;
 for(int v=0;v<u;v++){
 int c=pop(a[u]&a[v]);bool edge=a[u]&bit(v);if(c>2-int(edge))return 0;
 if(c==2&&!edge && !put(a,f,u,0,bit(v),ch))return 0;
 if(c==2-int(edge)){if(!put(a,f,u,0,a[v]&~a[u]&~bit(u),ch))return 0;if(!put(a,f,v,0,a[u]&~a[v]&~bit(v),ch))return 0;}
 }}
 for(auto&t:ds){int u=t.v;U on=a[u]&t.dom,ky=f[u]&t.dom,common=t.dom,un=0,out=a[u]&~t.dom;int k=0;
 for(U w:t.vv){if((w&ky)!=on)continue;U bound=out|w;if(pop(bound)>14)continue;bool ok=true;
 for(int v=0;v<n&&ok;v++)if(u!=v && pop(bound&a[v])>2-int(bool(bound&bit(v))))ok=false;if(!ok)continue;t.vv[k++]=w;common&=w;un|=w;}
 if(!k)return 0;t.vv.resize(k);if(!put(a,f,u,common,t.dom&~un,ch))return 0;}
 if(ch)continue;
 if(arc){for(int it=0;it<(int)ds.size();it++)for(int jt=0;jt<(int)ds.size();jt++)if(it!=jt){
 auto&t=ds[it];auto&s=ds[jt];int u=t.v,v=s.v;U A=a[u]&~t.dom,B=a[v]&~s.dom,join=t.dom&s.dom;int k=0;
 for(U w:t.vv){bool ok=0;U H=A|w;for(U z:s.vv){if(u==v){ok=(((w^z)&join)==0);}else{U J=B|z;if((t.dom&bit(v))&&(s.dom&bit(u))&&bool(w&bit(v))!=bool(z&bit(u)))continue;
 int e=bool((H&bit(v))||(J&bit(u)));ok=pop(H&J)<=2-e;}if(ok)break;}if(ok)t.vv[k++]=w;}
 if(!k)return 0;if(k<(int)t.vv.size()){t.vv.resize(k);ch=1;}
 }}
 if(!ch)break;
 }
 pass=3;
 if(!x||!y){pass=5;return 1;}assert(n==46);for(int p=0;p<4;p++)assert(pop(a[p])==10);
 
 vector<Field> ef;for(int j=0;j<4;j++){fill_n(val[j],n,0);for(int t=0;t<16;t++)val[j][Rt[j][t]]=(t<8)?1:-1;}
 auto addfield=[&](U S,int j,int k,int sg,int sg2,int q){
  Field e{}; e.S=S;e.q=q;
  for(int i=0;i<n;i++){
   int d=sg*val[j][i]+sg2*val[k][i]+3*int(bool(S&bit(i)))-pop(a[i]&S);e.v[i]=d;
   if(d==1)e.P|=bit(i);if(d<0)e.N|=bit(i);
  }
  assert(pop(e.P)==(q==2?4:(q==0?6:7)));if(q==0)e.q=1;
  for(int i=0;i<n;i++)if((e.N&bit(i))&&(a[i]&e.N))e.Nedge|=bit(i);ef.push_back(e);};
 addfield(3,0,2,-1,-1,2);addfield(bit(4),0,1,-1,-1,1);addfield(bit(5),2,3,-1,-1,1);
 for(int j=0;j<2;j++){U neg=0,pos=0,nn=0;for(int i=0;i<n;i++){if(val[j][i]==-1&&val[j+2][i]==-1)nn|=bit(i);int d=val[j][i]-val[j+2][i];if(d==2)pos|=bit(i);if(d==-2)neg|=bit(i);}
 assert(pop(nn)==2&&pop(pos)==1&&pop(neg)==1);addfield(nn,j,j+2,1,1,2);addfield(pos,j,j+2,-1,1,0);addfield(neg,j,j+2,1,-1,0);}
 auto okfield=[&](U h,int who){
  for(auto&e:ef){int d=(who<0)?-pop(h&e.S):e.v[who]-pop((h&~a[who])&e.S);
  if(d< -1||d>1)return false;int g=pop(h&e.P);int m=g+2*e.q+4*d;
  if(m<pop(h&e.N))return false;if(d<0){if(e.q==1&&m>2)return false;
   U z=h&e.Nedge;while(z){int t=lo(z);z&=z-1;if(a[t]&h&e.N)return false;}}}return true;};

 int M[4]={5,9,6,10};
 auto pat=[&](U h,int i,int forbidden){int ok=0;int d[4];for(int p=0;p<4;p++)d[p]=2-int(bool(h&bit(p)))-pop(h&a[p]);int wn=4*(i<0?-1:ef[0].v[i])+4+pop(h&15)-pop(h&ef[0].N);for(int k=0;k<16;k++){if((k&forbidden)||pop(k)!=wn)continue;bool yes=1;for(int p=0;p<4&&yes;p++){int z=0;for(int j=0;j<4;j++)if(M[j]>>p&k>>j&1)z++;yes=(z==d[p]);}if(yes)ok|=1U<<k;}return ok;};assert(pop(ef[0].N)==18);for(int i=0;i<2;i++)for(int j=2;j<4;j++)assert(!(a[i]&a[j]));
 for(int v=4;v<n;v++){vector<U> H;auto it=find_if(ds.begin(),ds.end(),[&](auto&d){return d.v==v;});
 if(it==ds.end())H={a[v]};else for(U h:it->vv)H.push_back(h|a[v]);
 int ok=0;for(U h:H){if(!okfield(h,v))continue;ok|=pat(h,v,0);}dp4[v-4]=ok;if(!ok)return 0;}
 pass=4;U c=x->dom&y->dom;unordered_map<U,vector<U>>by;for(U h:y->ws)if(pop(h&15)==2)by[h&c].push_back(h);vector<U> wc[4];
 for(U u:x->ws)if(pop(u&15)==2)for(U z:by[u&c]){U w=u|z;int cl=find(M,M+4,(int)(w&15))-M;if(cl==4||!okfield(w,-1)||!pat(w,-1,1<<cl))continue;bool ok=1;
 for(int i=0;i<n&&ok;i++)if(pop(a[i]&w)>2-int(bool(w&bit(i))))ok=0;if(ok)wc[cl].push_back(w);}
 array<map<U,vector<pair<U,U>>>,4> pays;array<vector<U>,4> opt;
 for(int j=0;j<4;j++){auto&pool=wc[j];auto&o=opt[j];for(int h=0;h<(int)pool.size();h++)for(int k=0;k<h;k++)if((pool[k]&pool[h])==(U)M[j]){U z=(pool[k]|pool[h])>>4;o.push_back(z);pays[j][z].push_back({pool[k],pool[h]});}
 sort(o.begin(),o.end());o.erase(unique(o.begin(),o.end()),o.end());}
 
 finish=[&](array<U,4> cov){array<U,8>H;
 auto valid54=[&](const array<int,8>&E){
  U aa[64],ff[64],ex[64]={};for(int i=0;i<8;i++){aa[n+i]=H[i]|((U)E[i]<<n);ff[n+i]=bit(n+8)-1;U t=H[i];while(t){int j=lo(t);t&=t-1;ex[j]|=bit(n+i);}}
  U extra=((1UL<<8)-1)<<n;
  for(int i=0;i<n;i++){aa[i]=a[i]|ex[i];ff[i]=f[i]|extra;}bool ch=false;
  auto possible=[&](int who,U r){if(pop(r)>14)return false;
   for(int j=0;j<n+8;j++)if(j!=who){int com=pop(r&aa[j]),wc=2-int(bool(r&bit(j)));if(com>wc || (j<4&&com!=wc))return false;}return true;};
  for(int i=n;i<n+8;i++)if(!possible(i,aa[i]))return false;
  auto dd=ds;
  for(;;){bool ch=false;
   for(int u=0;u<n+8;u++){if(pop(aa[u])>14)return false;for(int v=0;v<u;v++){int co=pop(aa[u]&aa[v]);int want=2-int(bool(aa[u]&bit(v)));if(co>want)return false;if(co==2&&!put(aa,ff,u,0,bit(v),ch))return false;
    if(co==want){if(!put(aa,ff,u,0,aa[v]&~aa[u]&~bit(u),ch)||!put(aa,ff,v,0,aa[u]&~aa[v]&~bit(v),ch))return false;}
   }}
   for(auto&t:dd){int u=t.v;U on=aa[u]&t.dom,ky=ff[u]&t.dom,common=t.dom,un=0,out=aa[u]&~t.dom;int k=0;
    for(U w:t.vv){if((w&ky)!=on)continue;U r=w|out;if(!possible(u,r))continue;int d=ef[0].v[u],dp=pop(r&15);
     if(pop(r&ef[0].N)+pop(r&extra)!=4+4*d+dp)continue;
     t.vv[k++]=w;common&=w;un|=w;}
    if(!k)return false;t.vv.resize(k);if(!put(aa,ff,u,common,t.dom&~un,ch))return false;
   }
   if(ch)continue;
   for(int it=0;it<(int)dd.size();it++)for(int jt=0;jt<(int)dd.size();jt++)if(it!=jt){
    auto&t=dd[it];auto&s=dd[jt];int u=t.v,v=s.v;U A=aa[u]&~t.dom,B=aa[v]&~s.dom;int k=0;
    for(U w:t.vv){U h=A|w;bool ok=0;for(U z:s.vv){U jj=B|z;
     if((t.dom&bit(v))&&(s.dom&bit(u))&&bool(w&bit(v))!=bool(z&bit(u)))continue;
     ok=pop(h&jj)<=2-int(bool((h&bit(v))||(jj&bit(u))));if(ok)break;}if(ok)t.vv[k++]=w;}
    if(!k)return false;if(k<(int)t.vv.size()){ch=1;t.vv.resize(k);}
   }if(!ch)break;
  }return true;};
 function<bool(int)> psite=[&](int at){if(at<4){for(auto pr:pays[at][cov[at]]){U x=pr.first,y=pr.second;bool ok=1;for(int i=0;i<2*at;i++)if(pop(H[i]&x)>2||pop(H[i]&y)>2)ok=0;if(!ok)continue;H[at*2]=x;H[at*2+1]=y;if(psite(at+1))return true;}return false;}
  Quads++;array<vector<int>,8> opts;for(int i=0;i<8;i++){int pp=pat(H[i],-1,1<<(i/2)),allowed=0;
   for(int j=0;j<8;j++)if(i/2!=j/2&&pop(H[i]&H[j])<2)allowed|=1<<j;
   for(int m=0;m<256;m++)if(!(m&~allowed)&&!(m&(m>>1)&85)){int a=0;for(int j=0;j<4;j++)if(m&(3<<(2*j)))a|=1<<j;if(pp>>a&1)opts[i].push_back(m);}
   if(opts[i].empty())return false;}
  array<int,8>E{};function<bool(int)>wire=[&](int i){if(i==8){Wired++;return valid54(E);}for(int m:opts[i]){bool ok=1;for(int j=0;j<i;j++)if((m>>j&1)!=(E[j]>>i&1)||pop(H[i]&H[j])+pop(m&E[j])>2-(m>>j&1)){ok=0;break;}if(!ok)continue;E[i]=m;if(wire(i+1))return true;}return false;};return wire(0);};
 return psite(0);};
if(!solve(opt))return 0;pass=5;return 1;
}
int main(){ifstream rin("rt");assert(rin);ios::sync_with_stdio(false);int k;cin>>k;for(int b=0;b<k;b++){int id,j,nw;cin>>id>>j;Atlas z;z.g.resize(26);for(U&w:z.g)cin>>w;cin>>nw;z.w.resize(nw);for(U&w:z.w)cin>>w;m[{id,j}]=move(z);}
 int cnt;cin>>cnt;map<int,array<int,9>>stats;for(int b=0;b<cnt;b++){cin>>idx>>n;int ir;rin>>ir;assert(ir==idx);for(auto&r:Rt)for(auto&t:r)rin>>t;all=bit(n)-1;for(int i=0;i<n;i++)cin>>Ab[i];for(int i=0;i<n;i++)cin>>Fb[i];int ty=0;
 for(int j=0;j<2;j++){int nopt;cin>>nopt;side[j].clear();if(nopt)ty++;for(int oc=0;oc<nopt;oc++){Deck o;cin>>o.id>>o.j;
 for(int &i:o.t){cin>>i;o.dom|=bit(i);}auto &z=m.at({o.id,o.j});auto mov=[&](U s){U w=0;while(s){int j=lo(s);s&=s-1;w|=bit(o.t[j]);}return w;};for(int u=0;u<26;u++)o.g[u]=mov(z.g[u]);for(U w:z.w)o.ws.push_back(mov(w));side[j].push_back(move(o));}}
 auto &st=stats[ty];st[0]++;int nh=0;for(int u=0;u<max(1,(int)side[0].size());u++)for(int v=0;v<max(1,(int)side[1].size());v++){int stage=0;
 bool ok=run(side[0].empty()?nullptr:&side[0][u],side[1].empty()?nullptr:&side[1][v],true,stage);st[1+stage]++;if(ok){nh++;cout<<idx<<' '<<u<<' '<<v<<'\n';}}
 if(nh)st[7]++;if(b%100==0)cerr<<b<<" "<<idx<<" b22/22 "<<stats[2][7]<<" configs "<<stats[2][6]<<endl;}
 cerr<<"Leaves "<<Leaves<<" tuples "<<Quads<<" wired "<<Wired<<endl;for(auto [i,a]:stats){cerr<<"type "<<i;for(auto v:a)cerr<<" "<<v;cerr<<endl;}}
