// Zhang, Yongxian. Search for eleven more axes at an endpoint.
// The pivot/inverse calculation is from the published thirteen-tip exclusion.
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <array>
#include <cassert>
#include <map>
using namespace std;
int M[11][11],B[11],J[6],R[6][11],H[6][6];
int mod(int n){return (n%7+7)%7;}
int wt(int x){return __builtin_popcount((unsigned)x);}
int low(int x){return __builtin_ctz((unsigned)x);}
int det;
int pivot(){
 int A[11][11];for(int i=0;i<11;++i) for(int j=0;j<11;++j) A[i][j]=M[i][j];
 int n=0;
 for(int j=0;j<11;j++){
  int z=n;while(z<11&&!A[z][j])z++;if(z==11)continue;
  assert(n<6);J[n]=j;
  for(int k=0;k<11;k++)swap(A[n][k],A[z][k]);
  for(int i=n+1;i<11;i++){int u=A[i][j];for(int k=j;k<11;k++)A[i][k]=mod(A[n][j]*A[i][k]-u*A[n][k]);}
  n++;
 }
 int C[6][12]={},inverse[]={0,1,4,5,2,3,6};det=1;
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)C[i][j]=M[J[i]][J[j]];C[i][6+i]=1;}
 for(int i=0;i<n;i++){
  int j=i;while(j<n&&!C[j][i])j++;assert(j<n);
  if(i!=j){for(int k=0;k<12;k++)swap(C[i][k],C[j][k]);det=-det;}
  int u=C[i][i];det=mod(det*u);
  for(int k=0;k<12;k++)C[i][k]=C[i][k]*inverse[u]%7;
  for(int l=0;l<n;l++)if(i!=l){int v=C[l][i];for(int k=0;k<12;k++)C[l][k]=mod(C[l][k]-v*C[i][k]);}
 }
 for(int i=0;i<n;i++){
  for(int k=0;k<n;k++)H[i][k]=C[i][6+k];
  for(int k=0;k<11;k++){int z=0;for(int j=0;j<n;j++)z+=H[i][j]*M[J[j]][k];R[i][k]=mod(z);}
 }
 return n;
}
using V=vector<int>;

#include <cstdint>
#include <cstring>
using L=__uint128_t;
using Word=uint64_t;
using Bits=vector<Word>;
int sizeL(L s){return __builtin_popcountll(Word(s))+__builtin_popcountll(Word(s>>64));}
int first(Word z){return __builtin_ctzll(z);}
L pairset[16384],old[11];
int role[14][14];
void initpairs(){
 int n=0;
 for(int i=0;i<14;i++)for(int j=0;j<i;j++)role[i][j]=role[j][i]=n++;
 for(int m=1;m<16384;m++){
   int i=low(m),s=m&(m-1);pairset[m]=pairset[s];
   for(int b=s;b;b&=b-1)pairset[m]|=L(1)<<role[i][low(b)];
 }
}
struct Extension{int mask,single;Bits mat;V vec;};
vector<Extension>X;
V groups[2048],which,vecno;
vector<L>mats;
struct F{int x[6],y[6],tail;};vector<F>forms;
L known,twice;
void pm(int available,L used){
 if(available==0){mats.push_back(used);return;}
 int i=low(available);available^=1<<i;
 for(int a=available;a;a&=a-1){
   int j=low(a);L t=L(1)<<role[i][j];
   if(!(t&known))pm(available^(1<<j),used|t);
 }
}
int nw;
void domains(){
 for(auto&v:groups)v.clear();
 known=twice=0;
 for(int i=0;i<11;++i){old[i]=pairset[B[i]|8192];twice|=old[i]&known;known|=old[i];}
 assert(sizeL(known)==44||sizeL(known)==45);
 mats.clear();pm(4095,0);assert(mats.size()>0);
 nw=int(mats.size()+63)/64;
 X.clear();
 for(int m=0;m<8192;m++)if(wt(m)==4){
  int p=0,q=0;bool valid=true;
  for(int j=0;j<11;++j){
   int r=wt(B[j]&m);
   if(r>2){valid=false;break;}
   if(r==2)q|=1<<j;
   if(r==1)p|=1<<j;
  }
  if(!valid||!(pairset[m]&~known))continue;
  Bits w(nw,0);bool found=false;
  for(int j=0;j<(int)mats.size();j++)if(!(mats[j]&pairset[m])){
   w[j>>6]|=Word(1)<<(j&63);found=true;
  }
  if(found){groups[q].push_back(int(X.size()));X.push_back({m,p,w,{}});}
 }
}
int inv[]={0,1,4,5,2,3,6};

