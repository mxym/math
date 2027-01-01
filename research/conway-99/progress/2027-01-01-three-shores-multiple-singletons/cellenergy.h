// Integer class means: all unseen vertices have one of eight now-disjoint D tags. Use only true dot products.
bool celle(int lev){
 int d[8];for(int c=0;c<8;c++)d[c]=freq[c==7?0:1<<c];
 int m[244][8]={},h[244][244]={},t[60][60]={},v[60][60]={};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){int y=2*M[j][j]-M[i][j];for(U s=g[i];s;s&=s-1)y-=M[at(s)][j];t[i][j]=y;}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  int a=12*M[i][j]+2*M[i][i]*M[j][j]-t[i][j];for(int k=0;k<n;k++)a-=M[i][k]*M[k][j];v[i][j]=a;
  h[i][j]=M[i][j];h[i][n+j]=h[n+j][i]=t[i][j];h[i+n][j+n]=a;
 }
 for(int i=0;i<n;i++){
  m[i][7]=M[i][i];m[n+i][7]=14*M[i][i];for(int j=0;j<n;j++)m[n+i][7]-=M[i][j];
  for(int c=0;c<7;c++){m[i][c]=M[i][21+c];m[n+i][c]=t[21+c][i];m[i][7]-=m[i][c];m[n+i][7]-=m[i+n][c];}
 }
 // also include v+w, 2v+w; these remain integer columns on the very same unseen stations.
 for(int a=2*n;a<4*n;a++){int i=a%n,coef=a/n-1;
  for(int c=0;c<8;c++)m[a][c]=coef*m[i][c]+m[n+i][c];
  for(int b=0;b<a;b++)h[a][b]=h[b][a]=coef*h[i][b]+h[n+i][b];
  h[a][a]=coef*coef*h[i][i]+2*coef*h[i][n+i]+h[n+i][n+i];
 }
 int n4=4*n;
 for(int i=0;i<n4;i++){int f=0;for(int c=0;c<8;c++)f+=bal(m[i][c],d[c]);if(f>h[i][i])return false;
 for(int j=0;j<i;j++)for(int s:{-1,1}){
  int n2=h[i][i]+2*s*h[i][j]+h[j][j],q=0;for(int c=0;c<8;c++)q+=bal(m[i][c]+s*m[j][c],d[c]);if(q>n2)return false;
 }}
 if(lev==2){
 for(int i=0;i<2*n;i++)for(int j=0;j<i;j++)for(int s:{-1,1}){
  int z[8];for(int c=0;c<8;c++)z[c]=m[i][c]+s*m[j][c];int nm=h[i][i]+2*s*h[i][j]+h[j][j];
  for(int k=0;k<j;k++)for(int e:{-1,1}){int q=0,cost=nm+2*e*(h[i][k]+s*h[j][k])+h[k][k];for(int c=0;c<8;c++)q+=bal(z[c]+e*m[k][c],d[c]);if(q>cost)return false;}
 }}
 return true;
}
