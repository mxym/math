#include <cstdint>
#include <bitset>
#include <set>
#include <cassert>
#include <unordered_map>
#include <array>
#include <functional>
#include <cstring>
#include <map>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
using namespace std;using U=unsigned long long;using U128=__uint128_t;
int P[48][2],m[72],D,ans=0;U baseg[48],edge[48];U128 force[48][48][2],current[48][2],own[48][2],vtx[2][48];int best;
int pop(U a){return __builtin_popcountll(a);}int p128(U128 a){return pop(U(a))+pop(U(a>>64));}int bit(U a){return __builtin_ctzll(a);}
bool mk(int i,int j){
 for(int s=0;s<2;++s)for(int t=0;t<2;++t){int pair=P[i][s]&P[j][t];if(pop(pair)!=2)continue;U128 cap=0;
  for(int x=0;x<72;++x)if((pair&m[x])==pair)cap|=U128(1)<<x;
  force[i][j][!s]|=cap;force[j][i][!t]|=cap;
 }
 for(int k=0;k<2;++k)if((force[i][j][k]&own[i][k])||(force[j][i][k]&own[j][k]))return false;
 return !(force[i][j][0]&force[i][j][1])&&!(force[j][i][0]&force[j][i][1]);
}
using V=vector<int>;
struct pat {int a[10];};vector<pat> patts[48]; int graph[16],nw=74;int pp[2][16];
using M2=pair<U128,U128>;
vector<M2> solutions[48];
vector<pair<U,U128>> sets(int i,int s,const V& cells){
 int root[16],W=P[i][0]|P[i][1];for(int x=0;x<16;++x)root[x]=pop(graph[x]&P[i][s]);
 vector<pair<U,U128>> out;
 auto dfs=[&](auto&& self,int t,int lx,U128 sel)->void{
  if(t==5){U key=0;for(int a=0;a<16;++a){int cv=root[a]; if(W>>a&1){int want=P[i][s]>>a&1?0:4;if(cv!=want)return;}else if(cv>2)return;
   if(s==0)cv+=4*((P[i][0]>>a&1)-(P[i][1]>>a&1));key|=U(cv)<<(4*a);}
   out.push_back({key,sel});return;}
  int start=(t&&cells[t]==cells[t-1])?lx+1:0;
  for(int z=start;z<73;++z){int wk=(z==72?0:m[z]);if((W&wk)!=cells[t])continue;for(int a=wk;a;a&=a-1)++root[bit(a)];self(self,t+1,z,sel|U128(z!=72)<<z);for(int a=wk;a;a&=a-1)--root[bit(a)];}
 };
 dfs(dfs,0,-1,0);return out;
}
vector<uint64_t> h2raw[8];
void h2init(){
 for(int i=0;i<8;++i){
 h2raw[i].clear();int m=::m[i],q[16];for(int v=0;v<16;++v)q[v]=2-(m>>v&1)-pop(graph[v]&m);
 vector<int>c[8];for(int j=8;j<72;++j){int b=::m[j];if(pop(b&m)>1)continue;bool ok=1;for(int k=m&b;k;k&=k-1)if(graph[__builtin_ctz(k)]&(m|b))ok=0;for(int k=b;k;k&=k-1)if(!q[__builtin_ctz(k)])ok=0;if(ok)c[__builtin_ctz(b&255)].push_back(j);}
 auto rec=[&](auto&&self,int v,uint64_t sel)->void{
  if(v==8){for(int j=8;j<16;++j)if(q[j])return;h2raw[i].push_back(sel);return;}
  if(!q[v]){self(self,v+1,sel);return;}
  for(int j:c[v]){int t=__builtin_ctz(::m[j]&65280);if(!q[t])continue;--q[t];uint64_t p=sel|(1ull<<(j-8));
   if(q[v]==1)self(self,v+1,p);else{assert(q[v]==2);for(int k:c[v])if(k>j&&::m[k]!=::m[j]){int u=__builtin_ctz(::m[k]&65280);if(!q[u])continue;--q[u];self(self,v+1,p|(1ull<<(k-8)));++q[u];}}
   ++q[t];
  }
 };rec(rec,0,0);
 }
}

const int maxcho=512;using W=bitset<maxcho>;using Assign=array<W,8>;
vector<Assign> sats[48];
bool passH2(int i,U128 plus,U128 minus,Assign &star) {
 // m includes 8 four-hit and 64 labeled two-hit; blind labels in either shore have been omitted.
 int bp=5-p128(plus),bm=5-p128(minus);if(bp<0||bp>1||bm<0||bm>1)abort();
 unsigned h2native=0;int base=P[i][0]|P[i][1];
 for(int a=0;a<16;a++)if(!(base>>a&1)){int c=pop(graph[a]&P[i][0]);U128 z=plus;while(z){int x=U(z)?bit(U(z)):64+bit(U(z>>64));z&=z-1;c+=m[x]>>a&1;}if(c==2)h2native|=1<<a;}
 int minhigh=pop(h2native);
 for(int t=0;t<8;t++){
 int s=(plus>>t&1)?1:(minus>>t&1)?-1:0;int p=pop(m[t]&P[i][0]),n=pop(m[t]&P[i][1]);bool ok=0,only=1;
 int ki=0;for(U v:h2raw[t]){assert(ki<maxcho);int a=p+pop(v&U(plus>>8)),b=n+pop(v&U(minus>>8));for(int u=0;u<=bp;u++)for(int w=0;w<=bm;w++){int pp=a+u,nn=b+w;
 if(s){if(pp!=(s<0?4:0)||nn!=(s>0?4:0))continue;}else if(pp!=nn||pp>2||(pp==2&&(h2native&m[t])))continue;
 only &= !s&&pp==2;ok=1;star[t].set(ki);}++ki;}if(!ok)return false;minhigh+=only;
 }return minhigh<=8;
}

