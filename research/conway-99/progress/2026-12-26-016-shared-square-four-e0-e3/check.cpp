#include "gram.hpp"
#include <memory>
#include <algorithm>
#include <array>
#include <iostream>
#include <fstream>
#include <vector>
#include <unordered_set>
#include <cstdint>
#include <cstring>
using namespace std;using U=__uint128_t;int uidx(U x){return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));}using V=vector<int>;int pc(U x){return __builtin_popcountll(uint64_t(x))+__builtin_popcountll(uint64_t(x>>64));}int bit(int i){return 1<<i;}
const int VV=28,K=24;array<int,28> mask0{},fixedN{},signF{},signG{},fs{},gs{};int Cmask,FI,GI,FP,GP;array<int,24> idv,side;vector<int>d[K],h[K];vector<vector<U>> co[K];unsigned long long nsearch,nsol;int capsol;int topv=0; int eparm=0,c0L=9,c0R=9,hsum=0;ofstream output;
array<int,16> adj;vector<int> tr(int p,int q,int r,int offset){vector<int> x(16);x[p]=0;x[q]=1;x[r]=2;int y=offset;for(int i=0;i<16;i++)if(i!=p&&i!=q&&i!=r)x[i]=y++;return x;}
void adddeck(vector<int> v,int s){int mk=0,pos=0;for(int i=0;i<16;i++){mk|=bit(v[i]);if(i<8)pos|=bit(v[i]);for(int j=0;j<16;j++)if(adj[i]&bit(j))fixedN[v[i]]|=bit(v[j]);}if(s==0)FI=mk,FP=pos;else GI=mk,GP=pos;}
int sgn(int p,int s){int m=s?GI:FI;int pp=s?GP:FP;return (m&bit(p))?(pp&bit(p)?1:-1):0;}
int sh[2][4];void make(){
 Cmask=15;int R[8]={53,77,83,106,154,166,169,212};for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(R[i]&bit(j))adj[i]|=bit(8+j),adj[8+j]|=bit(i);
 for(int k=0;k<2;k++){V vv(16,-1); for(int j=0;j<4;j++)vv[sh[k][j]]=j;int d=k?16:4;for(int i=0;i<16;i++)if(vv[i]<0)vv[i]=d++;adddeck(vv,k);}
 int e=0;for(int j=0;j<4;j++)e+=pc(fixedN[j]&Cmask);hsum=16-e+2*eparm;
 for(int v=4;v<28;v++){int k=v-4;signed int S=(v<16)?0:1;side[k]=S;idv[k]=v;int own=S?GI:FI,other=S?FI:GI,op=S?FP:GP,om=other^op;
  V pos,neg;for(int a=0;a<28;a++)if(other&bit(a))((op&bit(a))?pos:neg).push_back(a);
  for(int pm=0;pm<256;pm++)for(int nm=0;nm<256;nm++)if(pc(pm)==pc(nm)&&pc(pm)<=2){int m=0;for(int j=0;j<8;j++){if(pm&bit(j))m|=bit(pos[j]);if(nm&bit(j))m|=bit(neg[j]);}if((m&Cmask)!=(fixedN[v]&Cmask))continue; if(pc(m & ~Cmask & (sgn(v,S)>0?om:op))>(eparm?1:0))continue;
   // necessary external word for other full deck, actual support common neighbors of old pair.
   bool ok=true;for(int a:pos)for(int b:pos)if(a<b&&(m&bit(a))&&(m&bit(b))&&pc(fixedN[a]&fixedN[b]&other)>=2)ok=false;
   for(int a:neg)for(int b:neg)if(a<b&&(m&bit(a))&&(m&bit(b))&&pc(fixedN[a]&fixedN[b]&other)>=2)ok=false;
   for(int a=0;a<28;a++)if((other&bit(a))&&pc(m&fixedN[a]&other)>2-bool(m&bit(a)))ok=false;
   if(!ok)continue;
   int full=fixedN[v]|m;
   for(int c=0;c<4;c++)if(pc(full&fixedN[c])>2-bool(full&bit(c)))ok=false;
   if(ok)d[k].push_back(full),h[k].push_back(pc(pm));
  }
  if(d[k].size()>127){cerr<<"dom >63 "<<k<<" "<<d[k].size()<<endl;exit(1);}
 }
 for(int i=0;i<K;i++){co[i].resize(K);for(int j=0;j<K;j++)if(i!=j){int p=idv[i],q=idv[j];for(int u=0;u<(int)d[i].size();u++){auto a=d[i][u];U res=0;for(int w=0;w<(int)d[j].size();w++){auto b=d[j][w];bool ed=a&bit(q);if(ed!=bool(b&bit(p)))continue;if(pc(a&b)>2-ed)continue;
   if(side[i]==side[j]&&h[i][u]==2&&h[j][w]==2&&ed)continue;
   res|=U(1)<<w;
  }co[i][j].push_back(res);}}}
}
#include <bitset>
#include <unordered_map>
using B1820=bitset<1820>;
unordered_map<int,array<B1820,3>> mapp[2];B1820 all1820;
void mkmap(){
 for(int s=0;s<2;s++){int F=s?GI:FI,P=s?GP:FP,N=F^P;V pp,nn;for(int a=0;a<28;a++)for(int b=0;b<a;b++)if((bit(a)&F)&&(bit(b)&F)&&pc(fixedN[a]&fixedN[b]&F)==1){if((bit(a)&P)&&(bit(b)&P))pp.push_back(bit(a)|bit(b));if((bit(a)&N)&&(bit(b)&N))nn.push_back(bit(a)|bit(b));}int k=0,V8[]={0,1,2,3,4,5,6,7};
 do{int us[8];bool ok=true;for(int j=0;j<8&&ok;j++){int u=us[j]=pp[j]|nn[V8[j]];for(int a=0;a<28;a++)if((bit(a)&F)&&pc(fixedN[a]&F&u)>2-bool(bit(a)&u))ok=false;}
 if(!ok)continue;vector<pair<int,int>> stocks;
 for(int w:us)stocks.push_back({w,1});
 for(int a=0;a<28;a++)if(P&bit(a))for(int b=0;b<28;b++)if(N&bit(b)){int u=bit(a)|bit(b),qty=2-bool(fixedN[a]&bit(b));for(int z:us)qty-=((z&u)==u);if(qty<0){ok=false;break;}stocks.push_back({u,qty});}
 if(!ok)continue;for(auto [u,n]:stocks)for(int kk=1;kk<=n;kk++)mapp[s][u][kk].set(k);k++;
 }while(next_permutation(V8,V8+8));if(k!=1820)abort();}
 all1820.set();
}

