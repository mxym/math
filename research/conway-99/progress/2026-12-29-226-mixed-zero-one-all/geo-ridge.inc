// Gram of both genuine fields and the station vectors. Floating LDL only suggests integer witnesses.
namespace geo {
using I=__int128;const int M=46;int G[48][48];double q[48][48],L[48][48],dia[48];
bool negative(int dim){
 for(int i=0;i<dim;i++)for(int j=0;j<=i;j++)q[i][j]=G[i][j]+0.03125*(i==j);
 for(int i=0;i<dim;i++){
  double d=q[i][i];
  if(d < -1e-7){double v[48]={};int k[48];v[i]=1;double mx=1;
   for(int z=i-1;z>=0;z--){double a=0;for(int j=z+1;j<=i;j++)a+=L[j][z]*v[j];v[z]=-a;if(!isfinite(v[z]))return false;mx=max(mx,fabs(v[z]));}
   for(int sc:{16,128,1024,8192,65536,524288}){I a=0;for(int t=0;t<=i;t++)k[t]=llround(v[t]/mx*sc);
    for(int x=0;x<=i;x++)for(int y=0;y<=x;y++)a+=(I)(1+(y!=x))*k[x]*k[y]*G[x][y];if(a<0)return true;}return false;}
  if(d<1e-6)return false;
  for(int j=i+1;j<dim;j++)L[j][i]=q[j][i]/d;
  for(int j=i+1;j<dim;j++)for(int k=i+1;k<=j;k++)q[j][k]-=L[j][i]*q[k][i];}return false;}
bool permits(int nn,U co){
 U negb=(65535ULL<<6)|S,negc=n|co|3ULL<<36|(nn==43?31ULL<<38:0);
 for(int i=0;i<nn;i++){for(int j=0;j<=i;j++)G[i][j]=7*(1+27*(i==j)-9*int(a[i]>>j&1));
 G[nn][i]=14+63*(int(P>>i&1)-int(negb>>i&1));G[nn+1][i]=14+63*(int(P>>i&1)-int(negc>>i&1));}
 G[nn][nn]=G[nn+1][nn+1]=190;G[nn+1][nn]=91;
 // First test Gram without adding fields? Full LDL may reach singular station direction before last two fields:
 // put measured fields at the head to make the pure rank44/degenerate tail irrelevant.
 int p[48];p[0]=nn;p[1]=nn+1;for(int i=0;i<nn;i++)p[i+2]=i;static int base[48][48];
 for(int i=0;i<nn+2;i++)for(int j=0;j<=i;j++)base[i][j]=G[max(p[i],p[j])][min(p[i],p[j])];
 for(int i=0;i<nn+2;i++)for(int j=0;j<=i;j++)G[i][j]=base[i][j];return !negative(nn+2);}
}
