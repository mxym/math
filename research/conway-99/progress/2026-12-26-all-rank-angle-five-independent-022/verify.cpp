#include <algorithm>
#include <array>
#include <iostream>
#include <fstream>
#include <vector>
#include <unordered_set>
#include <cstdint>
#include <cstring>
using namespace std;using U=uint64_t;using V=vector<int>;int pc(U x){return __builtin_popcountll(x);}int bit(int i){return 1<<i;}
const int VV=27,K=22;array<int,27> mask0{},fixedN{},signF{},signG{},fs{},gs{};int Cmask,FI,GI,FP,GP;array<int,22> idv,side;vector<int>d[K],h[K];vector<vector<U>> co[K];unsigned long long nsearch,nsol;int capsol;int topv=0; int eparm=0,c0L=9,c0R=9,hsum=0;ofstream output;
array<int,16> adj;vector<int> tr(int p,int q,int r,int offset){vector<int> x(16);x[p]=0;x[q]=1;x[r]=2;int y=offset;for(int i=0;i<16;i++)if(i!=p&&i!=q&&i!=r)x[i]=y++;return x;}
void adddeck(vector<int> v,int s){int mk=0,pos=0;for(int i=0;i<16;i++){mk|=bit(v[i]);if(i<8)pos|=bit(v[i]);for(int j=0;j<16;j++)if(adj[i]&bit(j))fixedN[v[i]]|=bit(v[j]);}if(s==0)FI=mk,FP=pos;else GI=mk,GP=pos;}
int sgn(int p,int s){int m=s?GI:FI;int pp=s?GP:FP;return (m&bit(p))?(pp&bit(p)?1:-1):0;}
int sh[2][5];void make(){
 Cmask=31;int R[8]={53,77,83,106,154,166,169,212};for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(R[i]&bit(j))adj[i]|=bit(8+j),adj[8+j]|=bit(i);
 for(int k=0;k<2;k++){V vv(16,-1); for(int j=0;j<5;j++)vv[sh[k][j]]=j;int d=k?16:5;for(int i=0;i<16;i++)if(vv[i]<0)vv[i]=d++;adddeck(vv,k);}
 int e=0;for(int j=0;j<5;j++)e+=pc(fixedN[j]&Cmask);hsum=20-e+2*eparm;
 for(int v=5;v<27;v++){int k=v-5;signed int S=(v<16)?0:1;side[k]=S;idv[k]=v;int own=S?GI:FI,other=S?FI:GI,op=S?FP:GP,om=other^op;
  V pos,neg;for(int a=0;a<27;a++)if(other&bit(a))((op&bit(a))?pos:neg).push_back(a);
  for(int pm=0;pm<256;pm++)for(int nm=0;nm<256;nm++)if(pc(pm)==pc(nm)&&pc(pm)<=2){int m=0;for(int j=0;j<8;j++){if(pm&bit(j))m|=bit(pos[j]);if(nm&bit(j))m|=bit(neg[j]);}if((m&Cmask)!=(fixedN[v]&Cmask))continue;
   // necessary external word for other full deck, actual support common neighbors of old pair.
   bool ok=true;for(int a:pos)for(int b:pos)if(a<b&&(m&bit(a))&&(m&bit(b))&&pc(fixedN[a]&fixedN[b]&other)>=2)ok=false;
   for(int a:neg)for(int b:neg)if(a<b&&(m&bit(a))&&(m&bit(b))&&pc(fixedN[a]&fixedN[b]&other)>=2)ok=false;
   for(int a=0;a<27;a++)if((other&bit(a))&&pc(m&fixedN[a]&other)>2-bool(m&bit(a)))ok=false;
   if(!ok)continue;
   int full=fixedN[v]|m;
   for(int c=0;c<5;c++)if(pc(full&fixedN[c])>2-bool(full&bit(c)))ok=false;
   if(ok)d[k].push_back(full),h[k].push_back(pc(pm));
  }
  if(d[k].size()>63){cerr<<"dom >63 "<<k<<" "<<d[k].size()<<endl;exit(1);}
 }
 for(int i=0;i<K;i++){co[i].resize(K);for(int j=0;j<K;j++)if(i!=j){int p=idv[i],q=idv[j];for(int u=0;u<(int)d[i].size();u++){auto a=d[i][u];U res=0;for(int w=0;w<(int)d[j].size();w++){auto b=d[j][w];bool ed=a&bit(q);if(ed!=bool(b&bit(p)))continue;if(pc(a&b)>2-ed)continue;
   if(side[i]==side[j]&&h[i][u]==2&&h[j][w]==2&&ed)continue;
   res|=1ULL<<w;
  }co[i][j].push_back(res);}}}
}
#include <bitset>
#include <unordered_map>
using B1820=bitset<1820>;
unordered_map<int,array<B1820,3>> mapp[2];B1820 all1820;
void mkmap(){
 for(int s=0;s<2;s++){int F=s?GI:FI,P=s?GP:FP,N=F^P;V pp,nn;for(int a=0;a<27;a++)for(int b=0;b<a;b++)if((bit(a)&F)&&(bit(b)&F)&&pc(fixedN[a]&fixedN[b]&F)==1){if((bit(a)&P)&&(bit(b)&P))pp.push_back(bit(a)|bit(b));if((bit(a)&N)&&(bit(b)&N))nn.push_back(bit(a)|bit(b));}int k=0,V8[]={0,1,2,3,4,5,6,7};
 do{int us[8];bool ok=true;for(int j=0;j<8&&ok;j++){int u=us[j]=pp[j]|nn[V8[j]];for(int a=0;a<27;a++)if((bit(a)&F)&&pc(fixedN[a]&F&u)>2-bool(bit(a)&u))ok=false;}
 if(!ok)continue;vector<pair<int,int>> stocks;
 for(int w:us)stocks.push_back({w,1});
 for(int a=0;a<27;a++)if(P&bit(a))for(int b=0;b<27;b++)if(N&bit(b)){int u=bit(a)|bit(b),qty=2-bool(fixedN[a]&bit(b));for(int z:us)qty-=((z&u)==u);if(qty<0){ok=false;break;}stocks.push_back({u,qty});}
 if(!ok)continue;for(auto [u,n]:stocks)for(int kk=1;kk<=n;kk++)mapp[s][u][kk].set(k);k++;
 }while(next_permutation(V8,V8+8));if(k!=1820)abort();}
 all1820.set();
}

