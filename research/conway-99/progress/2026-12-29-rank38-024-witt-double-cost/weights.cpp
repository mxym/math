#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
int r,n,rad,A[13][13],m[13],room[8192]; vector<int> sets[13]; bool front[21][61][191]={};long long assignments,checks;
void visit(int j,int k,int z,int t){
 if(j==n){
  assert(k<=20 && z<=60 && t+z<=k*(k-1)/2);
  // If radical lifts exist, none of equal projected signatures have been
  // silently identified: any integer redistribution of their same-class pairs.
  for(int a=(rad?0:z);a<=z;a++)front[k][a][t+z-a]=true;
  assignments++;return;
 }
 int hi=4,adj=0;for(int l:sets[j])hi=min(hi,room[l]);
 for(int i=0;i<j;i++)if(A[j][i])adj+=m[i];
 for(int c=(j<r);c<=hi;c++){m[j]=c;for(int l:sets[j])room[l]-=c;visit(j+1,k+c,z+c*(c-1)/2,t+c*adj);for(int l:sets[j])room[l]+=c;}
}
int main(){
 int nf,nfam=0;assert(scanf("%d",&nf)==1 && nf>0);vector<array<int,8>>fs(nf);
 for(auto &f:fs)for(int &v:f){assert(scanf("%d",&v)==1&&v>=0);}
 while(scanf("%d%d%d",&r,&n,&rad)==3){
  ++nfam;assert(1<=r&&r<=5&&r<=n&&n<=13&&(rad==0||rad==1));
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){assert(scanf("%d",&A[i][j])==1&&abs(A[i][j])<=1);}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)assert(A[i][j]==A[j][i]&&(i!=j||A[i][j]==1));
  vector<int> sub;
  for(int w=1;w<(1<<n);w++){int h=__builtin_ctz(w);bool yes=true;
   for(int j=h;j<n&&yes;j++)if(w>>j&1)for(int k=j+1;k<n;k++)if(w>>k&1)if(A[h][j]*A[h][k]*A[j][k]!=1)yes=false;
   if(yes)sub.push_back(w);}
  for(int i=0;i<n;i++)sets[i].clear();int nc=0;
  for(int x:sub){bool ext=false;for(int y:sub)if(x!=y&&(x&y)==x)ext=true;
   if(!ext){for(int j=0;j<n;j++)if(x>>j&1)sets[j].push_back(nc);room[nc++]=4;}}
  visit(0,0,0,0);
 }
 assert(nfam==2061);front[0][0][0]=true;
 int kmax=0,n19=0,n20=0;
 for(int k=0;k<=20;k++)for(int z=0;z<=60;z++)for(int t=0;t<=190;t++)if(front[k][z][t]){
  int o=k*(k-1)/2-z-t;assert(o>=0);int h=max(0,6*k-75-2*t),j=max(0,6*k-75-t),a=max(0,6*k-75-z-t);
  for(auto f:fs){assert(f[0]*k<=f[1]*z+f[2]*t+f[3]*o+f[4]*h+f[5]*j+f[6]*a+f[7]);checks++;}
  if(k==19){assert(z==27 && t==0 && h==39);n19++;}
  if(k==20){assert(z==30 && t==0 && h==45);n20++;}
  kmax=max(kmax,k);
 }
 assert(kmax==20&&n19==1&&n20==1);printf("PASS %d families, %lld integer physical multiplicity records, %d nonnegative tariffs, %lld exact price checks; masses 19 and 20 need 39 and 45 native doubled flags.\n",nfam,assignments,nf,checks);
}
