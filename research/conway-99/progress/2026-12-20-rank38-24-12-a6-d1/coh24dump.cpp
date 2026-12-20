#include <cstdio>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdint>
#include <cassert>
using namespace std;
int n,Q[24][24],quota[30],ty[1250],forced[1250],act[1250],per[1250][4];unsigned maskW[1250];
vector<array<unsigned char,30>> banks[24];vector<int> incident[24];
long long nodes=0,sats=0;int changed=0,why=0;static const int MAXP=240;
struct Star{
 int m=0;int ids[MAXP],T[MAXP];unsigned V[MAXP];int veto[MAXP][15],bad[MAXP][MAXP];
 int target[24],countType[30],co[MAXP],path[10],did=0;bool support[MAXP]{};int forcedHere[10],nf=0,orig;
 bool take(int i){if(co[i]||countType[T[i]]==0)return false;unsigned x=V[i];while(x){int k=__builtin_ctz(x);x&=x-1;if(!target[k])return false;}return true;}
 void update(int i,int dir){unsigned x=V[i];while(x){int k=__builtin_ctz(x);x&=x-1;target[k]-=dir;}countType[T[i]]-=dir;for(int j=0;j<m;j++)if(bad[i][j])co[j]+=dir;
 if(dir>0)path[did++]=i;else did--;}
 bool dfs(){
  nodes++;if(did==10){for(int j=0;j<10;j++)support[path[j]]=true;sats++;return true;}
  int bestCost=1000000,best=-1;int op[54][MAXP],nopt[54]{};int demand[54];
  for(int j=0;j<24;j++)demand[j]=target[j];for(int j=0;j<30;j++)demand[24+j]=countType[j];
  for(int j=0;j<m;j++)if(take(j)){unsigned x=V[j];while(x){int k=__builtin_ctz(x);x&=x-1;op[k][nopt[k]++]=j;}int t=24+T[j];op[t][nopt[t]++]=j;}
  for(int k=0;k<54;k++)if(demand[k]){if(nopt[k]<demand[k])return false;int cost=nopt[k]-demand[k];if(cost<bestCost||(cost==bestCost&&demand[k]==1)){best=k;bestCost=cost;}}
  assert(best>=0);int cnt=nopt[best],need=demand[best];
  for(int j=0;j<cnt;j++){
   // At least one candidate with the chosen pivot must occur. Exclude prior tried
   // alternatives from this pivot call to prevent permuting the same chosen set.
   if(cnt-j<need)break;int i=op[best][j];update(i,1);bool r=dfs();update(i,-1);
   if(r){for(int a=0;a<j;a++)co[op[best][a]]--;return true;}co[i]++;
  }
  for(int j=0;j<=cnt-need;j++)co[op[best][j]]--;return false;
 }
 bool run(int site){
  for(int i:incident[site])if(act[i]){ids[m]=i;T[m]=ty[i];V[m]=maskW[i]^(1u<<site);if(forced[i]){if(nf==10)return false;forcedHere[nf++]=m;}m++;assert(m<MAXP);}
  if(m<10)return false;
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)bad[i][j]=__builtin_popcount(V[i]&V[j])>=2;
  for(auto &prof:banks[site]){
   memcpy(target,Q[site],sizeof target);target[site]=0;for(int i=0;i<30;i++)countType[i]=prof[i];
   memset(co,0,sizeof co);did=0;bool ok=true;
   for(int j=0;j<nf;j++){int i=forcedHere[j];if(!take(i)){ok=false;break;}update(i,1);}
   if(!ok)continue;
   if(nf==10){dfs();continue;}
   for(int i=0;i<m;i++)if(!support[i]&&take(i)){update(i,1);dfs();update(i,-1);}
  }
  bool some=false;for(int i=0;i<m;i++){if(support[i])some=true;else{if(forced[ids[i]])return false;act[ids[i]]=0;changed++;}}
  return some;
 }
};
bool capgroup(const vector<int>&vs,int q){
 int a=0,b=0;for(int i:vs){a+=act[i];b+=forced[i];}
 if(a<q||b>q)return false;
 if(a==q)for(int i:vs)if(act[i]&&!forced[i]){forced[i]=1;changed++;}
 if(b==q)for(int i:vs)if(act[i]&&!forced[i]){act[i]=0;changed++;}
 return true;
}
int main(){assert(scanf("%d",&n)==1&&n<1250);vector<int> bypair[24][24],bt[30];
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)assert(scanf("%d",&Q[i][j])==1);
 for(int i=0;i<30;i++)assert(scanf("%d",&quota[i])==1);
 for(int i=0;i<n;i++){assert(scanf("%d",&ty[i])==1);bt[ty[i]].push_back(i);act[i]=1;for(int j=0;j<4;j++){assert(scanf("%d",&per[i][j])==1);int k=per[i][j];incident[k].push_back(i);maskW[i]|=1u<<k;for(int a=0;a<j;a++)bypair[k][per[i][a]].push_back(i);}}
 for(int k=0;k<24;k++){int b;assert(scanf("%d",&b)==1);while(b--){array<unsigned char,30> row{};for(int i=0;i<10;i++){int t;assert(scanf("%d",&t)==1);row[t]++;}banks[k].push_back(row);}}
 for(int iter=0;;iter++){changed=0;
  for(int i=0;i<n;i++)if(forced[i])for(int j=0;j<n;j++)if(j!=i&&act[j]&&__builtin_popcount(maskW[i]&maskW[j])>=3){if(forced[j]){why=101;goto NO;}act[j]=0;changed++;}
  for(int i=0;i<24;i++)for(int j=0;j<i;j++)if(!capgroup(bypair[i][j],Q[i][j])){why=200+i;goto NO;}
  for(int i=0;i<30;i++)if(!capgroup(bt[i],quota[i])){why=300+i;goto NO;}
  for(int i=0;i<24;i++){Star *s=new Star();bool r=s->run(i);delete s;if(!r){why=400+i;goto NO;}}
  int a=0,b=0;for(int j=0;j<n;j++){a+=act[j];b+=forced[j];}
  if(!changed){printf("OPEN %d %d %d %lld %lld\n",iter,a,b,nodes,sats);printf("ACT");for(int x=0;x<n;x++)if(act[x])printf(" %d",x);puts("");printf("FOR");for(int x=0;x<n;x++)if(forced[x])printf(" %d",x);puts("");return 0;}
 }
 NO:printf("NO %d %lld %lld\n",why,nodes,sats);return 0;}
