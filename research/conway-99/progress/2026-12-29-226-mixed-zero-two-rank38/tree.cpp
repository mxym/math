#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <algorithm>
#include <cmath>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t; int pc(U x){return __builtin_popcountll(x);}
const int N=1024;int n,rr,lt[N],rt[N],want[8],hit[8],mx[36][36],seen[36][36],cs[N],cb[N][40],par[N];U a[36],m[N];double g[N][N],u[N][12],diag[12];int gl[N][N];int g7[N][N],sel[12],rch[12];int neq=0;long long visits[12],fulls,lim,nodes=0;bool rankflag;
int cn,cv[N][36];
int rank7(int t){
 int z[47][47]={};for(int i=0;i<t;i++){for(int k=0;k<cn;k++)z[k][cn+i]=z[cn+i][k]=cv[sel[i]][k];for(int j=0;j<t;j++)z[cn+i][cn+j]=g7[sel[i]][sel[j]];}t+=cn;
 int r=0;int inv[7]={0,1,4,5,2,3,6};for(int j=0;j<t;j++){int k=r;while(k<t&&!z[k][j])k++;if(k==t)continue;
  if(k!=r)for(int l=0;l<t;l++)swap(z[k][l],z[r][l]);for(int i=r+1;i<t;i++){int h=z[i][j]*inv[z[r][j]]%7;if(h)for(int l=j;l<t;l++)z[i][l]=(z[i][l]+42-h*z[r][l])%7;}r++;}return r;
}
// Only this integer predicate can remove a port for its real Gram.
bool negWitness(int x,int depth){
 double w[11]={};w[depth]=1;double maxv=1;
 for(int j=depth-1;j>=0;j--){double v=-u[x][j];for(int i=j+1;i<depth;i++)v-=u[sel[i]][j]*w[i];if(diag[j]<1e-10)return false;w[j]=v/diag[j];maxv=max(maxv,fabs(w[j]));}
 int idx[11];for(int j=0;j<depth;j++)idx[j]=sel[j];idx[depth]=x;
 for(int sc:{16,64,256,1024,4096,16384,65536}){
  int k[11];for(int i=0;i<=depth;i++){if(!isfinite(w[i]))return false;k[i]=llround(w[i]/maxv*sc);}
  __int128 z=0;for(int i=0;i<=depth;i++)for(int j=0;j<=i;j++)z+=(__int128)(1+(i!=j))*k[i]*k[j]*gl[idx[i]][idx[j]];
  if(z<0)return true;
 }return false;
}
bool lift(const vector<int>&left,vector<vector<int>>&cand,int rm,int depth,bool calc){
 ++nodes;++visits[depth];if(lim>0&&nodes>lim)return true;
 if(depth==10){fulls++;return true;}
 int best=-1;vector<vector<int>> good(10);int possible[8]={};
 for(int i:left){int occ=0;
  for(int x:cand[i]){
   if(rm&(1<<rt[x]))continue;bool ok=true;for(int j=0;j<depth;j++)if(pc(m[x]&m[sel[j]])>2){ok=false;break;}if(!ok)continue;
   for(int j=0;j<cs[x];j++){int t=cb[x][j];if(seen[t/36][t%36]>=mx[t/36][t%36]){ok=false;break;}}if(!ok)continue;
   int bits=m[x]>>28;for(int j=0;j<8;j++)if(bits>>j&1 && hit[j]==want[j])ok=false;if(!ok)continue;
   if(calc){double v=g[x][x];for(int j=0;j<depth;j++){double f=g[x][sel[j]];for(int l=0;l<j;l++)f-=u[x][l]*u[sel[j]][l];
     if(diag[j]>1e-6){u[x][j]=f/diag[j];v-=u[x][j]*u[x][j];}else {if(fabs(f)>1e-5){ok=false;break;}u[x][j]=0;}}if((v< -1e-7||!ok)&&negWitness(x,depth))continue;}
   if(rankflag&&depth+1+min(cn,depth+1)>rr){sel[depth]=x;if(rank7(depth+1)>rr)continue;}good[i].push_back(x);occ|=bits;
  }
  if(good[i].empty())return false;for(int j=0;j<8;j++)possible[j]+=occ>>j&1;
  if(best<0||good[i].size()<good[best].size())best=i;
 }
 for(int j=0;j<8;j++)if(hit[j]+possible[j]<want[j])return false;
 vector<int> rest;for(int i:left)if(i!=best)rest.push_back(i);
 for(int x:good[best]){
  sel[depth]=x;double v=g[x][x];for(int j=0;j<depth;j++)v-=u[x][j]*u[x][j];diag[depth]=sqrt(max(0.,v));
  int bits=m[x]>>28;for(int j=0;j<8;j++)hit[j]+=bits>>j&1;
  for(int j=0;j<cs[x];j++){int t=cb[x][j];seen[t/36][t%36]++;}
  if(lift(rest,good,rm|(1<<rt[x]),depth+1,calc&&v>1e-7))return true;
  for(int j=0;j<cs[x];j++){int t=cb[x][j];seen[t/36][t%36]--;}
  for(int j=0;j<8;j++)hit[j]-=bits>>j&1;
 }
 return false;
}
extern "C" int runbeam(int nn,int rrf,const unsigned long long *aa,const int*ww,const unsigned long long*mm,const int*ll,const int*rri,const int*gg,const int*ff,long long budget,int rf,int calc,long long*out,int*sol,int nnull,const int*cross){
 if(nn<=0||nn>=N||nnull<0||nnull>36)return -1;cn=nnull;for(int i=0;i<nn;i++)for(int j=0;j<cn;j++)cv[i][j]=cross[i*cn+j];
 if(nn<=0||nn>=N)return -1;n=nn;rr=rrf;lim=budget;rankflag=rf;nodes=fulls=0;memset(visits,0,sizeof(visits));memset(hit,0,sizeof(hit));memset(seen,0,sizeof(seen));memset(cs,0,sizeof(cs));for(int i=0;i<8;i++)want[i]=ww[i];
 for(int j=0;j<36;j++)a[j]=aa[j];
 for(int i=0;i<36;i++)for(int j=0;j<i;j++)mx[i][j]=2-(a[i]>>j&1)-pc(a[i]&a[j]);
 vector<vector<int>> cand(10);
 for(int x=0;x<n;x++){m[x]=mm[x];lt[x]=ll[x];rt[x]=rri[x];cand[lt[x]].push_back(x);for(int i=0;i<36;i++)if(m[x]>>i&1)for(int j=0;j<i;j++)if(m[x]>>j&1)cb[x][cs[x]++]=36*i+j;
  for(int y=0;y<n;y++){gl[x][y]=gg[x*n+y];g[x][y]=gl[x][y]/32768.;g7[x][y]=ff?ff[x*n+y]:0;}}
 vector<int> left;for(int i=0;i<10;i++)left.push_back(i);bool b=lift(left,cand,0,0,calc);for(int j=0;j<11;j++)out[j]=visits[j];if(b&&fulls)for(int j=0;j<10;j++)sol[j]=sel[j];return b?(fulls?2:1):0;
}
