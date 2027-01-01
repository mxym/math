#include<cstdio>
#include<cstdlib>
#include<array>
#include<vector>
#include<map>
#include<string>
#include<algorithm>
using namespace std;
struct S{int b,e,m,r[6],c[6];};
vector<S> all; vector<int> ids[6561]; int v[8]={1,-1,-1,1,2,-2,4,-4};
int H[25][25],deg[25],pick[25],n,base;
unsigned long long tally[25],square=0;
int dot(int i,int j){
 const S& a=all[i];const S& b=all[j];
 int s=0;
 for(int k=0;k<6;k++)s+=a.r[k]*b.c[k];
 return s%7;
}
void rec(int t,int mask){
 ++tally[t];
 if(t==n){
 // Sufficient cross-prism K2,2: both selected internal cycle edges and both strong verticals.
 for(int i=0;i<n;i++){
 int x=all[pick[i]].m,y=all[pick[(i+1)%n]].m;
 if((x&((y<<1)|(y>>1))) || ((x&1)&&(y&(1<<(base-1)))) || ((x&(1<<(base-1)))&&(y&1))){++square;break;}}
 return;}
 const auto &prev=all[pick[t-1]];
 for(int i:ids[prev.e]){
 const auto &s=all[i];if(t+1==n&&s.e!=all[pick[0]].b)continue;
 if(s.m & mask || (deg[t]==3&&s.m))continue;bool ok=true;
 for(int j=0;j<t;j++)if(dot(i,pick[j])!=H[t][j]){ok=false;break;}
 if(!ok)continue; pick[t]=i;rec(t+1,mask|s.m);}
}
int main(int argc,char**argv){char *a=argv[1];n=atoi(argv[2]);base=atoi(argv[3]);int idx=0;
 for(int x=0;x<n;x++)for(int y=0;y<x;y++){int w=v[a[idx++]-'0'];H[x][y]=H[y][x]=(w+7)%7;if(w*w==16)deg[x]++,deg[y]++;}
 int N;scanf("%d",&N);while(N--){S s;scanf("%d%d%d",&s.b,&s.e,&s.m);for(auto &x:s.r)scanf("%d",&x);for(auto &x:s.c)scanf("%d",&x);ids[s.b].push_back(all.size());all.push_back(s);}
 for(int i=0;i<(int)all.size();i++){if(deg[0]==3&&all[i].m)continue;pick[0]=i;rec(1,all[i].m);}
 printf("%s",a);for(int j=1;j<=n;j++)printf(" %llu",tally[j]);printf(" | %llu\n",square);
}
