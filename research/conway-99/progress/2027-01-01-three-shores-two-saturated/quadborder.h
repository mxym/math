// Necessary integer Schur inequalities. A double inverse approximation only selects an integer matrix B.
struct Bord{
 long long D,N[56][56],r[56],sum,base;int j,l;
 void prep(bool h){
  int A[56][56],perm[56];double Q[56][56]={},C[56][56]={};j=h?-2:1;l=h?11:-9;int diag=h?44:27;
  for(int i=0;i<n;i++){perm[i]=i;for(int k=0;k<n;k++)Q[i][k]=A[i][k]=diag*(i==k)+j+l*int(g[i]>>k&1);}
  int b=0;for(;b<n;b++){int p=b;for(int i=b+1;i<n;i++)if(Q[i][i]>Q[p][p])p=i;if(Q[p][p]<1e-7)break;if(p!=b){swap(perm[b],perm[p]);for(int i=0;i<n;i++)swap(Q[i][b],Q[i][p]);for(int i=0;i<n;i++)swap(Q[b][i],Q[p][i]);}
  double iv=1/Q[b][b];for(int i=b+1;i<n;i++){double d=iv*Q[b][i];for(int k=i;k<n;k++)Q[k][i]=Q[i][k]-=d*Q[b][k];}
  }
  double mx=.00000001;
  for(int z=0;z<b;z++){double t[56]={};t[z]=1;
  for(int i=0;i<b;i++)for(int k=i+1;k<b;k++)t[k]-=t[i]*Q[i][k]/Q[i][i];
  for(int i=b-1;i>=0;i--){for(int k=i+1;k<b;k++)t[i]-=Q[i][k]*t[k];t[i]/=Q[i][i];}
  for(int i=0;i<b;i++){C[perm[i]][perm[z]]=t[i];mx=max(mx,abs(t[i]));}}
  D=max(1,min(8192,int(min(8192.,1999./mx))));long long B[56][56],H[56][56]={};
  for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i][k]=llround(max(-2000.,min(2000.,C[i][k]*D)));
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){long long a=A[i][k];for(int v=0;v<n;v++)H[i][v]+=a*B[k][v];}
  sum=0;for(int i=0;i<n;i++){r[i]=0;for(int k=0;k<n;k++){long long v=(B[i][k]+B[k][i])*D;for(int u=0;u<n;u++)v-=B[u][i]*H[u][k];N[i][k]=v;r[i]+=v;}sum+=r[i];}
  base=(diag+j)*D*D-j*j*sum;
 }
 bool good(U v) const{
  long long t=base;for(U o=v;o;o&=o-1){int i=at(o);t-=2*j*l*r[i];t-=l*l*N[i][i];for(U s=o&(o-1);s;s&=s-1)t-=2*l*l*N[i][at(s)];}
  return t>=0;
 }
};Bord borq[2];
