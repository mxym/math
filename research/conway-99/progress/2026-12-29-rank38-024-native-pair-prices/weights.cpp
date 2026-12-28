#include <algorithm>
#include <cassert>
#include <cstdio>
#include <vector>
using namespace std;
// Exact weighted extension, not a graph-realizability oracle.
static const int fac[][4]={{4,2,1,30},{9,3,1,90},{9,9,4,45},{15,12,5,90},{5,4,0,60}};
int r,n,A[10][10],mult[10],room[1024]; vector<int> sets[10]; long long leaves=0; int families=0,byrank[6]={};
void visit(int i,int size,int native,int nonnative){
 if(i==n){
  assert(size<=20);
  for(auto &f: fac) assert(f[0]*size<=f[1]*native+f[2]*nonnative+f[3]);
  ++leaves;return;
 }
 int upper=4, adj=0;
 for(int j:sets[i])upper=min(upper,room[j]);
 for(int j=0;j<i;j++)if(A[j][i]!=0)adj+=mult[j];
 // First r indices are the actually chosen, distinct pivot rows.
 for(int m=(i<r?1:0);m<=upper;m++){
  mult[i]=m;for(int j:sets[i])room[j]-=m;
  visit(i+1,size+m,native+m*(m-1)/2,nonnative+m*adj);
  for(int j:sets[i])room[j]+=m;
 }
}
int main(){
 while(scanf("%d%d",&r,&n)==2){
  assert((r==4||r==5)&&r<=n&&n<=10);++families;++byrank[r];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){assert(scanf("%d",&A[i][j])==1);assert(-1<=A[i][j]&&A[i][j]<=1);}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)assert(A[i][j]==A[j][i] && (i!=j||A[i][j]==1));
  vector<int> coherent;
  for(int mask=1;mask<(1<<n);mask++){
   int h=__builtin_ctz(mask); bool ok=true;
   for(int j=h;j<n;j++)if((mask>>j)&1)for(int k=j+1;k<n;k++)if((mask>>k)&1)
    if(A[h][j]*A[h][k]*A[j][k]!=1)ok=false;
   if(ok)coherent.push_back(mask);
  }
  int num=0;for(int i=0;i<n;i++)sets[i].clear();
  for(int a:coherent){bool maximal=true;for(int b:coherent)if(a!=b&&(a&b)==a)maximal=false;
   if(maximal){for(int i=0;i<n;i++)if(a>>i&1)sets[i].push_back(num);room[num++]=4;}
  }
  visit(0,0,0,0);
 }
 assert(families==760&&byrank[4]==9&&byrank[5]==751);
 printf("PASS %d families, %lld allowed multiplicity assignments, five exact integer prices.\n",families,leaves);
}
