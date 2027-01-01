#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <algorithm>
#include <array>
#include <vector>
#include <cstring>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <map>
using namespace std;using U=unsigned;using L=uint64_t;using col=vector<int>;constexpr int N=24,AN=5;int pc(U x){return __builtin_popcount(x);}int low(U x){return __builtin_ctz(x);}
struct Sta{U p;array<int,6> t;};
int cap[4][4],pp[6][6][4][4];
struct Solver{
 array<U,24> g;array<array<U,4>,6> roles;array<array<int,24>,6> cl;
 int r,tog[24],paw[24][24],fl[6][3],ne[6][3][24],pa[6][6][3][3];vector<int>rhs;vector<Sta>sta;vector<col> cols;vector<vector<int>>rows;int nn;
 int add(int k){rhs.push_back(k);return rhs.size()-1;}
 vector<pair<U,int>> tags(int i){
  auto&r=roles[i];vector<pair<U,int>> t={{0,2}};for(U p=r[0];p;p&=p-1)for(U q=r[1];q;q&=q-1)t.push_back({(p&-p)|(q&-q),3});return t;
 }
 struct Tag{U m;int a,b;}; vector<Tag>staticTags;
 void pre(){
  auto ff=tags(0),hh=tags(1);U f=roles[0][0]|roles[0][1],h=roles[1][0]|roles[1][1];assert(pc(f&h)==4&&pc(f|h)==24);staticTags.clear();
  for(auto [a,x]:ff)for(auto [b,y]:hh){if((a&h)!=(b&f))continue;U m=a|b;bool good=true;for(int j=0;j<N&&good;j++)if(pc(g[j]&m)+(m>>j&1)>2)good=false;
   for(U i=m;good&&i;i&=i-1){int j=low(i);for(U l=i&(i-1);l;l&=l-1){int k=low(l);if(pc(g[j]&g[k])+(g[j]>>k&1)>=2){good=false;break;}}}if(good)staticTags.push_back({m,x,y});
  }
 }
 bool init(){
  rhs.clear();r=add(75);
  for(int h=0;h<N;h++){tog[h]=add(14-pc(g[h]));for(int j=0;j<h;j++)paw[h][j]=add(2-int(g[h]>>j&1)-pc(g[h]&g[j]));}
  for(int i=0;i<5;i++){roles[i][3]=((1u<<24)-1)^roles[i][0]^roles[i][1]^roles[i][2];for(int j=0;j<N;j++)for(int c=0;c<4;c++)if(roles[i][c]>>j&1)cl[i][j]=c;
   for(int q=0;q<3;q++){fl[i][q]=add((q==2?15:7)-pc(roles[i][q]));for(int j=0;j<N;j++)ne[i][q][j]=add(cap[cl[i][j]][q]-pc(g[j]&roles[i][q]));}}
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)for(int s=0;s<3;s++)for(int t=0;t<3;t++)pa[i][j][s][t]=add(pp[i][j][s][t]-pc(roles[i][s]&roles[j][t]));
  return *min_element(rhs.begin(),rhs.end())>=0;
 }
 int opts[6];int t[6];
 bool okpair(int j,int q){for(int i=0;i<j;i++)if(t[i]<3&&q<3&&!rhs[pa[i][j][t[i]][q]])return false;return true;}
 void recur(int j,U m){
  if(j==5){
    Sta st{m,{}};col v{0};
    for(U k=m;k;k&=k-1){int j=low(k);v.push_back(tog[j]);for(U l=k&(k-1);l;l&=l-1)v.push_back(paw[low(l)][j]);}
    for(int a=0;a<5;a++){int s=st.t[a]=t[a];if(s>=3)continue;v.push_back(fl[a][s]);for(U k=m;k;k&=k-1)v.push_back(ne[a][s][low(k)]);for(int b=a+1;b<5;b++)if(t[b]<3)v.push_back(pa[a][b][s][t[b]]);}
    sta.push_back(st);cols.push_back(std::move(v));return;
  }
  for(U o=opts[j];o;o&=o-1){int q=low(o);if(!okpair(j,q))continue;t[j]=q;recur(j+1,m);}
 }
 void gen(){
  cols.clear();sta.clear();for(auto [m,a,b]:staticTags){bool ok=true;for(int i=0;i<5;i++){
    opts[i]=0;for(int q=0;q<4;q++){if((i==0&&q!=a)||(i==1&&q!=b))continue;bool can=true;
     for(int p=0;p<4;p++)if(pc(m&roles[i][p])>(U)cap[q][p])can=false;
     if(q<3){if(!rhs[fl[i][q]])can=false;for(U k=m;k&&can;k&=k-1)if(!rhs[ne[i][q][low(k)]])can=false;}
     if(q<2){for(U s=roles[i][q];s&&can;s&=s-1)if(g[low(s)]&m&~roles[i][1-q])can=false;}
     if(can)opts[i]|=1<<q;
    }if(!opts[i]){ok=false;break;}
   }if(ok)recur(0,m);
  }rows.assign(rhs.size(),{});nn=cols.size();for(int i=0;i<nn;i++)for(int j:cols[i])rows[j].push_back(i);
 }
 string filt(int depth=12){
  vector<int> lo(nn,0),hi(nn,75);for(int i=0;i<nn;i++)for(int r:cols[i])hi[i]=min(hi[i],rhs[r]);bool ch=true;
  for(int it=0;it<depth&&ch;it++){ch=false;for(int j=0;j<(int)rhs.size();j++){
    int sum=0,low0=0,t=rhs[j];for(int i:rows[j]){sum+=hi[i];low0+=lo[i];}if(t<low0||t>sum)return "bound";
    for(int i:rows[j]){int a=max(lo[i],t-sum+hi[i]),b=min(hi[i],t-low0+lo[i]);ch|=a>lo[i]||b<hi[i];lo[i]=a;hi[i]=b;}
  }}
  vector<int>idx(nn);int n=0;for(int i=0;i<nn;i++)idx[i]=hi[i]>lo[i]?n++:-1;
  int s=(n+64)/64;vector<vector<L>>mat(rhs.size(),vector<L>(s));vector<int>b0(rhs);
  vector<pair<int,int>>ord;
  for(int j=0;j<(int)rhs.size();j++){for(int i:rows[j]){b0[j]-=lo[i];if(idx[i]>=0)mat[j][idx[i]/64]|=1ULL<<(idx[i]%64);}int nz=0;for(auto u:mat[j])nz+=__builtin_popcountll(u);if(!nz){if(b0[j])return "bound";continue;}ord.push_back({nz,j});}sort(ord.begin(),ord.end());
  // Test finite consistency of the exact integer counts: if the constant is the sole nonzero entry of a row over F2 it is impossible.
  vector<vector<L>>piv(n);for(auto [nz,j]:ord){auto v=mat[j];v[n/64]|=L(b0[j]&1)<<(n%64);for(int t=0;t<s;t++)while(v[t]){int k=t*64+__builtin_ctzll(v[t]);if(k==n)return "parity";if(piv[k].empty()){piv[k].swap(v);goto next;}auto&w=piv[k];for(int l=t;l<s;l++)v[l]^=w[l];}next:;}
  return "open";
 }
};
#include "gram4.hpp"
struct Certificates{
 map<int,int> names;vector<vector<pair<int,int>>>bank;int used=0,total=0;long long tested=0;int gap=999999;
 void read(const char*name){ifstream in(name);int m,k;in>>m>>k;assert(in&&m>=0&&m<2000&&k>=0&&k<25000&&((k==0)==(m==0)));bank.resize(m);
 for(auto&v:bank){int n;in>>n;assert(n>0&&n<=766);int last=-1;for(int t=0;t<n;t++){int i,y;in>>i>>y;assert(last<i&&i<766&&y!=0&&abs(y)<10000000);v.push_back({i,y});last=i;total++;}}
 for(int i=0;i<k;i++){int x,y;in>>x>>y;assert(y>=0&&y<m&&x>=0&&x<50000&&names.emplace(x,y).second);}assert(in);string x;assert(!(in>>x));}
 void finish(int n,const Solver&s){auto it=names.find(n);assert(it!=names.end());vector<int>y(s.rhs.size());int64_t dot=0;
 for(auto[i,a]:bank[it->second]){assert(i<int(y.size()));y[i]=a;dot+=int64_t(s.rhs[i])*a;}assert(dot<0);gap=min<int64_t>(gap,-dot);
 for(auto&v:s.cols){int64_t w=0;for(int j:v)w+=y[j];assert(w>=0);tested++;}names.erase(it);used++;}
};
int main(int argc,char**argv){assert(argc==3);ifstream f(argv[1]);for(auto&r:cap)for(int&x:r)f>>x;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)for(auto&r:pp[i][j])for(int&x:r)f>>x;assert(f);
 Certificates cf;cf.read(argv[2]);Solver s;map<string,int>cls;int n=0,r,k;
 while(f>>r>>k){assert(r>=0&&r<576&&k>0);for(auto &x:s.g)f>>x;for(int i=0;i<2;i++)for(int j=0;j<3;j++)f>>s.roles[i][j];s.pre();
 for(int w=0;w<k;w++){for(int i=2;i<5;i++)for(int j=0;j<3;j++)f>>s.roles[i][j];assert(f);string typ="negative";if(s.init()){
 Gram a,b;if(!spec0(s,a,b))typ="host-gram";else{s.gen();typ=s.filt();if(typ=="open"){
 vector<col> bank;vector<Sta> atoms;for(int j=0;j<s.nn;j++)if(specAtom(s.sta[j],a,b)){bank.push_back(std::move(s.cols[j]));atoms.push_back(s.sta[j]);}
 s.sta.swap(atoms);s.cols.swap(bank);s.nn=s.cols.size();s.rows.assign(s.rhs.size(),{});for(int j=0;j<s.nn;j++)for(int r:s.cols[j])s.rows[r].push_back(j);typ="post-"+s.filt();}}}
 if(typ=="post-open"){cf.finish(n,s);typ="priced";}cls[typ]++;n++;}}
 assert(f.eof()&&cf.names.empty());cout<<"PASS "<<n;for(auto [a,b]:cls)cout<<" "<<a<<" "<<b;cout<<" | "<<cf.bank.size()<<" prices "<<cf.total<<" coefficients "<<cf.tested<<" columns gap "<<cf.gap<<endl;
}
