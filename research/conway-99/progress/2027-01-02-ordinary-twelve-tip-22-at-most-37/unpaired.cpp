// Zhang, Yongxian. Search for thirteen more axes, omitting both a tip and its mate.
// The pivot/inverse calculation is from the published thirteen-tip exclusion.
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <array>
#include <cassert>
#include <map>
using namespace std;
int M[9][9],B[9],J[6],R[6][9],H[6][6];
int mod(int n){return (n%7+7)%7;}
int wt(int x){return __builtin_popcount((unsigned)x);}
int low(int x){return __builtin_ctz((unsigned)x);}
int det;
int pivot(){
 int A[9][9];for(int i=0;i<9;++i) for(int j=0;j<9;++j) A[i][j]=M[i][j];
 int n=0;
 for(int j=0;j<9;j++){
  int z=n;while(z<9&&!A[z][j])z++;if(z==9)continue;
  assert(n<6);J[n]=j;
  for(int k=0;k<9;k++)swap(A[n][k],A[z][k]);
  for(int i=n+1;i<9;i++){int u=A[i][j];for(int k=j;k<9;k++)A[i][k]=mod(A[n][j]*A[i][k]-u*A[n][k]);}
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
  for(int k=0;k<9;k++){int z=0;for(int j=0;j<n;j++)z+=H[i][j]*M[J[j]][k];R[i][k]=mod(z);}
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
L pairset[16384],old[9];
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
 for(int i=0;i<9;++i){old[i]=pairset[B[i]|8192];twice|=old[i]&known;known|=old[i];}
 assert(sizeL(known)>=36&&sizeL(known)<=38);
 mats.clear();pm(4095,0);assert(mats.size()>0);
 nw=int(mats.size()+63)/64;
 X.clear();
 int used=0;for(int b:B)used|=b;
 assert(wt(used)>=10&&wt(used)<=11);
 for(int m=0;m<4096;m++)if(wt(m)==4&&wt(m|used)<=11){
  int p=0,q=0;bool valid=true;
  for(int j=0;j<9;++j){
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
void extensions(int n){
 forms.clear();for(auto&t:X)t.vec.clear();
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
  for(int j=0;j<9;j++){
   int v=0;for(int i=0;i<n;i++)v+=f.x[i]*R[i][j];v%=7;
   if(v==3||v==5){valid=false;break;}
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
    X[k].vec.push_back(int(forms.size()));use=true;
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
long long nodes;int choice[13];
L uniqueHere[14][22];
bool dfs(int depth,Bits active,const Bits&perm,L occ){
 nodes++;if(depth==13)return true;
 int r=13-depth,cost=40+9+depth-sizeL(occ);
 L singles=0,options=0;L tests[22];int nt=0;
 for(int j=0;j<9+depth;j++){
  L q=uniqueHere[depth][j];
  assert(q);
  if(!(q&(q-1)))singles|=q;else tests[nt++]=q;
 }
 int used=0;for(int b:B)used|=b;
 for(int j=0;j<depth;j++)used|=X[which[choice[j]]].mask;
 int prev=-1;bool good=false;int total=0;
 for(int j=0;j<len;j++)for(Word f=active[j];f;f&=f-1){
   int i=j*64+first(f),u=which[i];
   if(u!=prev){
    prev=u;L z=pairset[X[u].mask],a=z&~occ;
    good=wt(X[u].mask|used)<=11&&!(z&singles)&&a&&sizeL(a)<=cost&&joint(perm,X[u].mat);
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
   for(int j=0;j<9+depth;j++)uniqueHere[depth+1][j]=uniqueHere[depth][j]&~z;
   uniqueHere[depth+1][9+depth]=z&~occ;
   choice[depth]=i;
   if(dfs(depth+1,child,next,occ|z))return true;
 }
 return false;
}
struct Entry{int k;F f;};
map<int,vector<Entry>> ext;
int vv[9];
void enumr(int k,int i,int neg,int extra,int split) {
 int t=X[k].mask;
 if(neg>7||extra>4)return;
 if(i<9){
  int r=wt(B[i]&t);
  for(int v:{0,1,2,4,6}){
   if((v==4)!=(r==2)||(r==1&&v==6))continue;
   vv[i]=v;enumr(k,i+1,neg+(v==6||(r==1&&v==0)),extra+(r==0&&v==2),split);
  }
  return;
 }
 F f{};int norm=0;
 for(int j=0;j<4;j++)f.x[j]=vv[J[j]];
 for(int j=0;j<4;j++){
    int v=0;for(int a=0;a<4;a++)v+=H[j][a]*f.x[a];
    f.y[j]=mod(v);norm+=f.x[j]*f.y[j];
 }
 int rem=mod(2-norm);int c=0,beta=0;
 for(int h=0;h<9;h++){
   int a=vv[h];for(int j=0;j<4;j++)a-=f.x[j]*R[j][h];
   int diff=mod(a);if(!beta&&diff)beta=diff;
   if(beta&&!split)return;
   c=c*7+mod(diff*inv[beta]);
 }
 auto add=[&](int key,int h,int a,int b,int d){
   f.x[4]=h;f.x[5]=a;f.y[4]=b;f.y[5]=d;ext[key].push_back({k,f});
 };
 if(!beta){
   for(int a=0;a<7;a++)for(int b=0;b<7;b++){
     if(!split&&mod(a*a+b*b)==rem)add(0,a,b,a,b);
     if(split&&mod(2*a*b)==rem)add(0,a,b,b,a);
     if(split&&b==0&&!rem)add(-1,a,0,0,a);
   }
 }else{
   int a=mod(4*rem*inv[beta]);add(c,a,beta,beta,a);
 }
}
bool test4(){
 int split=mod(det)==3 || mod(det)==5 || mod(det)==6;
 ext.clear();for(int k=0;k<(int)X.size();k++)enumr(k,0,0,0,split);
 nodes=0;
 ext[0];ext[-1];
 for(auto&[c,vs]:ext)if(c>=0){
  forms.clear();for(auto&t:X)t.vec.clear();
  auto add=[&](auto&lst){for(auto&v:lst){X[v.k].vec.push_back(forms.size());forms.push_back(v.f);}};
  add(vs);if(c)add(ext[-1]);
  which.clear();vecno.clear();
  for(int i=0;i<(int)X.size();i++)for(int v:X[i].vec){which.push_back(i);vecno.push_back(v);}
  
  if(which.size()<13) continue;
  build();
  for(int i=0;i<9;i++)uniqueHere[0][i]=old[i]&~twice;
  Bits active(len,~Word(0));if(which.size()%64)active.back()=(Word(1)<<(which.size()%64))-1;
  if(dfs(0,active,Bits(nw,~Word(0)),known)){fprintf(stderr,"held %d\n",c);return true;}
 }
 
 return false;
}

int main(){
 initpairs();int last[9]{},id=0;char g[80];long long sum=0;
 while(scanf("%d",B)==1){
  for(int i=1;i<9;i++)assert(scanf("%d",B+i)==1);
  assert(scanf("%70s",g)==1);int p=0;
  for(int i=0;i<9;i++){
    assert(B[i]>0&&B[i]<4096&&wt(B[i])==3);M[i][i]=2;
    for(int j=0;j<i;j++){
     int v=g[p++]-48;assert((v>=0&&v<=2)||v==4);
     assert(wt(B[i]&B[j])==(v==4));M[i][j]=M[j][i]=v;
    }
  }
  assert(!g[p]);
  if(!equal(B,B+9,last)){domains();copy(B,B+9,last);}
  int n=pivot();if(n==4){bool live=test4();printf("%d %d 0 %lld %d\n",id++,live,nodes,n);fflush(stdout);sum+=live;continue;}assert(n==5||n==6);extensions(n);build();
  for(int i=0;i<9;i++)uniqueHere[0][i]=old[i]&~twice;
  nodes=0;Bits active(len,~Word(0));if(which.size()%64)active.back()=(Word(1)<<(which.size()%64))-1;
  bool live=dfs(0,active,Bits(nw,~Word(0)),known);
  printf("%d %d %zu %lld %d\n",id++,live,which.size(),nodes,n);fflush(stdout);sum+=live;
 }
 fprintf(stderr,"records %d unresolved %lld\n",id,sum);
}