vector<int> sampleWords;
inline void mkwords(){vector<vector<int>> mm;for(int k=0;k<2;k++){vector<int> v;int F=(k?GI:FI),P=(k?GP:FP),N=F^P;for(int i=F;;i=(i-1)&F){if(pc(i&P)==pc(i&N)&&pc(i)<=4){bool ok=true;for(int j=0;j<27;j++)if((F&bit(j))&&(pc(fixedN[j]&F&i)>2-bool(i&bit(j))))ok=false;for(int u=i;u;u&=u-1)for(int w=i;w;w&=w-1){int a=__builtin_ctz(u),b=__builtin_ctz(w);if(a<b&&pc(fixedN[a]&fixedN[b]&F)>=2-bool(fixedN[a]&bit(b)))ok=false;}if(ok)v.push_back(i);}if(i==0)break;}mm.push_back(v);}
for(int a:mm[0])for(int b:mm[1])if(!((a^b)&31))sampleWords.push_back(a|b);}
long long ntest=0,kept=0;int maxout=50000;array<long long,6> why{};
struct Solver {
 const vector<vector<pair<int,int>>>&rr; const vector<int>&rhs; const vector<int>&ww;
 vector<vector<int>> cf;int n,m;long long nodes=0,limit;long long parity=0;bool interrupted=false;using Bounds=vector<unsigned char>;
 Solver(const vector<vector<pair<int,int>>>&r_,const vector<int>&t_,const vector<int>&w_,int budget):rr(r_),rhs(t_),ww(w_),n(w_.size()),m(r_.size()),limit(budget){cf.resize(n);for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(ww[i]&ww[j])>=3){cf[i].push_back(j);cf[j].push_back(i);}}
 bool dfs(Bounds l,Bounds u){if(limit&&++nodes>limit){interrupted=true;return false;}bool change=true;
  while(change){change=false;
   for(int i=0;i<n;i++)if(l[i])for(int j:cf[i]){if(l[j])return false;if(u[j])u[j]=0,change=true;}
   for(int i=m-1;i>=0;i--){int lo=0,hi=0;for(auto [j,s]:rr[i]){if(s>0)lo+=l[j],hi+=u[j];else lo-=u[j],hi-=l[j];}int d=rhs[i];if(d<lo||d>hi)return false;
    for(auto [j,s]:rr[i]){int a=l[j],b=u[j],x,y;if(s>0)x=max(a,b+d-hi),y=min(b,a+d-lo);else x=max(a,b+lo-d),y=min(b,a+hi-d);if(x>y)return false;if(a!=x||b!=y)l[j]=x,u[j]=y,change=true;}
   }
  }
  int k=-1,merit=100000;for(int i=m-1;i>=0;i--){int nz=0,poss=0,lo=0,hi=0;for(auto[j,s]:rr[i]){nz+=l[j]!=u[j];lo+=s>0?l[j]:-u[j];hi+=s>0?u[j]:-l[j];if(l[j]!=u[j]&&(poss==0||cf[j].size()>cf[poss-1].size()))poss=j+1;}
   if(!nz)continue;int w=min(rhs[i]-lo,hi-rhs[i]);int ms=nz+min(10,w)*nz/3;if(ms<merit){k=poss-1;merit=ms;}
  }
  if(k<0)return true;
  int l0=l[k],u0=u[k];for(int j=u0;j>=l0;j--){l[k]=u[k]=j;if(dfs(l,u))return true;if(interrupted)return false;}return false;
 }
};

