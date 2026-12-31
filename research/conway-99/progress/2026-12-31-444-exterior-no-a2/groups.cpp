#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <array>
#include <vector>
#include <algorithm>
using namespace std;using U=unsigned;using L=unsigned long long;int activeid;int ncomplete=0, balanced=0, paid=0; long long countall=0;
int pc(U v){return __builtin_popcount(v);}int gu[]={10,17,96,1,2,4,4};
int o,a,b,rt,B[7],pp[8],far4[4],P[15],needP[8],remX[10];U adj[25];vector<array<int,6>> graphs;
void edge(int v,int w){adj[v]^=1u<<w;adj[w]^=1u<<v;}
bool allowed(){for(int i=0;i<25;i++)for(int j=0;j<i;j++)if(pc(adj[i]&adj[j])>2-(int)(adj[i]>>j&1))return false;return true;}
bool pslots(int v){if(v==8){if(!allowed())return false;ncomplete++;for(int p=0;p<8;p++)if(pp[p]==2)
  if(pc(adj[p]&((1u<<a)|(31u<<15)))!=1||pc(adj[p]&((1u<<b)|(31u<<20)))!=1)return false;
 balanced++;
 for(int s:{a,b}){
   unsigned X=(1u<<a)|(1u<<b)|(1023u<<15);
   int need=0,capacity=0;
   for(int v=0;v<25;v++)if((X>>v&1)&&(adj[s]>>v&1)&&!(adj[s]&adj[v]))need++;
   for(int p=0;p<8;p++)if(!(adj[s]>>p&1))capacity+=2-pc(adj[s]&adj[p]);
   if(need>capacity)return false;
 }
 paid++;return false;}
 vector<int>opts;for(int i=0;i<10;i++)if(remX[i])opts.push_back(i);
 int n=needP[v];if(n==0)return pslots(v+1);for(int mask=0;mask<(1<<(int)opts.size());mask++)if(pc(mask)==n){
 for(int j=0;j<(int)opts.size();j++)if(mask>>j&1){int k=opts[j];remX[k]--;edge(v,15+k);}
 bool s=pslots(v+1);for(int j=0;j<(int)opts.size();j++)if(mask>>j&1){int k=opts[j];remX[k]++;edge(v,15+k);}
 if(s)return true;
 }return false;}
bool fslots(int j,int used0,int used1){if(j==8){
 for(int i=0;i<10;i++){int v=15+i;remX[i]=pc(adj[v]&(127<<8))-1;if(remX[i]<0||remX[i]>1)return false;}if(!allowed())return false;
 return pslots(0);
 }
 int side=j/4,x=far4[j%4],u=side?b:a,used=side?used1:used0;
 if(adj[x]>>u&1)return fslots(j+1,used0,used1);
 for(int w=0;w<5;w++)if(!(used>>w&1)){int v=15+5*side+w;edge(x,v);bool s=fslots(j+1,side?used0:used|(1<<w),side?used|(1<<w):used1);edge(x,v);if(s)return true;}return false;}
bool run(){
 for(int i=0;i<15;i++)adj[i]=0;
 for(int i=0;i<7;i++) {for(int p=0;p<8;p++)if(B[i]>>p&1)edge(8+i,p);for(int j=0;j<i;j++)if(gu[i]>>j&1)edge(i+8,j+8);}
 int nf=0;for(int i=8;i<15;i++)if(i!=a&&i!=b&&i!=o)far4[nf++]=i;
 for(int p=0;p<8;p++){needP[p]=pp[p]-(adj[p]>>a&1)-(adj[p]>>b&1);if(needP[p]<0)return false;}
 if(adj[o]>>a&1||adj[o]>>b&1)return false;
 for(auto G:graphs)for(int swap=0;swap<2;swap++){
 array<int,6>g{};for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(G[i]>>j&1)g[swap?j:i]|=1<<(swap?i:j);
 int mx=-1,my=-1;for(int i=0;i<6;i++)if(pc(g[i])==4)mx=i;
 for(int j=0;j<6;j++){int v=0;for(int i=0;i<6;i++)v+=g[i]>>j&1;if(v==4)my=j;}
 if((g[mx]>>my&1)!=(adj[a]>>b&1))continue;
 auto tog=[&](){for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(g[i]>>j&1)if(i!=mx||j!=my)edge(i==mx?a:15+i-(i>mx),j==my?b:20+j-(j>my));};
 tog();bool s=fslots(0,0,0);tog();if(s)return true;
 }
 return false;
}
int main(int ac,char**av){FILE*f=fopen(av[1],"r");int k;L u;while(fscanf(f,"%d%llu",&k,&u)==2)if(k==10){array<int,6>g{};for(int j=0;j<6;j++)g[j]=u>>(6*j)&63;graphs.push_back(g);}if(graphs.size()!=6)return 1;
 int id;while(scanf("%d%d%d%d",&id,&o,&a,&b)==4){for(int&i:B)scanf("%d",&i);for(int&i:pp)scanf("%d",&i);memset(adj,0,sizeof(adj));ncomplete=balanced=paid=0;activeid=id;run();printf("%d %d %d %d\n",id,ncomplete,balanced,paid);fflush(stdout);}
}