vector<int> sampleWords;
inline void mkwords(){vector<vector<int>> mm;for(int k=0;k<2;k++){vector<int> v;int F=(k?GI:FI),P=(k?GP:FP),N=F^P;for(int i=F;;i=(i-1)&F){if(pc(i&P)==pc(i&N)&&pc(i)<=4){bool ok=true;for(int j=0;j<28;j++)if((F&bit(j))&&(pc(fixedN[j]&F&i)>2-bool(i&bit(j))))ok=false;for(int u=i;u;u&=u-1)for(int w=i;w;w&=w-1){int a=__builtin_ctz(u),b=__builtin_ctz(w);if(a<b&&pc(fixedN[a]&fixedN[b]&F)>=2-bool(fixedN[a]&bit(b)))ok=false;}if(ok)v.push_back(i);}if(i==0)break;}mm.push_back(v);}
for(int a:mm[0])for(int b:mm[1])if(!((a^b)&15))sampleWords.push_back(a|b);}
long long ntest=0,kept=0;int maxout=50000;array<long long,6> why{}; long long visits=0;int maxdep=0;
int scoreouter(array<int,28>&A){int HF[2]={},ZF[2]={};int ever=0;array<int,28>dead{},must{};for(int sl=0;sl<2;sl++){int p=sl?GP:FP,vv=sl?GI:FI;for(int j=0;j<28;j++)if(!(vv&bit(j))){int h=pc(A[j]&p);if(h==0)ZF[sl]|=bit(j);if(h==2)HF[sl]|=bit(j);}
 int b=ZF[sl];while(b){int fresh=b&-b,comp=0;while(fresh){int v=__builtin_ctz(fresh);fresh&=fresh-1;comp|=bit(v);fresh|=A[v]&b&~comp;}int ne=0;for(int r=comp;r;r&=r-1)ne+=pc(A[__builtin_ctz(r)]&comp);/* blind forest not needed */b^=comp;}}
for(int j=0;j<28;j++)for(int k=0;k<28;k++)if(j!=k){int rr=2-bool(A[j]&bit(k))-pc(A[j]&A[k]);if(rr==0)dead[j]|=bit(k);else if(rr>0)must[j]|=bit(k);else return 1;}

array<B1820,2> pmatch{all1820,all1820};array<unordered_map<int,int>,2> usedword;array<unordered_set<int>,2> permitted;
for(int s=0;s<2;s++){int F=s?GI:FI;for(int j=4;j<28;j++)if(!(F&bit(j))){int w=F&A[j];if(w)usedword[s][w]++;}
 for(auto [u,q]:usedword[s]){if(q>2)return 1;pmatch[s]&=mapp[s][u][q];}if(pmatch[s].none())return 1;permitted[s].insert(0);
 for(auto &pr:mapp[s]){int u=pr.first; int q=usedword[s][u];if(q<2&&(pmatch[s]&pr.second[q+1]).any())permitted[s].insert(u);}
}

vector<int> ww(1,0);ww.clear();int hc[2]={},zc[2]={};array<int,28> had{};for(int w:sampleWords){if(!permitted[0].count(w&FI)||!permitted[1].count(w&GI))continue;bool ok=true;int hn[]={pc(w&FP),pc(w&GP)};for(int sl=0;sl<2;sl++)if(hn[sl]==2&&(w&HF[sl]))ok=false;if(!ok)continue;for(int u=w;u;u&=u-1)if(dead[__builtin_ctz(u)]&w){ok=false;break;}if(!ok)continue;
for(int j=0;j<28;j++)if(pc(A[j]&w)>2-bool(w&bit(j))){ok=false;break;}if(!ok)continue;
ww.push_back(w);for(int u=w;u;u&=u-1){int v=__builtin_ctz(u);had[v]|=w;}
for(int sl=0;sl<2;sl++)if(hn[sl]==2)hc[sl]|=w;else if(!hn[sl])zc[sl]|=w;
}
for(int j=0;j<28;j++)if(must[j]&~had[j])return 2;
for(int j=0;j<28;j++)for(int sl=0;sl<2;sl++){int d=pc(A[j]&ZF[sl])-pc(A[j]&HF[sl]);int need=3*(((sl?GI:FI)&bit(j))?0:pc(A[j]&(sl?GP:FP)))-2-d;if((need>0&&!(zc[sl]&bit(j)))||(need<0&&!(hc[sl]&bit(j))))return 3;}
vector<vector<pair<int,int>>> rows(1);vector<int> rhs(1,71);array<int,28> vi{};int jj[28][28];for(auto&a:jj)for(int &v:a)v=-1;
auto add=[&](int d){rhs.push_back(d);rows.emplace_back();return (int)rhs.size()-1;};
for(int j=0;j<28;j++){vi[j]=add(14-pc(A[j]));for(int k=0;k<j;k++){int u=2-bool(A[j]&bit(k))-pc(A[j]&A[k]);if(u)jj[j][k]=jj[k][j]=add(u);}}
array<int,2>hi,zi;int rel[2][28];for(int s=0;s<2;s++){hi[s]=add(8-pc(HF[s]));zi[s]=add(11-pc(ZF[s]));int Q=s?GP:FP,F=s?GI:FI;for(int j=0;j<28;j++){int h0=(F&bit(j))?0:pc(A[j]&Q);rel[s][j]=add(3*h0-2-pc(A[j]&ZF[s])+pc(A[j]&HF[s]));}}
vector<int> lo(ww.size()),up(ww.size(),71);
for(int i=0;i<(int)ww.size();i++){int w=ww[i];rows[0].push_back({i,1});for(int u=w;u;u&=u-1){int j=__builtin_ctz(u);rows[vi[j]].push_back({i,1});up[i]=min(up[i],rhs[vi[j]]);for(int v=u&(u-1);v;v&=v-1){int k=__builtin_ctz(v);int z=jj[j][k];if(z<0)abort();rows[z].push_back({i,1});up[i]=min(up[i],rhs[z]);}}
for(int s=0;s<2;s++){int height=pc(w&(s?GP:FP));if(height!=1){int z=height==0?zi[s]:hi[s];rows[z].push_back({i,1});up[i]=min(up[i],rhs[z]);for(int v=w;v;v&=v-1)rows[rel[s][__builtin_ctz(v)]].push_back({i,height==0?1:-1});}}}
for(bool changed=true;changed;){changed=false;for(int r=rows.size()-1;r>=0;r--){int lb=0,ub=0;for(auto [i,s]:rows[r]){lb+=s>0?lo[i]:-up[i];ub+=s>0?up[i]:-lo[i];}if(lb>rhs[r]||ub<rhs[r])return 4;for(auto [i,s]:rows[r]){int l=lo[i],h=up[i];if(s>0){lo[i]=max(l,h+rhs[r]-ub);up[i]=min(h,l+rhs[r]-lb);}else{lo[i]=max(l,h+lb-rhs[r]);up[i]=min(h,l+ub-rhs[r]);}if(lo[i]!=l||up[i]!=h)changed=true;}}}

auto t=make_unique<ext3::Test>();for(int i=0;i<28;i++)t->adj[i]=A[i];t->FX[0]=FI;t->FX[1]=GI;t->PX[0]=FP;t->PX[1]=GP;t->e024=eparm;t->limit=getenv("ELIM")?atoi(getenv("ELIM")):5000;vector<int> wc;for(int i=0;i<(int)ww.size();i++)if(up[i])wc.push_back(ww[i]);t->run(wc);visits+=t->nodes;maxdep=max(maxdep,t->largest);if(!t->uncertain)return 5;return 0;}