int cspBudget=0;long long totalCSP=0,nMIP=0;int scoreouter(array<int,27>&A){int HF[2]={},ZF[2]={};int ever=0;array<int,27>dead{},must{};for(int sl=0;sl<2;sl++){int p=sl?GP:FP,vv=sl?GI:FI;for(int j=0;j<27;j++)if(!(vv&bit(j))){int h=pc(A[j]&p);if(h==0)ZF[sl]|=bit(j);if(h==2)HF[sl]|=bit(j);}
 int b=ZF[sl];while(b){int fresh=b&-b,comp=0;while(fresh){int v=__builtin_ctz(fresh);fresh&=fresh-1;comp|=bit(v);fresh|=A[v]&b&~comp;}int ne=0;for(int r=comp;r;r&=r-1)ne+=pc(A[__builtin_ctz(r)]&comp);/* no restriction on blind components */b^=comp;}}
for(int j=0;j<27;j++)for(int k=0;k<27;k++)if(j!=k){int rr=2-bool(A[j]&bit(k))-pc(A[j]&A[k]);if(rr==0)dead[j]|=bit(k);else if(rr>0)must[j]|=bit(k);else return 1;}

array<B1820,2> pmatch{all1820,all1820};array<unordered_map<int,int>,2> usedword;array<unordered_set<int>,2> permitted;
for(int s=0;s<2;s++){int F=s?GI:FI;for(int j=5;j<27;j++)if(!(F&bit(j))){int w=F&A[j];if(w)usedword[s][w]++;}
 for(auto [u,q]:usedword[s]){if(q>2)return 1;pmatch[s]&=mapp[s][u][q];}if(pmatch[s].none())return 1;permitted[s].insert(0);
 for(auto &pr:mapp[s]){int u=pr.first; int q=usedword[s][u];if(q<2&&(pmatch[s]&pr.second[q+1]).any())permitted[s].insert(u);}
}

vector<int> ww(1,0);ww.clear();int hc[2]={},zc[2]={};array<int,27> had{};for(int w:sampleWords){if(!permitted[0].count(w&FI)||!permitted[1].count(w&GI))continue;bool ok=true;int hn[]={pc(w&FP),pc(w&GP)};for(int sl=0;sl<2;sl++)if(hn[sl]==2&&(w&HF[sl]))ok=false;if(!ok)continue;for(int u=w;u;u&=u-1)if(dead[__builtin_ctz(u)]&w){ok=false;break;}if(!ok)continue;
for(int j=0;j<27;j++)if(pc(A[j]&w)>2-bool(w&bit(j))){ok=false;break;}if(!ok)continue;
ww.push_back(w);for(int u=w;u;u&=u-1){int v=__builtin_ctz(u);had[v]|=w;}
for(int sl=0;sl<2;sl++)if(hn[sl]==2)hc[sl]|=w;else if(!hn[sl])zc[sl]|=w;
}
for(int j=0;j<27;j++)if(must[j]&~had[j])return 2;
for(int j=0;j<27;j++)for(int sl=0;sl<2;sl++){int d=pc(A[j]&ZF[sl])-pc(A[j]&HF[sl]);int need=3*(((sl?GI:FI)&bit(j))?0:pc(A[j]&(sl?GP:FP)))-2-d;if((need>0&&!(zc[sl]&bit(j)))||(need<0&&!(hc[sl]&bit(j))))return 3;}
vector<vector<pair<int,int>>> rows(1);vector<int> rhs(1,72);array<int,27> vi{};int jj[27][27];for(auto&a:jj)for(int &v:a)v=-1;
auto add=[&](int d){rhs.push_back(d);rows.emplace_back();return (int)rhs.size()-1;};
for(int j=0;j<27;j++){vi[j]=add(14-pc(A[j]));for(int k=0;k<j;k++){int u=2-bool(A[j]&bit(k))-pc(A[j]&A[k]);if(u)jj[j][k]=jj[k][j]=add(u);}}
array<int,2>hi,zi;int rel[2][27];for(int s=0;s<2;s++){hi[s]=add(8-pc(HF[s]));zi[s]=add(11-pc(ZF[s]));int Q=s?GP:FP,F=s?GI:FI;for(int j=0;j<27;j++){int h0=(F&bit(j))?0:pc(A[j]&Q);rel[s][j]=add(3*h0-2-pc(A[j]&ZF[s])+pc(A[j]&HF[s]));}}
vector<int> lo(ww.size()),up(ww.size(),72);
for(int i=0;i<(int)ww.size();i++){int w=ww[i];rows[0].push_back({i,1});for(int u=w;u;u&=u-1){int j=__builtin_ctz(u);rows[vi[j]].push_back({i,1});up[i]=min(up[i],rhs[vi[j]]);for(int v=u&(u-1);v;v&=v-1){int k=__builtin_ctz(v);int z=jj[j][k];if(z<0)abort();rows[z].push_back({i,1});up[i]=min(up[i],rhs[z]);}}
for(int s=0;s<2;s++){int height=pc(w&(s?GP:FP));if(height!=1){int z=height==0?zi[s]:hi[s];rows[z].push_back({i,1});up[i]=min(up[i],rhs[z]);for(int v=w;v;v&=v-1)rows[rel[s][__builtin_ctz(v)]].push_back({i,height==0?1:-1});}}}
for(bool changed=true;changed;){changed=false;for(int r=rows.size()-1;r>=0;r--){int lb=0,ub=0;for(auto [i,s]:rows[r]){lb+=s>0?lo[i]:-up[i];ub+=s>0?up[i]:-lo[i];}if(lb>rhs[r]||ub<rhs[r])return 4;for(auto [i,s]:rows[r]){int l=lo[i],h=up[i];if(s>0){lo[i]=max(l,h+rhs[r]-ub);up[i]=min(h,l+rhs[r]-lb);}else{lo[i]=max(l,h+lb-rhs[r]);up[i]=min(h,l+ub-rhs[r]);}if(lo[i]!=l||up[i]!=h)changed=true;}}}

if(cspBudget>=0){Solver ss(rows,rhs,ww,cspBudget);Solver::Bounds l(lo.begin(),lo.end()),u(up.begin(),up.end());for(int i=0;i<(int)ww.size();i++)if(pc(ww[i])>=3)u[i]=min<unsigned char>(u[i],1);for(int i=0;i<(int)ww.size();i++)if(l[i]>u[i])return 5;bool has=ss.dfs(l,u);totalCSP+=ss.nodes;if(!has&&!ss.interrupted)return 5;if(has)nMIP++;}return 0;}

