#include <array>
#include <vector>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
using namespace std;
using Mask=uint64_t;
int N,B,request[36],need[36],h[800][4],R[800][800],sig[800],V[10],pa[10],res[10][10],rankH,depN,rootseen;
Mask m[800],over[10];
int hh[4][4],hc[4][10],pivs[4],dc[10][10],clr[10],basisSign[10]; // basis generators are unit pivot and not reduced upward.
int inv[7]={0,1,4,5,2,3,6};
using C=array<int,10>;
int mod(int x){return(x%7+7)%7;}
unsigned long long nodes,secs,leaf,bound,rr[11];int solved;
bool rankstep(int k,int z,bool commit,int &newp,int &newd){
 int a[4];for(int i=0;i<4;i++)a[i]=h[z][i];int cc[10]={};cc[k]=1;
 for(int i=0;i<rankH;i++){int s=a[pivs[i]];if(!s)continue;for(int j=0;j<4;j++)a[j]=mod(a[j]-s*hh[i][j]);for(int j=0;j<k;j++)cc[j]=mod(cc[j]-s*hc[i][j]);}
 int p=0;while(p<4&&!a[p])p++;newp=p;newd=-1;
 if(p!=4){if(commit){pivs[rankH]=p;int d=inv[a[p]];for(int j=0;j<4;j++)hh[rankH][j]=a[j]*d%7;for(int j=0;j<10;j++)hc[rankH][j]=cc[j]*d%7;rankH++;}return true;}
 int vec[10]={};for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)vec[i]+=cc[j]*res[i][j];
 int q=0;for(int i=0;i<=k;i++)q+=cc[i]*vec[i];q%=7;
 if(q==3||q==5||q==6)return false;
 int s=(q==0?0:q==1?1:q==2?3:2);bool anchored=false;
 for(int i=0;i<depN;i++){int d=0;for(int j=0;j<=k;j++)d+=dc[i][j]*vec[j];d%=7;
  if(clr[i]){int t=inv[clr[i]]*d%7;if(t*t%7!=q)return false;if(anchored&&t!=s)return false;s=t;anchored=true;}
  else if(d)return false;
 }
 if(commit){for(int j=0;j<10;j++)dc[depN][j]=cc[j];clr[depN++]=s;}newd=s;return true;
}
void dfs(int k, vector<int> source){
 nodes++;rr[k]++;if(nodes>=bound||solved)return;
 if(k==10){for(int i=0;i<10;i++)if(sig[V[i]]&&pa[i]<0)return;leaf++;solved=1;return;}
 vector<int> Q;int deg[36]={};for(int r:source){
  auto w=m[r];bool ok=1;while(w){int j=__builtin_ctzll(w);w&=w-1;if(!need[j]){ok=false;break;}}if(!ok)continue;
  for(int j=0;j<k;j++)if(__builtin_popcountll(m[V[j]]&m[r])>=2){ok=false;break;}if(!ok)continue;
  Q.push_back(r);for(w=m[r];w;w&=w-1)deg[__builtin_ctzll(w)]++;
 }
 int v=-1;for(int u=0;u<36;u++)if(need[u]){if(deg[u]<need[u])return;if(v<0||deg[u]*need[v]<deg[v]*need[u])v=u;}
 if(v<0)return;
 vector<int> chosen;for(int r:Q)if(m[r]>>v&1)chosen.push_back(r);
 for(int z:chosen){Q.erase(find(Q.begin(),Q.end(),z));V[k]=z;pa[k]=-1;
 for(auto w=m[z];w;w&=w-1)need[__builtin_ctzll(w)]--;
 for(int j=0;j<k;j++)res[j][k]=res[k][j]=R[V[j]][z];res[k][k]=R[z][z];
 for(int a=-1;a<k;a++){if(a>=0&&(!sig[z]||!sig[V[a]]||pa[a]>=0||(m[z]&m[V[a]])))continue;if(a>=0){pa[k]=a;pa[a]=k;res[k][a]=res[a][k]=mod(R[z][V[a]]-1);}
 int opens=0;for(int j=0;j<=k;j++)opens+=sig[V[j]]&&pa[j]<0;int np,nd;if(opens<=9-k&&rankstep(k,z,true,np,nd)){
  dfs(k+1,Q);if(np==4)depN--;else rankH--;
 }
 if(a>=0){pa[a]=-1;pa[k]=-1;res[k][a]=res[a][k]=R[z][V[a]];}
 if(nodes>=bound||solved)return;
 }
 for(auto w=m[z];w;w&=w-1)need[__builtin_ctzll(w)]++;
 }
}
int main(int argc,char**argv){assert(scanf("%d%d",&N,&B)==2&&N<800);for(int j=0;j<36;j++){assert(scanf("%d",request+j)==1);need[j]=request[j];}
 for(int r=0;r<N;r++){unsigned long long v;assert(scanf("%llu%d",&v,sig+r)==2);m[r]=v;for(int&x:h[r]){assert(scanf("%d",&x)==1);}}
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){assert(scanf("%d",&R[i][j])==1);}
 vector<int>Q;for(int i=0;i<N;i++)Q.push_back(i);bound=strtoull(argv[1],0,10);dfs(0,Q);
 printf("rows %d nodes %llu leaves %llu status %s levels",N,nodes,leaf,solved?"witness":nodes==bound?"incomplete":"empty");for(auto q:rr)printf(" %llu",q);puts("");if(solved==1){for(auto v:V)printf("%d ",v);puts("");}
}