using Dom=array<U,K>; vector<array<int,28>> group; int orbno=0,chunk=0,chunks=1; long long skiporb=0; bool minimum(const array<int,28>&e){ for(const auto &p:group){array<int,28> a{};for(int i=0;i<28;i++){int w=e[i],v=0;for(;w;w&=w-1)v|=bit(p[__builtin_ctz(w)]); a[p[i]]=v;}if(a<e)return false;}return true; }
bool ac(Dom&b){
 for(bool ch=true;ch;){ch=false;
  for(int i=0;i<K;i++){if(!b[i])return false;for(int j=0;j<K;j++)if(i!=j){U u=b[i],r=0;while(u){int k=uidx(u);u&=u-1;r|=co[i][j][k];if((r&b[j])==b[j])break;}if((r&b[j])!=b[j]){b[j]&=r;if(!b[j])return false;ch=true;}}}
  for(int s=0;s<4;s++){int lo[6],hi[6],mi=0,ma=0,js[6],nj=0;
    for(int i=0;i<K;i++)if(2*side[i]+(sgn(idv[i],side[i])<0)==s)js[nj++]=i;
    if(nj!=6)abort(); for(int f=0;f<6;f++){int i=js[f];lo[f]=3,hi[f]=-1;for(U u=b[i];u;u&=u-1){int hh=h[i][uidx(u)];lo[f]=min(lo[f],hh);hi[f]=max(hi[f],hh);}mi+=lo[f];ma+=hi[f];}if(mi>4+eparm||ma<4+eparm)return false;
   for(int f=0;f<6;f++){int i=js[f];for(U u=b[i];u;u&=u-1){int k=uidx(u);if(mi-lo[f]+h[i][k]>4+eparm||ma-hi[f]+h[i][k]<4+eparm){b[i]^=U(1)<<k;ch=true;}}if(!b[i])return false;}
  }
 }
 return true;
}
void dfs(Dom b){nsearch++;if(!ac(b))return;int k=-1,dm=100;for(int i=0;i<K;i++)if(pc(b[i])>1&&pc(b[i])<dm)dm=pc(b[i]),k=i;if(k<0){nsol++;array<int,28> ea=fixedN;for(int ii=0;ii<24;ii++)ea[ii+4]=d[ii][uidx(b[ii])];if(!minimum(ea))return; int serial=orbno++; if(serial%chunks!=chunk)return; if(getenv("ENUM_ONLY"))return; int rs=scoreouter(ea);why[rs]++;if(rs)return;kept++;if(output&&kept<=maxout){for(int j=0;j<4;j++)output<<fixedN[j]<<" ";for(int i=0;i<K;i++)output<<d[i][uidx(b[i])]<<" ";output<<'\n';}return;}U u=b[k];while(u&&(capsol<=0||nsol<(unsigned)capsol)){int j=uidx(u);u&=u-1;b[k]=U(1)<<j;dfs(b);}}
int main(int argc,char **argv){
 if(argc!=14)return 1;for(int i=0;i<8;i++)sh[i/4][i%4]=atoi(argv[1+i]); eparm=atoi(argv[13]);if(eparm<0||eparm>3)return 2; ifstream g(argv[9]);if(!g)return 2;
 for(;;){array<int,28>p;if(!(g>>p[0]))break;for(int i=1;i<28;i++)if(!(g>>p[i]))abort();group.push_back(p);}if(group.empty())abort();
 chunk=atoi(argv[10]);chunks=atoi(argv[11]);if(chunk<0||chunk>=chunks)return 3; output.open(argv[12]); if(!output)return 4;
 make();mkmap();mkwords();Dom b;for(int i=0;i<K;i++)b[i]=(U(1)<<d[i].size())-1;
 dfs(b);cout<<"nodes "<<nsearch<<" solutions "<<nsol<<" orbits "<<orbno<<" survivor "<<kept<<" reasons ";for(auto v:why)cout<<v<<" ";cout<<" visits "<<visits<<" maxorder "<<maxdep<<endl;
 if(kept)return 5;return 0;}
