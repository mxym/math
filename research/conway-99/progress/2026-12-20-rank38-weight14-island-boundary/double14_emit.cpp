#include <array>
#include <vector>
#include <cstdio>
#include <algorithm>
#include <cassert>
#include <functional>
#include <cstdint>
using namespace std;
using T=array<int,7>;int seen[14][14],old[21],h[7][2],EH[7][2],EN[7][2],rsize,valids[7][128];T P;int card(int x){return __builtin_popcount((unsigned)x);}int sym(int i,int j){return old[i]>>j&1;}int ca(int i,int j){return 2-sym(i,j)-card(old[i]&old[j]);}
void edge(int i,int j){old[i]|=1<<j;old[j]|=1<<i;}
// Unit-capacity bipartite transportation with at most fourteen single sites to choose.
bool trans(T r,T c,int mark,int which){
 int masks[7]={};for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(seen[i][j]&& (!(mark>>i&1)||!(mark>>(7+j)&1)))masks[i]|=1<<j;
 int Q=0;for(int i=0;i<7;i++){Q+=r[i];if(r[i]<0||c[i]<0)return false;}
 for(int s=1;s<128;s++){int d=0,t[7]={};for(int i=0;i<7;i++)if(s>>i&1){d+=r[i];for(int w=masks[i];w;w&=w-1)t[__builtin_ctz(w)]++;}
  int v=0;for(int j=0;j<7;j++)v+=min(c[j],t[j]);if(v<d)return false;}
 return true;
}
vector<int> baseZ; unsigned long long levels[5]{},projs[5]{},substeps[5]{};int totalok,totallabel;vector<array<int,3>> EI;
void init(){
 fill(old,old+21,0);for(auto&t:seen)fill(t,t+14,0);const int es[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}};
 for(auto&v:es){edge(v[0],v[1]);edge(v[0]+7,v[1]+7);}edge(0,7);
 int k=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)if(ca(i,j)>0){h[k][0]=i;h[k++][1]=j;}assert(k==7);
 for(int i=0;i<7;i++){for(int j:h[i])edge(j,i+14);for(int j:h[P[i]])edge(j+7,i+14);}
 for(int i=0;i<7;i++)for(int j=0;j<7;j++){seen[i][j]=ca(i,7+j);assert(seen[i][j]>=0);}
 baseZ.clear();
 for(int s=0;s<128;s++){T a,b;a.fill(2);b.fill(2);bool ok=true;for(int i=0;i<7;i++)if(s>>i&1){
  for(int j:h[i])a[j]--;for(int j:h[P[i]])b[j]--;
  for(int j=0;j<i;j++)if((s>>j&1)&&ca(14+i,14+j)==0)ok=false;}
  if(ok&&trans(a,b,0,0))baseZ.push_back(s);}
 for(int i=0;i<7;i++)for(int s=0;s<128;s++){
  valids[i][s]=0;if((s>>i&1)||card(s)>3)continue;bool ok=1;T a,b;
  for(int j=0;j<7;j++){a[j]=ca(14+i,j);b[j]=ca(14+i,j+7);}
  for(int j=0;j<7;j++)if(s>>j&1){if(ca(14+i,14+j)<=0)ok=0;
   for(int k:h[j])a[k]--;for(int k:h[P[j]])b[k]--;
   for(int k=0;k<j;k++)if((s>>k&1)&&ca(14+k,14+j)<=0)ok=0;}
  if(ok&&trans(a,b,old[14+i],1))valids[i][s]=1;
 }
}
int main(){
 FILE*zz=fopen("double14-accepted.tsv","w");FILE*f=fopen("double14-reps.txt","r");assert(f);
 while(fscanf(f,"%d",P.data())==1){for(int i=1;i<7;i++)assert(fscanf(f,"%d",&P[i])==1);assert(fscanf(f,"%d",&rsize)==1);init();EI.clear();
 for(int i=0;i<7;i++)for(int j=0;j<i;j++)if(ca(14+i,14+j)>0)EI.push_back({i,j,0});
 unsigned long long keep[4]={};T adj{};
 function<void(int,int)> go=[&](int st,int k){
  levels[k]++;bool ok=1;for(int i=0;i<7;i++)if(!valids[i][adj[i]])ok=0;
  vector<int>Z;int cap[7][7]{};if(ok)for(int i=0;i<7;i++)for(int j=0;j<i;j++){
   cap[i][j]=ca(14+i,14+j)-(adj[i]>>j&1)-card(adj[i]&adj[j]);if(cap[i][j]<0)ok=false;}
  if(ok){projs[k]++;for(int s:baseZ){bool good=1;for(int i=0;i<7;i++)for(int j=0;j<i;j++)if((s>>i&1)&&(s>>j&1)&&!cap[i][j])good=0;if(good)Z.push_back(s);}
   // For a fixed double i, its required 4+d Z-neighbors can cover no more than the pair capacities with the other doubles. Weighted average over all Z-types gives further subset inequalities.
   for(int m=1;m<128&&ok;m++){int need=0;for(int i=0;i<7;i++)if(m>>i&1)need+=4+card(adj[i]);int a=need/17,b=need%17,minz=(17-b)*a*(a-1)/2+b*a*(a+1)/2,budget=0,mx=0;for(int i=0;i<7;i++)for(int j=0;j<i;j++)if((m>>i&1)&&(m>>j&1))budget+=cap[i][j];for(int s:Z)mx=max(mx,card(s&m));if(minz>budget||need>17*mx)ok=0;}
   if(ok){keep[k]++;substeps[k]++;for(auto v:P)fprintf(zz,"%d ",v);for(auto v:adj)fprintf(zz,"%d ",v);fprintf(zz,"%d\n",rsize);}}
  if(k==3)return;
  for(int u=st;u<(int)EI.size();u++){auto [i,j,z]=EI[u];adj[i]^=1<<j;adj[j]^=1<<i;go(u+1,k+1);adj[i]^=1<<j;adj[j]^=1<<i;}
 };
 go(0,0);auto sm=keep[0]+keep[1]+keep[2]+keep[3];totalok+=(sm!=0);totallabel+=(sm?rsize:0);for(int i:P)printf("%d ",i);printf("%d %zu %llu %llu %llu %llu\n",rsize,baseZ.size(),keep[0],keep[1],keep[2],keep[3]);}
 fprintf(stderr,"surviving permutations %d %d\n",totalok,totallabel);for(int j=0;j<4;j++)fprintf(stderr,"%d %llu %llu %llu\n",j,levels[j],projs[j],substeps[j]);
}