void solutionsFor(int i){
 map<V, vector<pair<U,U128>>> cache[2];auto& out=solutions[i];out.clear();
 for(const pat& t:patts[i]){V A(t.a,t.a+5),B(t.a+5,t.a+10);if(!cache[0].count(A))cache[0][A]=sets(i,0,A);if(!cache[1].count(B))cache[1][B]=sets(i,1,B);
  auto& pa=cache[0][A];auto& nb=cache[1][B];unordered_multimap<U,U128> neg(nb.begin(),nb.end());for(auto [key,x]:pa){auto [a,b]=neg.equal_range(key);for(;a!=b;++a)if(!(x&a->second))out.emplace_back(x,a->second);}
 }sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());vector<M2> ok;sats[i].clear();for(auto [x,y]:out){Assign a={};if(passH2(i,x,y,a)){sats[i].push_back(a);ok.emplace_back(x,y);}}swap(ok,out);
}
bool covered(int i,U128 a,U128 b){for(auto [x,y]:solutions[i])if(!(a&~x)&&!(b&~y))return true;return false;}
bool live(int i,U sel,U128 (&save)[48][2]){
 U128 A=0,B=0;
 while(sel){int j=bit(sel);sel&=sel-1;for(int t=0;t<2;++t)save[j][t]=current[j][t];
  if(!covered(j,current[j][0]|force[j][i][0],current[j][1]|force[j][i][1]))return false;
  A|=force[i][j][0];B|=force[i][j][1];}
 return covered(i,A,B);
}
bool common(U sel){
Assign b;for(int t=0;t<8;t++)b[t].set();
for(U q=sel;q;q&=q-1){int i=bit(q);Assign a;bool any=0;for(int v=0;v<(int)solutions[i].size();v++){
auto [x,y]=solutions[i][v];if((current[i][0]&~x)||(current[i][1]&~y))continue;
any=1;for(int t=0;t<8;t++)a[t]|=sats[i][v][t];}
if(!any)return false;for(int t=0;t<8;t++){b[t]&=a[t];if(!b[t].any())return false;}}
return true;}
void walk(U sel,U rem,int n){if(n>=6&&!common(sel))return;
 best=max(n,best);int order[48],col[48],l=0,cc=0;U left=rem;
 while(left){++cc;for(U cur=left;cur;){int j=bit(cur);U v=U(1)<<j;cur&=~v;left&=~v;order[l]=j;col[l++]=cc;cur&=~edge[j];}}
 for(int t=l-1;t>=0;--t){if(n+col[t]<=best)return;int i=order[t];U v=U(1)<<i;U128 save[48][2];
 if(live(i,sel,save)){current[i][0]=current[i][1]=0;for(U q=sel;q;){int j=bit(q);q&=q-1;for(int k=0;k<2;++k){current[j][k]|=force[j][i][k];current[i][k]|=force[i][j][k];}}
 walk(sel|v,rem&edge[i],n+1);for(U q=sel;q;){int j=bit(q);q&=q-1;for(int k=0;k<2;++k)current[j][k]=save[j][k];}}
 rem&=~v;}
}
int main(){
 FILE*f=fopen("singleinput.txt","r");for(int& z:graph)fscanf(f,"%d",&z);for(int i=0;i<48;++i){int p,n,l;fscanf(f,"%d%d%d",&p,&n,&l);auto& v=patts[i];v.resize(l);for(auto&t:v)for(int&a:t.a)fscanf(f,"%d",&a);}fclose(f);
 for(auto&v:P)for(int&z:v)scanf("%d",&z);for(U &x:baseg)scanf("%llu",&x);scanf("%d",&D);int bins[50]={};
 for(int d=0;d<D;++d){for(int &z:m)scanf("%d",&z);h2init();U good=0;for(int i=0;i<48;++i){edge[i]=0;own[i][0]=own[i][1]=0;for(int j=0;j<48;++j)force[i][j][0]=force[i][j][1]=0;for(int x=0;x<72;++x)for(int t=0;t<2;++t)if(m[x]&P[i][t])own[i][t]|=U128(1)<<x;solutionsFor(i);if(solutions[i].size())good|=U(1)<<i;}
 for(int i=0;i<48;++i)for(int j=i+1;j<48;++j)if((baseg[i]>>j&1)&&mk(i,j)&&covered(i,force[i][j][0],force[i][j][1])&&covered(j,force[j][i][0],force[j][i][1])){edge[i]|=U(1)<<j;edge[j]|=U(1)<<i;}
 best=0;walk(0,good,0);++bins[best];printf("deck %d singles %d upper %d\n",d,pop(good),best);fflush(stdout);}
 for(int k=0;k<50;++k)if(bins[k])printf("HIST %d %d\n",k,bins[k]);
 puts("DONE");}
