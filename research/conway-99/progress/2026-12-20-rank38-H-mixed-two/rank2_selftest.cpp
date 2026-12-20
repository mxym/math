#define main links_program_main
#include "links.cpp"
#undef main
#include <random>
using Arr=array<array<int,10>,10>;
static bool direct_kernel(int n,int H[][4],const Arr&D){
 int h0[4][10]={};for(int i=0;i<4;i++)for(int j=0;j<n;j++)h0[i][j]=H[j][i];
 vector<int> p,f;int k=0;
 for(int j=0;j<n;j++){int x=k;while(x<4&&!h0[x][j])x++;if(x==4){f.push_back(j);continue;}
  for(int l=0;l<n;l++)swap(h0[x][l],h0[k][l]);int d=inv[h0[k][j]];
  for(int l=0;l<n;l++)h0[k][l]=h0[k][l]*d%7;
  for(int i=0;i<4;i++)if(i!=k){int a=h0[i][j];for(int l=0;l<n;l++)h0[i][l]=mod(h0[i][l]-a*h0[k][l]);}
  p.push_back(j);k++;
 }
 vector<array<int,10>>K;for(int j:f){array<int,10>r={};r[j]=1;for(int i=0;i<k;i++)r[p[i]]=mod(-h0[i][j]);K.push_back(r);}
 int q[10][10]={},a=-1;for(size_t i=0;i<K.size();i++)for(size_t j=0;j<K.size();j++){int s=0;for(int u=0;u<n;u++)for(int v=0;v<n;v++)s+=K[i][u]*D[u][v]*K[j][v];q[i][j]=s%7;if(i==j&&q[i][i])a=i;}
 int v=K.size(),rank=0,det=1;
 while(v){int piv=-1;for(int i=0;i<v;i++)if(q[i][i]){piv=i;break;}
 if(piv<0){for(int i=0;i<v;i++)for(int j=0;j<v;j++)if(q[i][j])return false;break;}
 for(int j=0;j<v;j++)swap(q[0][j],q[piv][j]);
 for(int i=0;i<v;i++)swap(q[i][0],q[i][piv]);
 int d=q[0][0];det=det*d%7;if(++rank>2)return false;
 for(int i=1;i<v;i++)for(int j=1;j<v;j++)q[i][j]=mod(q[i][j]-q[i][0]*inv[d]*q[0][j]);
 for(int i=1;i<v;i++)for(int j=1;j<v;j++)q[i-1][j-1]=q[i][j];v--;
 }return rank<2||det==1||det==2||det==4;
}
int main(){
 mt19937 rng(31884602);int c=0,positive=0,negative=0;
 for(int t=0;t<12000;t++){int n=1+rng()%10,nf=rng()%5,style=t%7;Arr D{};int Y[10][4],w[10],z[10];for(int i=0;i<n;i++){
  for(int j=0;j<4;j++){h[i][j]=j<nf?rng()%7:0;Y[i][j]=rng()%7;}w[i]=rng()%7;z[i]=rng()%7;
 }
 for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int x=style==0?0:style==1?w[i]*w[j]:style==2?w[i]*w[j]+z[i]*z[j]:style==3?3*w[i]*w[j]:style==4?w[i]*w[j]+3*z[i]*z[j]:rng()%7;
  for(int l=0;l<4;l++)x+=h[i][l]*Y[j][l]+h[j][l]*Y[i][l];
  D[i][j]=D[j][i]=x%7;
 }
 int mates[10];fill(mates,mates+10,-1);for(int i=1;i<n;i++)if(mates[i]<0&&rng()%3==0){int j=rng()%i;if(mates[j]<0){mates[i]=j;mates[j]=i;}}
 rankH=depN=geo=0;bool seen=true;
 for(int k=0;k<n;k++){
  int a=mates[k]>=0&&mates[k]<k?mates[k]:-1;
  if(seen){
   for(int i=0;i<=k;i++)res[i][k]=res[k][i]=mod(D[i][k]+(i==a));
   Rel o=prepareRelation(k,k);seen=fits(o,a);if(a>=0)res[k][a]=res[a][k]=D[k][a];
   if(seen){if(o.ind)rankH++;else depN++;}
  }
  bool dt=direct_kernel(k+1,h,D);if(seen!=dt){fprintf(stderr,"mismatch t=%d k=%d\n",t,k);return 1;}c++;positive+=dt;negative+=!dt;
 }
 }
 printf("checked %d prefixes (%d accepted, %d rejected) against fresh kernel Gram elimination\n",c,positive,negative);
}
