// Zhang, Yongxian. Project an additional axis at the center onto the eleven old axes.
// In the central case there are eleven used labels and an unused twelfth.
// Otherwise adjoin one fresh private tip to each short block in order.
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
int ban[12],hit[4096],mates[12],ip[12][12];
bool central=false;
int y,boards,first,physical,more,peak,rank5,rank6;
long long tried;
bool viable[4096];
vector<pair<int,int>> group[2048];
int addmax(const V& cand){
 int hist[6]={};
 for(int h:cand)++hist[hit[h]];
 int s=0,left=12;
 for(int a=5;a>=0;--a){int n=min(left,hist[a]);s+=a*n;left-=n;}
 return left?-1:s;
}
// Select the W new full pairs. The one remaining new pair of a usable
// block must be its private pair. Count distinct options, not blocks.
int best_private;
void sets(const V& need,int mask,int free,int k){
 if(!k){
  ++tried;
  int pay=0;
  for(int w:need){int z=w&~mask;if(z && !(z&(z-1)))pay|=z;}
  int n=wt(pay);if(n>best_private)best_private=n;
  return;
 }
 for(int f=free;wt(f)>=k;f&=f-1)sets(need,mask|(f&-f),f&(f-1),k-1);
}
void check_matching(const V& input){
 ++physical;V cand;
 for(int m:input){
  bool ok=true;
  for(int i=m;i;i&=i-1)if(m&mates[low(i)]){ok=false;break;}
  if(ok)cand.push_back(m);
 }
 int budget=6-y;
 if(addmax(cand)<60-4*budget)return;
 ++more;
 int np=0;
 for(int i=0;i<12;++i)for(int j=0;j<i;++j){
  int bit=0;
  if(!(((ban[i]|mates[i])>>j)&1))bit=1<<np++;
  ip[i][j]=ip[j][i]=bit;
 }
 assert(np==27);
 int all=0;V need;
 for(int h:cand){
  int t=0;
  for(int a=h;a;a&=a-1)for(int b=a&(a-1);b;b&=b-1)t|=ip[low(a)][low(b)];
  assert(wt(t)+hit[h]==6);
  all|=t;
  if(wt(t)<=budget+1)need.push_back(t);
 }
 if(wt(all)<budget+12)return;
 best_private=0;sets(need,0,all,budget);
 peak=max(peak,best_private);
 if(best_private>=12){fprintf(stderr,"held at %d with %d private options\n",boards,best_private);exit(1);}
}
void match(int unused,const V& cand){
 if(!unused){check_matching(cand);return;}
 int i=low(unused);unused^=1<<i;
 for(int f=unused&~ban[i];f;f&=f-1){
  int j=low(f);mates[i]=1<<j;mates[j]=1<<i;
  match(unused^(1<<j),cand);
 }
}
void domains(){
 for(auto& a:group)a.clear();
 fill(ban,ban+12,0);
 for(int a:B)for(int k=a;k;k&=k-1)ban[low(k)]|=a;
 for(int t=0;t<4096;t++)if(wt(t)==4){
  int f=0,p=0;bool ok=true;
  for(int i=0;i<11;i++){
   int r=wt(B[i]&t);
   if(r>2){ok=false;break;}
   if(r==2)f|=1<<i;
   if(r==1)p|=1<<i;
  }
  if(!ok||wt(f)>=6)continue;
  hit[t]=wt(f);group[f].push_back({p,t});
 }
}
void evaluate(){
 int n=pivot();
 assert(n==5||n==6);
 rank5+=(n==5);rank6+=(n==6);
 fill(viable,viable+4096,false);
 for(int id=0;id<(n==6?15625:3125);id++){
  int code=id,u[6],norm=0;
  for(int i=0;i<n;i++){
   int vals[5]={0,1,2,4,6};u[i]=vals[code%5];code/=5;
   norm+=H[i][i]*u[i]*u[i];for(int j=0;j<i;j++)norm+=2*u[i]*u[j]*H[i][j];
  }
  int rem=mod(2-norm),z=mod(det*rem);
  if((n==6&&rem)||(n==5&&z!=0&&z!=1&&z!=2&&z!=4))continue;
  int four=0,neg=0,zero=0,two=0;bool ok=true;
  for(int j=0;j<11;j++){
   int v=0;for(int i=0;i<n;i++)v+=u[i]*R[i][j];v%=7;
   if(v==3||v==5){ok=false;break;}
   if(v==4)four|=1<<j;
   if(v==6)neg|=1<<j;
   if(v==2)two|=1<<j;
   if(v==0)zero|=1<<j;
  }
  if(!ok)continue;
  for(auto [single,t]:group[four]){
   if(single&neg)continue;
   if(wt(two&~single)>4||wt(neg)+wt(zero&single)>7)continue;
   viable[t]=true;
  }
 }
 V v;for(int t=0;t<4096;t++)if(viable[t])v.push_back(t);
 if(addmax(v)<36+4*y)return;
 ++first;match(4095,v);
}
int main(int argc,char**argv){
 assert(argc==2);y=atoi(argv[1]);central=(y==0);if(central)y=1;assert(y==1||y==2);
 int S[11],last[11]={};char g[128];
 while(scanf("%d",S)==1){
  for(int i=1;i<11;i++)assert(scanf("%d",S+i)==1);
  assert(scanf("%100s",g)==1);
  int k=central?11:10,u=0;
  for(int i=0;i<11;i++){
   B[i]=S[i];assert(0<B[i]&&B[i]<(central?2048:1024));
   if(wt(B[i])==2)B[i]|=1<<k++;
   assert(wt(B[i])==3);M[i][i]=2;
   for(int j=0;j<i;j++){
    int x=g[u++]-'0';assert(x==0||x==1||x==2||x==4);M[i][j]=M[j][i]=x;
    assert(wt(B[i]&B[j])==(x==4));
   }
  }
  assert(!g[u]&&k==10+y);
  if(!equal(B,B+11,last)){domains();copy(B,B+11,last);}
  evaluate();boards++;
 }
 printf("peripheral %d records %d r5 %d r6 %d initial %d match %d residual %d tested %lld max %d\n",central?0:y,boards,rank5,rank6,first,physical,more,tried,peak);
}
