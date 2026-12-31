#include <array>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cstdint>
using namespace std;
using P=array<int,7>;vector<P> V;int m;uint64_t count_rows=0;FILE*fp;int candidate[70],nc;
int mx[14]={},mn[14]={},a[14]={},cur[6]={},ix[70][14],ic[70];
P makev(int f,int i,int j,int k,int l){P p={};p[0]=f;
 if(f){p[1+i]=f;p[4+k]=f;}else{if(i>=0)p[1+i]=1,p[1+j]=-1;if(k>=0)p[4+k]=1,p[4+l]=-1;}return p;}
void gen(int si,int n){if(n==6){
 for(int j=0;j<7;j++)if(a[2*j]<mn[2*j]||a[2*j+1]<mn[2*j+1]||V[m][j]==0&&a[2*j]!=a[2*j+1])return;
 unsigned char z[7];z[0]=m;for(int i=0;i<6;i++)z[1+i]=cur[i];if(fp)fwrite(z,1,7,fp);count_rows++;return;}
 for(int k=0;k<14;k++)if(a[k]+6-n<mn[k])return;
 for(int j=si;j<nc;j++){int v=candidate[j];bool ok=true;for(int k=0;k<ic[v];k++)if(a[ix[v][k]]>=mx[ix[v][k]]){ok=false;break;}if(!ok)continue;
 for(int k=0;k<ic[v];k++)a[ix[v][k]]++;cur[n]=v;gen(j,n+1);for(int k=0;k<ic[v];k++)a[ix[v][k]]--;}
}
int main(int argc,char**argv){
 for(int s:{1,-1})for(int i=0;i<3;i++)for(int k=0;k<3;k++)V.push_back(makev(s,i,-1,k,-1));
 vector<pair<int,int>>A={{-1,-1}};for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)A.emplace_back(i,j);
 for(auto [i,j]:A)for(auto [k,l]:A)V.push_back(makev(0,i,j,k,l));
 if(argc>1)fp=fopen(argv[1],"wb");
 for(int v=0;v<(int)V.size();v++)for(int j=0;j<7;j++)if(V[v][j])ix[v][ic[v]++]=2*j+int(V[v][j]<0);
 for(m=0;m<(int)V.size();m++){
 for(int j=0;j<7;j++)for(int k=0;k<2;k++){int t=V[m][j]*(1-2*k);mx[j*2+k]=t>0?0:t<0?4:1;mn[j*2+k]=t<0?4:0;}
 nc=0;for(int v=0;v<(int)V.size();v++){bool ok=true;for(int k=0;k<ic[v];k++)if(!mx[ix[v][k]])ok=false;if(ok)candidate[nc++]=v;}
 uint64_t p=count_rows;gen(0,0);printf("%d %d %lu\n",m,nc,(unsigned long)(count_rows-p));fflush(stdout);}
 if(fp)fclose(fp);printf("total %lu\n",(unsigned long)count_rows);}
