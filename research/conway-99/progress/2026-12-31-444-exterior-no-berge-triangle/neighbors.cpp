#include<bits/stdc++.h>
using namespace std;
const int MM=32,NN=1024;
int m,n,V[NN][MM],candidate[NN],nc,mx[2*MM],mn[2*MM],a[2*MM],cur[6],ix[NN][MM],ic[NN],X;
uint64_t nr=0;FILE*fp;
void go(int si,int depth){
 if(depth==6){
  for(int j=0;j<m;j++)if(a[2*j]<mn[2*j]||a[2*j+1]<mn[2*j+1]||(V[X][j]==0&&a[2*j]!=a[2*j+1]))return;
  uint16_t w[7];w[0]=X;for(int i=0;i<6;i++)w[i+1]=cur[i];fwrite(w,2,7,fp);nr++;return;}
 for(int j=0;j<2*m;j++)if(a[j]+6-depth<mn[j])return;
 for(int t=si;t<nc;t++){int v=candidate[t];bool ok=true;for(int k=0;k<ic[v];k++)if(a[ix[v][k]]>=mx[ix[v][k]]){ok=false;break;}if(!ok)continue;
  for(int k=0;k<ic[v];k++)a[ix[v][k]]++;cur[depth]=v;go(t,depth+1);for(int k=0;k<ic[v];k++)a[ix[v][k]]--;}
}
int main(int argc,char**argv){ifstream in(argv[1]);in>>n>>m;assert(n<NN&&m<MM);for(int i=0;i<n;i++)for(int j=0;j<m;j++){in>>V[i][j];if(V[i][j])ix[i][ic[i]++]=2*j+(V[i][j]<0);}
 fp=fopen(argv[2],"wb");assert(fp);for(X=0;X<n;X++){for(int j=0;j<m;j++)for(int k:{0,1}){int t=V[X][j]*(1-2*k);mx[2*j+k]=t>0?0:t<0?4:1;mn[2*j+k]=t<0?4:0;}
 nc=0;for(int v=0;v<n;v++){bool ok=true;for(int k=0;k<ic[v];k++)if(mx[ix[v][k]]==0)ok=false;if(ok)candidate[nc++]=v;}
 go(0,0);
 }fclose(fp);cerr<<nr<<endl;}
