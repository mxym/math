#include <vector>
#include <cstdio>
#include <algorithm>
using namespace std;
int m,n,k,idx[40],cap[40],w[40][40],a[40],b[40],mn[41][40],mx[41][40],sol[40],N;
vector<unsigned char> out;
void dfs(int s){
 for(int j=0;j<k;j++)if(mx[s][j]<a[j]||mn[s][j]>b[j])return;
 if(s==n){for(int j=0;j<m;j++)out.push_back(sol[j]);++N;return;}
 int i=idx[s];
 for(int u=0;u<=cap[s];u++){
  sol[i]=u;dfs(s+1);
  if(u<cap[s])for(int j=0;j<k;j++) {a[j]-=w[s][j];b[j]-=w[s][j];}
 }
 for(int j=0;j<k;j++){a[j]+=cap[s]*w[s][j];b[j]+=cap[s]*w[s][j];}
 sol[i]=0;
}
int main(){
 if(scanf("%d",&m)!=1)return 1;
 for(int t=0;t<m;t++){
  scanf("%d%d",&n,&k);for(int j=0;j<k;++j)scanf("%d%d",a+j,b+j);
  for(int s=0;s<n;s++){scanf("%d%d",idx+s,cap+s);for(int j=0;j<k;j++)scanf("%d",&w[s][j]);}
  for(int j=0;j<k;j++)mn[n][j]=mx[n][j]=0;
  for(int s=n-1;s>=0;s--)for(int j=0;j<k;j++){
    mn[s][j]=mn[s+1][j]+min(0,cap[s]*w[s][j]);mx[s][j]=mx[s+1][j]+max(0,cap[s]*w[s][j]);}
  N=0;out.clear();dfs(0);fwrite(&N,4,1,stdout);fwrite(out.data(),1,out.size(),stdout);
 }
}
