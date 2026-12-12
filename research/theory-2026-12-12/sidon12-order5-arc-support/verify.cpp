#include <bits/stdc++.h>
using namespace std;
using U=uint16_t;
const int Q=4096, J=819;
array<array<int,64>,64> M;
array<int,Q> cid, e, seedc;
array<array<int,5>,J> O;
array<int,Q> group;
vector<U> bad[J],tri[Q];
array<U,Q> pairs{};
array<bool,Q> ispair{}, chosen{};
vector<int> seed,oldv;
vector<int> diff[J][J]; // actual orbit pair sums, no quotient labels mistaken for points
vector<int> ret,cur;
vector<int> intra[J];
array<bool,J> used{};
array<bitset<J>,J> internally{}, individual{}, basebad{};
long long nodes, npool, nwitness, cases; int scopeD,required,cap,atleaf; int oldind[13];
map<int,long long> hist;
int mul(int p,int q) {
 int x=p>>6,y=p&63,z=q>>6,w=q&63;
 int xz=M[x][z];return ((xz^M[x][w]^M[y][z])<<6)|(M[y][w]^M[e[0]][xz]);
}
int pw(int a, int n){int r=1;for(;n;n>>=1,a=mul(a,a))if(n&1)r=mul(r,a);return r;}
int tr(int z) {int t=0;for(int i=0;i<6;i++)t^=z,z=M[z][z];return t;}
int ind(int x) {return group[x];}
U bmask(int x){return U(1)<<seedc[x];}
bool compatible(int a,int b) {
 for(int d:diff[a][b])if(used[d])return false;return true;
}
bool dfs(vector<int> s,int k){
 ++nodes;
 if(k==0)return true;
 if((int)s.size()<k)return false;
 vector<int> add,v;
 // For k>=2, clique compatibility in the present bank forms a necessary graph.
 // Lazy filtering at each chosen vertex makes final occupancy exact.
 for(int i=0; i+k<=(int)s.size();i++){
  int a=s[i]; add.clear();v.clear();
  bool good=true;
  for(int u:cur){for(int d:diff[a][u]){if(used[d]){good=false;break;}used[d]=true;add.push_back(d);}if(!good)break;}
  if(good)for(int d:intra[a]){if(used[d]){good=false;break;}used[d]=true;add.push_back(d);}
  if(good){
   cur.push_back(a);
   if(k==1)return true;
   for(int j=i+1;j<(int)s.size();j++){
    int b=s[j];
    if(used[intra[b][0]]||used[intra[b][1]])continue;
    if(compatible(a,b))v.push_back(b);
   }
   if(dfs(move(v),k-1))return true;
   cur.pop_back();
  }
  for(int d:add)used[d]=false;
 }
 return false;
}
void verify(){
 array<bool,Q> raw{};vector<int> v;
 for(int a:cur)for(int x:O[a])v.push_back(x);
 assert(v.size()==70);
 for(int j=0;j<(int)v.size();j++)for(int i=0;i<j;i++){int z=v[i]^v[j];assert(z&&!raw[z]);raw[z]=true;}
 bool addzero=true;
 for(int v0:v)if(raw[v0])addzero=false;
 printf("TRUE C5 SET 70 zero_addable=%d mask_d=%d points",addzero,scopeD);
 for(int a:v)printf(" %d",a);puts("");fflush(stdout);
}
int rotmask(int m,int j){return ((m<<j)|(m>>(13-j)))&8191;}
void check(int m) {
 ++cases;
 vector<int> pool;
 for(int p=0;p<J;p++)if(seedc[O[p][0]]<0){
  bool ok=true;for(U b:bad[p])if(!(m&b)){ok=false;break;}
  if(ok)pool.push_back(p);
 }
 cap=max(cap,(int)pool.size());++hist[pool.size()];
 if((int)pool.size()<required)return;
 ++npool;cur.clear();used.fill(false);
 for(int i=0;i<13;i++)if(!(m>>i&1)){
   int a=oldind[i];
   for(int u:cur)for(int x:diff[a][u]){assert(!used[x]);used[x]=true;}
   for(int x:intra[a]){assert(!used[x]);used[x]=true;}
   cur.push_back(a);
 }
 if(dfs(move(pool),required)){++nwitness;verify();}
}
extern "C" int run(int lo,int hi,int type,int stride){
 for(int a=0;a<64;a++)for(int b=0;b<64;b++){int r=0,x=a;for(int y=b;y;y>>=1){if(y&1)r^=x;x<<=1;if(x&64)x^=67;}M[a][b]=r;}
 e[0]=1;while(!tr(e[0]))++e[0];
 int l=0,h=0;
 for(int i=1;i<Q;i++)if(pw(i,65)==1){
   seed.push_back(i);
   if(i!=1&&pw(i,13)==1)h=i;
   if(i!=1&&pw(i,5)==1)l=i;
 }
 assert(seed.size()==65&&l>1&&h>1);
 group.fill(-1);seedc.fill(-1);
 int t=0;
 for(int i=1;i<Q;i++)if(group[i]<0){
   int x=i;for(int j=0;j<5;j++,x=mul(x,l)){assert(group[x]<0);group[x]=t;O[t][j]=x;}
   assert(x==i);++t;
 }
 assert(t==J);
 for(int i=0,p=1;i<13;i++,p=mul(p,h)){
   oldind[i]=group[p];for(int a:O[group[p]]){assert(seedc[a]<0);seedc[a]=i;}
 }
 assert(all_of(seed.begin(),seed.end(),[&](int x){return seedc[x]>=0;}));
 for(int p=0;p<J;p++){
  for(int j=0;j<5;j++)for(int k=0;k<j;k++)intra[p].push_back(ind(O[p][j]^O[p][k]));
  auto &V=intra[p];sort(V.begin(),V.end());V.erase(unique(V.begin(),V.end()),V.end());assert(V.size()==2);
  for(int q=0;q<p;q++){
   auto &W=diff[p][q];for(int x:O[q])W.push_back(ind(O[p][0]^x));
   // 5 different representative sums account for all 25 because scalar l acts freely.
   diff[q][p]=W;
  }
 }
 for(int a=0;a<65;a++)for(int b=0;b<a;b++){
  int z=seed[a]^seed[b];assert(!ispair[z]);ispair[z]=true;pairs[z]=bmask(seed[a])|bmask(seed[b]);
  for(int c=0;c<b;c++)tri[z^seed[c]].push_back(pairs[z]|bmask(seed[c]));
 }
 int maxbad=0;
 for(int p=0;p<J;p++)if(seedc[O[p][0]]<0){
   for(int j=0;j<5;j++){
    int x=O[p][j];for(U a:tri[x])bad[p].push_back(a);
    for(int k=0;k<j;k++){
     int y=O[p][k];if(ispair[x^y])bad[p].push_back(pairs[x^y]);
     for(int l=0;l<k;l++){int z=x^y^O[p][l];if(seedc[z]>=0)bad[p].push_back(bmask(z));}
    }
   }
   sort(bad[p].begin(),bad[p].end(),[](U i,U j){auto a=__builtin_popcount(i),b=__builtin_popcount(j);return a==b?i<j:a<b;});
   vector<U> v;
   for(U x:bad[p])if(none_of(v.begin(),v.end(),[&](U y){return (x&y)==y;}))v.push_back(x);
   swap(bad[p],v);maxbad=max(maxbad,(int)bad[p].size());
 }
 printf("READY C5 arc l=%d h=%d\n",l,h);fflush(stdout);
 int bb=0,rr=0;
 vector<int> ff;
 for(int x=0;x<Q;x++)if(pw(x,16)==x)ff.push_back(x);
 assert(ff.size()==16);
 for(int x:ff)if(x>1&&pw(x,5)!=1&&pw(x,3)!=1){rr=x;break;}
 for(int x=2;x<Q;x++)if(pw(x,16)!=x){bb=x;break;}
 assert(rr&&bb);
 int b2=mul(bb,bb);
 // Verify the literal norm-circle lower bound and its projected 13-arc.
 array<bool,Q> L{};vector<int> O13;bool seenpt[Q]={};
 auto rep=[&](int x){int z=Q;for(int u:ff)if(u)z=min(z,mul(x,u));return z;};
 for(int x:seed){
  int z=rep(x);if(!seenpt[z]){seenpt[z]=true;O13.push_back(z);}
 }
 assert(O13.size()==13);
 for(int j=0;j<13;j++)for(int i=0;i<j;i++)for(int k=0;k<13;k++)if(k!=i&&k!=j)for(int a:ff)if(a)for(int b:ff)if(b)
  assert((mul(a,O13[i])^mul(b,O13[j]))!=O13[k]);
 vector<int> seedplus=seed;seedplus.push_back(0);
 for(int i=0;i<66;i++)for(int j=0;j<i;j++){int z=seedplus[i]^seedplus[j];assert(z&&!L[z]);L[z]=true;}
 printf("NORM WITNESS 65+1 states:13 true rays (no collinear triples):");for(int z:O13)printf(" %d",z);puts("");fflush(stdout);
 vector<int> v;
 int eta=0;for(int x:ff)if(x>1&&pw(x,4)==(x^1)){eta=x;break;}
 assert(eta&&pw(eta,5)!=1&&pw(eta,3)!=1);
 for(int x:ff){
  int f=type?(pw(x,12)^pw(x,10)^mul(pw(eta,11),pw(x,8))^pw(x,6)^mul(pw(eta,2),pw(x,4))^mul(pw(eta,9),pw(x,2))):pw(x,2);
  v.push_back(1^mul(x,bb)^mul(f,b2));
 }
 v.push_back(b2);v.push_back(bb);
 for(int j=0;j<18;j++)for(int i=0;i<j;i++)for(int k=0;k<18;k++)if(k!=i&&k!=j)for(int x:ff)if(x)for(int y:ff)if(y)assert((mul(x,v[i])^mul(y,v[j]))!=v[k]);
 printf("C5 ARC AUTHENTIC 18 PG points, eta=%d, type=%d\n",eta,type);
 vector<int> pool;
 for(int x:v)for(int z=0;z<3;z++)pool.push_back(group[mul(x,pw(rr,z))]);
 assert(set<int>(pool.begin(),pool.end()).size()==54);
 int k0=type?10:9;
 for(int k=k0;k<=k0+1;k++){
  cur.clear();used.fill(false);nodes=0;bool yes=dfs(pool,k);
  assert(yes==(k==k0));
  printf("C5 ARC TRUE SCOPE target %d nodes %lld yes %d\n",k,nodes,yes);fflush(stdout);
  if(yes){
   vector<int> out;array<bool,Q> D{};
   for(int a:cur)for(int x:O[a])out.push_back(x);
   assert((int)out.size()==5*k);
   for(int i=0;i<(int)out.size();i++)for(int j=0;j<i;j++){int x=out[i]^out[j];assert(!D[x]);D[x]=true;}
   bool add0=none_of(out.begin(),out.end(),[&](int x){return D[x];});
   printf("DIRECT VALID points count %d pluszero %d",5*k,add0);for(int x:out)printf(" %d",x);puts("");fflush(stdout);
   assert(add0);
  }
 }
 return 0;
}

int main(int argc,char**argv){assert(argc==2);int type=atoi(argv[1]);assert(type==0||type==1);return run(0,0,type,1);}
