#include <cstdio>
#include <cstring>
#include <cstdint>
#include <algorithm>
#include <vector>
#include <array>
#include <numeric>
#include <unordered_set>
#include <cassert>
using namespace std;int typ,iid,Y[21],f[21],gg[21],A[21][21],B[18][18],mp[21],invv[18],rx,na,ix=0,aut=0;long ctr,all,gate;unsigned AA[18],mY[21],Fpos,Gpos;vector<int>ord; // x first then involved negative fields, then other
unsigned mask(int *v,int n,int z){unsigned s=0;for(int i=0;i<n;i++)if(v[i]==z)s|=1u<<i;return s;}
int bc(unsigned a){return __builtin_popcount(a);}
#include "code21.inc"
#include "half21.inc"
void finish(){
 ++all;int gv[18],yv[18];for(int i=0;i<18;i++){int j=invv[i];yv[i]=j<0?0:Y[j];gv[i]=3*(mp[rx]==i)-B[i][mp[rx]]-yv[i]-(i<9?1:-1);if(abs(gv[i])>1)return;if(j>=0)assert(gv[i]==gg[j]);}
 unsigned gp=mask(gv,18,1),gn=mask(gv,18,-1),yp=mask(yv,18,1),yn=mask(yv,18,-1);
 for(int i=0;i<18;i++){
  int p=bc(AA[i]&gp),n=bc(AA[i]&gn);if((gv[i]>0&&(p||n>4))||(gv[i]<0&&(n||p>4))||(gv[i]==0&&max(n,p)>3))return;
  int yp0=bc(AA[i]&yp),yn0=bc(AA[i]&yn);
  if(yv[i]==-1&&(yn0||yp0>2))return;
  if(!yv[i]&&yp0>3)return;
 }
 ++gate;
 // mark backwards compatibility to Y for each external f-zero original station:
 // its Y-neighbors that are in the f support impose lower counts to each f shore.
 // Codegree against each known f station limits possible neighbours: enumerate external trace masks later.
 for(int j=0;j<21;j++)if(mp[j]<0){
  unsigned yes=0,no=0;for(int k=0;k<21;k++)if(mp[k]>=0){auto&v=A[j][k]?yes:no;v|=1u<<mp[k];}
  unsigned lp=bc(yes&511),ln=bc(yes>>9);if(max(lp,ln)>3)return;
  unsigned ep=bc(yes&gp),en=bc(yes&gn);
  if((gg[j]>0&&ep)||(gg[j]<0&&en)||(gg[j]==0&&max(ep,en)>3))return;
  for(int t=0;t<18;t++)if(bc(AA[t]&yes)>((yes>>t&1)?1:2))return;
 }
 ++ctr;long long pre=stat21[1];half21(gv,yv);if(stat21[1]!=pre)savecode(gv,yv);
}
void rec(int dep,unsigned used){if(dep==(int)ord.size()){finish();return;}int j=ord[dep];
 unsigned mask=(f[j]>0?511:511<<9)&~used;
 for(int k=0;k<dep;k++){int h=ord[k];if(A[j][h])mask&=AA[mp[h]];else mask&=~AA[mp[h]];}
 if(j>5&&f[j-1]==f[j]&&mp[j-1]>=0&&!memcmp(A[j-1],A[j],5*sizeof(int)))mask&=~((2u<<mp[j-1])-1);
 while(mask){int t=__builtin_ctz(mask);mask&=mask-1;mp[j]=t;invv[t]=j;rec(dep+1,used|(1<<t));mp[j]=-1;invv[t]=-1;}
}
int main(){int data[26][9];for(auto&d:data)for(auto&i:d)assert(scanf("%d",&i)==1);for(int i=0;i<21;i++)Y[i]=(i<5?1:-1);
 A[0][1]=A[1][0]=1;int ii=5;for(int k=0;k<5;k++)for(int l=k+1;l<5;l++)for(int u=0;u<((k==0&&l==1)||k>=2?1:2);u++){A[ii][k]=A[k][ii]=A[ii][l]=A[l][ii]=1;ii++;}assert(ii==21);
 while(scanf("%d%d",&rx,&iid)==2){
 for(auto&i:f)assert(scanf("%d",&i)==1);for(int i=0;i<21;i++)gg[i]=3*(i==rx)-A[rx][i]-Y[i]-f[i];for(int ss=0;ss<2;ss++,swap(f,gg)){
  ord.clear();ord.push_back(rx);for(int j=0;j<21;j++)if(f[j]<0)ord.push_back(j);for(int j=0;j<21;j++)if(f[j]>0&&j!=rx)ord.push_back(j);
  srcside=ss;codes.clear();canonct=0;ctr=all=gate=0;memset(stat21,0,sizeof stat21);for(auto&d:data){memset(B,0,sizeof B);memset(AA,0,sizeof AA);for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(d[i]>>j&1){B[i][9+j]=B[9+j][i]=1;AA[i]|=1u<<(9+j);AA[9+j]|=1u<<i;}
   memset(mp,-1,sizeof mp);memset(invv,-1,sizeof invv);rec(0,0);}
  printf("%d %d %d %ld %ld %ld %lld %lld\n",rx,iid,ss,all,gate,ctr,stat21[0],stat21[1]);fflush(stdout);char buf[120];sprintf(buf,"codes_%d_%d_%d.txt",rx,iid,ss);FILE*fo=fopen(buf,"w");for(auto&cd:codes){for(int v:cd)fprintf(fo,"%d ",v);fprintf(fo,"\n");}fclose(fo);fprintf(stderr,"codes %d %d %d %zu %lld\n",rx,iid,ss,codes.size(),canonct);
 }
 }
}
