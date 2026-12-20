#include <array>
#include <vector>
#include <cstdio>
#include <numeric>
#include <cstdint>
#include <cassert>
#include <algorithm>
#include <map>
using namespace std;
using M=unsigned; using Q=uint64_t;
int addv[343][343],scale[7][343]; unsigned right_sites[27][343], W[3][18],D[18][18];
struct T{unsigned key,shape, mask;}; vector<T> at[18];
Q once_needed[18],twice_needed[18]; 
struct Triple{int r[3], key, shape,edges[3];};vector<Triple> trip;vector<int> avail[27][343];
int eid[18][18], rhs[630],dim;
bool propagate(const int *mp){
 int rem[640]={},pos[640]={}, usedL[620]={},usedR[620]={};
 vector<array<int,17>> options; vector<char> stat;
 for(int i=0;i<dim;i++)rem[i]=rhs[i];
 for(int i=0;i<(int)trip.size();i++){auto& x=trip[i];for(int j:avail[26-x.shape][mp[x.key]]){
  auto& y=trip[j];array<int,17> o;
  for(int k=0;k<3;k++){o[k]=x.edges[k];o[3+k]=y.edges[k]+144;}
  for(int a=0;a<3;a++)for(int b=0;b<3;b++)o[6+3*a+b]=288+x.r[a]*18+y.r[b];
  for(int k=0;k<15;k++)++pos[o[k]];o[15]=i;o[16]=j;
  options.push_back(o);stat.push_back(0);
 }}
 bool ch=true;
 while(ch){ch=false;for(int i=0;i<dim;i++)if(rem[i]<0 || rem[i]>pos[i])return false;
  for(int j=0;j<(int)options.size();j++)if(stat[j]==0){auto& o=options[j];bool inc=false,exc=usedL[o[15]]||usedR[o[16]];
   for(int k=0;k<15;k++){const int c=o[k];inc|=rem[c]==pos[c];exc|=rem[c]==0;}
   if(inc&&exc)return false;if(!inc&&!exc)continue;ch=true;stat[j]=inc?1:-1;
   if(inc){usedL[o[15]]=1;usedR[o[16]]=1;}
   for(int k=0;k<15;k++){pos[o[k]]--;rem[o[k]]-=inc;}
  }
 }
 return true;
}
int main(){
 for(int i=0;i<343;i++)for(int j=0;j<343;j++)
  addv[i][j]=((i%7+j%7)%7)+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);
 for(int j=0;j<343;j++)for(int i=1;i<7;i++)scale[i][j]=addv[scale[i-1][j]][j];
 for(auto& r:W) for(auto &x:r){assert(scanf("%u",&x)==1);}
 for(auto& r:D) for(auto &x:r){assert(scanf("%u",&x)==1);}
 int ed=0;for(int i=0;i<18;i++)for(int j=0;j<i;j++)if(D[i][j]){eid[i][j]=eid[j][i]=ed;rhs[ed]=rhs[144+ed]=D[i][j];ed++;}assert(ed==144);dim=612;
 for(int i=0;i<18;i++)for(int j=0;j<18;j++)rhs[288+18*i+j]=2-(i/6==j/6);
 int n;assert(scanf("%d",&n)==1);for(int t=0;t<n;t++){
  int x[3];assert(scanf("%d%d%d",x,x+1,x+2)==3);int key=0,sh=0;M mask=0;for(int i:x){key=addv[key][W[0][i]+7*W[1][i]+49*W[2][i]];sh+=i<6?1:i<12?3:9;mask|=1u<<i;}
  avail[sh][key].push_back(trip.size());trip.push_back({{x[0],x[1],x[2]},key,sh,{eid[x[0]][x[1]],eid[x[0]][x[2]],eid[x[1]][x[2]]}});right_sites[sh][key]|=mask;for(int i:x)at[i].push_back({unsigned(key),unsigned(26-sh),mask});
 }
 for(int i=0;i<18;i++)for(int j=0;j<18;j++){if(D[i][j])once_needed[i]|=Q(1)<<j;if(D[i][j]>=2)twice_needed[i]|=Q(1)<<j;once_needed[i]|=Q(1)<<(j+18);if(i/6!=j/6)twice_needed[i]|=Q(1)<<(j+18);}
 unsigned long long cnt=0,passes[19]={};int map[343],base[49];int A,B;assert(scanf("%d%d",&A,&B)==2);
 for(int a=A;a<B;a++){bool v0[343]={};for(int q=0;q<7;q++)v0[scale[q][a]]=1;
  for(int b=1;b<343;b++)if(!v0[b]){bool v1[343]={};for(int j=0;j<49;j++)v1[base[j]=addv[scale[j%7][a]][scale[j/7][b]]]=1;
   for(int c=1;c<343;c++)if(!v1[c]){cnt++; for(int k=0;k<343;k++)map[k]=addv[base[k%49]][scale[k/49][c]];
    int nt=0; for(int i=0;i<18;i++){Q once=0,twice=0;for(auto q:at[i]){unsigned y=right_sites[q.shape][map[q.key]]; if(y){Q mask=Q(q.mask)|(Q(y)<<18);twice|=once&mask;once|=mask;}}
      if((once&once_needed[i])!=once_needed[i]||(twice&twice_needed[i])!=twice_needed[i])break;
      nt++;
    }
    passes[nt]++;if(nt==18 && propagate(map))printf("pass %d %d %d\n",a,b,c);
   }
  }
 }
 printf("A %d %d maps %llu filter_counts",A,B,cnt);for(auto p:passes)printf(" %llu",p);puts("");
}
