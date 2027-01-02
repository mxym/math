// Enumeration of the only 3+10 profile left in the single-path m=5 five-flag case.
#include <array>
#include <cassert>
#include <cstdio>
#include <algorithm>
#include <map>
using namespace std;
int A[9],B[10],UA[9]={2,5,2,16,8,64,32,256,128},UB[10];
const int target[3]={4,3,3},need[5]={2,2,3,1,2}; // occupied extra blocks; fr never misses further
long long ct[20],buckets[10];
int pc(int x){return __builtin_popcount(x);}
bool compatible(int assigned){
 for(int i=0;i<assigned;i++)for(int k=0;k<i;k++)if(pc(A[i]&A[k])+pc(UA[i]&UA[k])>2-((UA[i]>>k)&1))return false;
 for(int j=0;j<10;j++)for(int k=0;k<j;k++)if(pc(B[j]&B[k])>2-((UB[j]>>k)&1))return false;
 for(int i=0;i<assigned;i++)for(int j=0;j<10;j++)if(pc(UA[i]&B[j])+pc(UB[j]&A[i])>2-((A[i]>>j)&1))return false;
 return true;
}
bool flow(int n,int d[],int u[],int row[],int col[],int residual) {
 // For each old vertex, charge the two-step contacts to the other old vertices
 // from all opposite old neighbors, plus 3 per opposite residual neighbor.
 for(int i=0;i<n;i++){
  int used=3*(4+pc(u[i])-pc(row[i]));
  for(int s=row[i];s;s&=s-1)used+=pc(col[__builtin_ctz(s)])-1;
  for(int j=0;j<n;j++)if(i!=j)used+=pc(u[i]&u[j]);
  if(used>2*(n-1)-pc(u[i]))return false;
 }
 return true;
}
int Bm[10]={1,1,4,4,0,1,2,2,3,4}; // path mask at each old negative.
int leftc[5]; // residual occupied count
bool deck(int n,int nd,int row[],int col[],int u[],int otheru[],int req, bool neg){
 // n old points on destination (chosen subset of n); nd old points on source.
 // Only need existence; try every unordered family of req distinct four-subsets.
 int left[10],room[10][10]{},types[8]{}; int op[220],nn=0;
 for(int i=0;i<n;i++){
  left[i]=4+pc(u[i])-pc(col[i]); if(left[i]<0||left[i]>req)return false;
  for(int j=0;j<i;j++){room[i][j]=2-(u[i]>>j&1)-pc(u[i]&u[j])-pc(col[i]&col[j]);if(room[i][j]<0)return false;}
 }
 if(neg){types[2]=2;types[5]=1;types[6]=1;}
 for(int m=0;m<(1<<n);m++)if(pc(m)==4){
  if(neg&&!types[m&7])continue;
  bool ok=true;
  for(int i=0;i<n;i++){
   if(pc(u[i]&m)>2-(m>>i&1))ok=false;
   if(m>>i&1){
    if(!left[i])ok=false;
    for(int j=0;j<i;j++)if((m>>j&1)&&!room[i][j])ok=false;
   }
  }
  for(int j=0;j<nd;j++)if(pc(row[j]&m)>2)ok=false;
  if(ok)op[nn++]=m;
 }
 int rr[5]{};
 auto rec=[&](auto self,int k,int start)->bool{
  if(k==req)return true; // total demand implies all residual degrees exact
  for(int t=start;t<nn;t++){
   int m=op[t];if(neg&&!types[m&7])continue;
   bool ok=true;
   for(int z=0;z<k;z++)if(pc(m&rr[z])>2)ok=false;
   for(int i=0;i<n;i++)if(m>>i&1){
    if(!left[i])ok=false;
    for(int j=0;j<i;j++)if((m>>j&1)&&!room[i][j])ok=false;
   }
   if(!ok)continue;
   for(int i=0;i<n;i++)if(m>>i&1){
    left[i]--;for(int j=0;j<i;j++)if(m>>j&1)room[i][j]--;
   }
   if(neg)types[m&7]--;
   rr[k]=m;if(self(self,k+1,t+1))return true;
   if(neg)types[m&7]++;
   for(int i=0;i<n;i++)if(m>>i&1){
    left[i]++;for(int j=0;j<i;j++)if(m>>j&1)room[i][j]++;
   }
  }
  return false;
 };
 return rec(rec,0,0);
}
void done(){
 ct[0]++;
 if(!flow(9,0,UA,A,B,0) ||!flow(10,0,UB,B,A,0))return;
 ct[1]++;
 if(!deck(9,10,B,A,UA,UB,4,true))return;
 ct[2]++;
 if(!deck(10,9,A,B,UB,UA,5,false))return;
 ct[3]++;
}
void rec(int k){
 if(k==3){done();return;}
 for(int g=0;g<32;g++)if(pc(g)==target[k]){
  bool ok=true;for(int j=0;j<5;j++)if(leftc[j]-(g>>j&1)<0||leftc[j]-(g>>j&1)>2-k)ok=false;
  if(!ok)continue;
  for(int j=0;j<5;j++)leftc[j]-=g>>j&1;
  // Every occupied block is size two. Neither old lane endpoint can cap
  // this negative edge; the paying caps are on the path and two are unpaid.
  for(int s=0;s<(1<<(2*pc(g)));s++){
   int a=0,b=0,ss=s,i=3+k*2;
   for(int j=0;j<5;j++)if(g>>j&1){a|=1<<(2*j+(ss&1));b|=1<<(2*j+(ss>>1&1));ss>>=2;}
   if(a>b)continue; // free exchange of endpoints in this positive pair
   A[i]=a;A[i+1]=b;
   for(int j=0;j<10;j++)B[j]|=((a>>j&1)<<i)|((b>>j&1)<<(i+1));
   if(compatible(i+2))rec(k+1);
   for(int j=0;j<10;j++)B[j]&=(1<<i)-1;
   A[i]=A[i+1]=0;
  }
  for(int j=0;j<5;j++)leftc[j]+=g>>j&1;
 }
}
int main(){
 for(int j=0;j<10;j++){UB[j]=1<<(j^1);B[j]=Bm[j];for(int i=0;i<3;i++)A[i]|=(B[j]>>i&1)<<j;}
 assert(compatible(3));copy(need,need+5,leftc);rec(0);
 for(int i=0;i<4;i++)printf("%lld ",ct[i]);puts("");
}

