// All remaining vertices have a genuine partition into three private B classes and the remote L class.
bool cenergy(int n,int M[][48],int T[][48],int a[][4],int sz[]){
 int C[196][4]={},H[196][196]={};
 for(int i=0;i<n;i++){
  for(int r=0;r<4;r++)C[i][r]=a[i][r];
  int s=14*M[i][i];for(int j=0;j<n;j++)s-=M[i][j];
  for(int r=0;r<3;r++){C[n+i][r]=T[yy[r]][i];s-=C[n+i][r];}C[n+i][3]=s;
  for(int j=0;j<n;j++){int w=12*M[i][j]+2*M[i][i]*M[j][j]-T[i][j];for(int k=0;k<n;k++)w-=M[i][k]*M[k][j];
   H[i][j]=M[i][j];H[i][n+j]=H[n+j][i]=T[i][j];H[n+i][n+j]=w;}
 }
 for(int u=2*n;u<4*n;u++){
  int i=u%n,coef=(u<3*n?1:2);for(int r=0;r<4;r++)C[u][r]=coef*C[i][r]+C[n+i][r];
  for(int v=0;v<u;v++)H[u][v]=H[v][u]=coef*H[i][v]+H[n+i][v];
  H[u][u]=coef*coef*H[i][i]+2*coef*H[i][n+i]+H[n+i][n+i];
 }
 int lower[4][2049];for(int k=0;k<4;k++){const int d=sz[k];assert(d>0&&d<=60);for(int s=0;s<=2048;s++){int p=s/d,b=s%d;lower[k][s]=(d-b)*p*p+b*(p+1)*(p+1);}}
 auto lb=[&](int r,int z){assert(abs(z)<=2048);return lower[r][abs(z)];};
 // Cheap class projection: only the integer lower bound is a cut.
 for(int u=0;u<4*n;u++){
  int l=0;for(int r=0;r<4;r++)l+=lb(r,C[u][r]);if(H[u][u]<l)return false;
  for(int v=0;v<u;v++)for(int sign:{-1,1}){
    l=0;for(int r=0;r<4;r++)l+=lb(r,C[u][r]+sign*C[v][r]);
    if(H[u][u]+H[v][v]+2*sign*H[u][v]<l)return false;
  }
 }
 return true;
}