// Far signs relative to all eleven old axes. The transpose-bank labelling
// below is up to an independent permutation of its labels (singletons too).
int yowns[12]; int oldsign[11];
int maxmatch(int u,int v){ // upper bound in one orientation; each old opposition supplies a possible edge
 int to[11]; fill(to,to+11,-1);
 auto dfs=[&](auto&&self,int j,int&seen)->bool{
  for(int d=v&~seen;d;d&=d-1){int t=low(d);if(j==t||M[t][j]>=2)continue;
   if(seen>>t&1)continue;
   seen|=1<<t;if(to[t]<0||self(self,to[t],seen)){to[t]=j;return true;}}
  return false;
 }; int sz=0;for(int d=u;d;d&=d-1){int t=0;sz+=dfs(dfs,low(d),t);}return sz;
}
bool testtag(const Extension&e,int four,const int*sg,int tag,int P,int N){
 int a=0,b=0,c=0,flex=0;
 for(int j=0;j<11;j++){
  const int bit=1<<j;if(four&bit){if(tag&bit)return false;continue;}
  int r=(e.single&bit)!=0,t=(tag&bit)!=0,val=sg[j];
  int aa=max(0,val-1-r+t);if(aa>1-r)return false;
  if(aa)a|=bit;int need=1+r+aa-val-t;if(need<0||need>2-t)return false;
  if(need==2){b|=bit;c|=bit;}
  if(need==1){if(t)b|=bit;else flex|=bit;}
 }
 if(wt(a)>N||wt(b)>P||wt(c)>N||wt(b)+wt(c)+wt(flex)>N+P)return false;
 // Nonnegotiable overlaps between owners at the same far site.
 for(int s=flex;;s=(s-1)&flex){
  int bb=b|s,cc=c|(flex^s);
  if(wt(bb)<=P&&wt(cc)<=N){
   int reqp=wt(bb)+wt(four)-P,reqn=wt(cc)+wt(a)-N;
   if((reqp<=0||maxmatch(bb,four)>=reqp)&&(reqn<=0||maxmatch(cc,a)>=reqn))return true;
  }
  if(s==0)break;
 }
 return false;
}
bool feasible(const Extension&e,int four){
 int mask=e.mask, c=mask>>12&1, single=e.single;
 int unused=0,availY=4095,mayPos=0;
 for(int u=0;u<12;u++){
  if(!yowns[u])unused++;
  if(mask>>u&1){if(wt(yowns[u])>=2)availY^=1<<u;else mayPos++;}
 }
 if(!mayPos)unused=0;
 const int all=2047;
 for(int pos=0;pos<=min(1,unused);pos++){
  int fspos=7-pos,fsneg=3-pos+c,need=1+pos-c;
  if(wt(four)>fspos)continue;
  // Give the possible positive label the freedom to overlap any Y set: actual is distinct.
  for(int x=-1;x<12;x++)for(int y=x+1;y<12;y++){
    // See also the single/empty Y- cases represented directly below.
    if(need!=2||x<0||!(availY>>x&1)||!(availY>>y&1))continue;
    if(yowns[x]&yowns[y])continue;
    int tag=yowns[x]|yowns[y];if(tag&four)continue;
    if(testtag(e,four,oldsign,tag,fspos,fsneg))return true;
  }
  if(!need&&testtag(e,four,oldsign,0,fspos,fsneg))return true;
  if(need==1)for(int u=0;u<12;u++){
   if(!(availY>>u&1)||(yowns[u]&four))continue;
   if(testtag(e,four,oldsign,yowns[u],fspos,fsneg))return true;
  }
 }
 return false;
}
void extensions(int n){
 forms.clear();for(auto&t:X)t.vec.clear();for(int u=0;u<12;u++){yowns[u]=0;for(int j=0;j<11;j++)if(B[j]>>u&1)yowns[u]|=1<<j;}
 for(int id=0;id<(n==6?15625:3125);id++){
  F f{};int a=id,norm=0;
  for(int i=0;i<n;i++){
   const int v[]={0,1,2,4,6};f.x[i]=v[a%5];a/=5;
  }
  for(int i=0;i<n;i++){
   int v=0;for(int j=0;j<n;j++)v+=H[i][j]*f.x[j];
   f.y[i]=v%7;norm+=f.x[i]*f.y[i];
  }
  int rem=mod(2-norm),z=mod(det*rem);
  if(n==6&&rem)continue;
  int four=0,neg=0,zero=0,two=0;bool valid=true;
  for(int j=0;j<11;j++){
   int v=0;for(int i=0;i<n;i++)v+=f.x[i]*R[i][j];v%=7;
   if(v==3||v==5){valid=false;break;}oldsign[j]=v==6?-1:v;
   if(v==4)four|=1<<j;
   if(v==6)neg|=1<<j;
   if(v==2)two|=1<<j;
   if(v==0)zero|=1<<j;
  }
  if(!valid||groups[four].empty())continue;
  for(int t=0;t<7;t++)if(t*t%7==z){
   f.tail=t;bool use=false;
   for(int k:groups[four]){
    int s=X[k].single;
    if((s&neg)||wt(two&~s)>4||wt(neg)+wt(zero&s)>7)continue;
    if(!feasible(X[k],four))continue;X[k].vec.push_back(int(forms.size()));use=true;
   }
   if(use)forms.push_back(f);
  }
 }
 which.clear();vecno.clear();
 for(int k=0;k<(int)X.size();k++)for(int v:X[k].vec){which.push_back(k);vecno.push_back(v);}
}
bool joint(const Bits&a,const Bits&b){
 for(int i=0;i<nw;i++)if(a[i]&b[i])return true;
 return false;
}
int len;
vector<Bits>edge;
void build(){
 int N=int(which.size());len=(N+63)/64;
 edge.assign(N,Bits(len));
 int di=inv[mod(det)];
 // Split the adjacency table into residue and physical tests.
 vector<array<Bits,3>> sig(forms.size());
 for(int i=0;i<(int)forms.size();i++){
   auto&f=forms[i];for(auto&r:sig[i])r.assign(len,0);
   for(int j=0;j<N;j++){
    auto&g=forms[vecno[j]];int z=di*f.tail*g.tail;
    for(int t=0;t<6;t++)z+=f.x[t]*g.y[t];
    z%=7;auto add=[&](int k){sig[i][k][j>>6]|=Word(1)<<(j&63);};
    if(z==4)add(2);else if(z<=2){add(0);add(1);}else if(z==6)add(0);
   }
 }
 for(int i=0;i<N;){
  int k=which[i];array<Bits,3>physical;for(auto&b:physical)b.assign(len,0);
  for(int j=0;j<N;){
    int u=which[j],r=wt(X[k].mask&X[u].mask);
    int h=j+int(X[u].vec.size());
    if(r<3&&joint(X[k].mat,X[u].mat))for(int p=j;p<h;p++)physical[r][p>>6]|=Word(1)<<(p&63);
    j=h;
  }
  while(i<N&&which[i]==k){
   auto&v=sig[vecno[i]];
   for(int j=0;j<len;j++)edge[i][j]=(physical[0][j]&v[0][j])|(physical[1][j]&v[1][j])|(physical[2][j]&v[2][j]);
   i++;
  }
 }
}
long long nodes;int choice[11];
L uniqueHere[12][22];
bool dfs(int depth,Bits active,const Bits&perm,L occ){
 nodes++;if(depth==9)return true;
 int r=9-depth,cost=45+11+depth-sizeL(occ);
 L singles=0,options=0;L tests[22];int nt=0;
 for(int j=0;j<11+depth;j++){
  L q=uniqueHere[depth][j];
  assert(q);
  if(!(q&(q-1)))singles|=q;else tests[nt++]=q;
 }
 int prev=-1;bool good=false;int total=0;
 for(int j=0;j<len;j++)for(Word f=active[j];f;f&=f-1){
   int i=j*64+first(f),u=which[i];
   if(u!=prev){
    prev=u;L z=pairset[X[u].mask],a=z&~occ;
    good=!(z&singles)&&a&&sizeL(a)<=cost&&joint(perm,X[u].mat);
    if(good)for(int k=0;k<nt;k++)if(!(tests[k]&~z)){good=false;break;}
    if(good){options|=a;total++;}
   }
   if(!good)active[j]^=f&-f;
 }
 if(total<r||sizeL(options)<r)return false;
 V order;Bits left=active;
 for(int color=1;;color++){
   Bits group=left;bool any=false;
   for(int k=0;k<len;++k)while(group[k]){
    any=true;Word bit=group[k]&-group[k];int i=k*64+first(bit);
    left[k]^=bit;group[k]^=bit;
    for(int j=k;j<len;++j)group[j]&=~edge[i][j];
    if(color>=r)order.push_back(i);
   }
   if(!any)break;
 }
 for(auto it=order.rbegin();it!=order.rend();it++){
   int i=*it;active[i>>6]^=Word(1)<<(i&63);
   int u=which[i];L z=pairset[X[u].mask];Bits child(len),next(nw);
   for(int j=0;j<len;j++)child[j]=active[j]&edge[i][j];
   for(int j=0;j<nw;j++)next[j]=perm[j]&X[u].mat[j];
   for(int j=0;j<11+depth;j++)uniqueHere[depth+1][j]=uniqueHere[depth][j]&~z;
   uniqueHere[depth+1][11+depth]=z&~occ;
   choice[depth]=i;
   if(dfs(depth+1,child,next,occ|z))return true;
 }
 return false;
}
int main(){
 initpairs();int last[11]{},id=0;char g[80];long long sum=0;
 while(scanf("%d",B)==1){
  for(int i=1;i<11;i++)assert(scanf("%d",B+i)==1);
  assert(scanf("%70s",g)==1);int p=0;
  for(int i=0;i<11;i++){
    assert(B[i]>0&&B[i]<4096&&wt(B[i])==3);M[i][i]=2;
    for(int j=0;j<i;j++){
     int v=g[p++]-48;assert((v>=0&&v<=2)||v==4);
     assert(wt(B[i]&B[j])==(v==4));M[i][j]=M[j][i]=v;
    }
  }
  assert(!g[p]);
  if(!equal(B,B+11,last)){domains();copy(B,B+11,last);}
  int n=pivot();assert(n==5||n==6);extensions(n);build();
  for(int i=0;i<11;i++)uniqueHere[0][i]=old[i]&~twice;
  nodes=0;Bits active(len,~Word(0));if(which.size()%64)active.back()=(Word(1)<<(which.size()%64))-1;
  bool live=dfs(0,active,Bits(nw,~Word(0)),known);
  printf("%d %d %zu %lld %d\n",id++,live,which.size(),nodes,n);fflush(stdout);sum+=live;
 }
 fprintf(stderr,"records %d unresolved %lld\n",id,sum);
}