using Dom=array<U,K>;
bool ac(Dom&b){
 for(bool ch=true;ch;){ch=false;
  for(int i=0;i<K;i++){if(!b[i])return false;for(int j=0;j<K;j++)if(i!=j){U u=b[i],r=0;while(u){int k=__builtin_ctzll(u);u&=u-1;r|=co[i][j][k];if((r&b[j])==b[j])break;}if((r&b[j])!=b[j]){b[j]&=r;if(!b[j])return false;ch=true;}}}
  for(int s=0;s<2;s++){int lo[11],hi[11],mi=0,ma=0;for(int f=0;f<11;f++){int i=s*11+f;lo[f]=3,hi[f]=-1;for(U u=b[i];u;u&=u-1){int hh=h[i][__builtin_ctzll(u)];lo[f]=min(lo[f],hh);hi[f]=max(hi[f],hh);}mi+=lo[f];ma+=hi[f];}if(mi>hsum||ma<hsum)return false;
   for(int f=0;f<11;f++){int i=s*11+f;for(U u=b[i];u;u&=u-1){int k=__builtin_ctzll(u);if(mi-lo[f]+h[i][k]>hsum||ma-hi[f]+h[i][k]<hsum){b[i]^=1ULL<<k;ch=true;}}if(!b[i])return false;}
  }
 }
 return true;
}
void dfs(Dom b){nsearch++;if(!ac(b))return;int k=-1,dm=100;for(int i=0;i<K;i++)if(pc(b[i])>1&&pc(b[i])<dm)dm=pc(b[i]),k=i;if(k<0){nsol++;array<int,27> ea=fixedN;for(int ii=0;ii<22;ii++)ea[ii+5]=d[ii][__builtin_ctzll(b[ii])];int rs=scoreouter(ea);why[rs]++;if(rs)return;kept++;if(output&&kept<=maxout){for(int j=0;j<5;j++)output<<fixedN[j]<<" ";for(int i=0;i<K;i++)output<<d[i][__builtin_ctzll(b[i])]<<" ";output<<'\n';}return;}U u=b[k];while(u&&(capsol<=0||nsol<(unsigned)capsol)){int j=__builtin_ctzll(u);u&=u-1;b[k]=1ULL<<j;dfs(b);}}
int main(int argc,char**argv){if(argc!=14)return 1;for(int i=0;i<10;i++)sh[i/5][i%5]=atoi(argv[i+1]);eparm=atoi(argv[11]);capsol=atoi(argv[12]);output.open(argv[13]);cspBudget=getenv("CLIM")?atoi(getenv("CLIM")):10000;make();mkmap();mkwords();Dom b;for(int i=0;i<K;i++)b[i]=(1ULL<<d[i].size())-1;cout<<"domains ";for(auto v:b)cout<<pc(v)<<" ";cout<<endl;dfs(b);cout<<"nodes "<<nsearch<<" solutions "<<nsol<<" survivor "<<kept<<" reasons ";for(auto v:why)cout<<v<<" ";cout<<" csp "<<totalCSP<<" exact occurring count "<<nMIP<<endl;}
