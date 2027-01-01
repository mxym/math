// Gram with the three actual blind-wing SUM vectors as additional anchors.
// Floating arithmetic just proposes coefficients. All cuts use an integer squared norm <0.
struct Bproj{
 int t,nn,J,L,C,A[56][56];long long D;long long N[56][56],one[56],ones;
 bool prep(U G[],int n,int a[][4],int w[][3],int bs[],int mode){
  nn=n;t=n+3;J=mode?-2:1;L=mode?11:-9;C=mode?44:27;int perm[56];double Q[56][56]={},E[56][56]={};
  for(int i=0;i<t;i++){perm[i]=i;for(int j=0;j<t;j++){
    int z=0;if(i<n&&j<n)z=C*int(i==j)+J+L*int(G[i]>>j&1);
    else if(i<n)z=J*bs[j-n]+L*a[i][j-n];else if(j<n)z=J*bs[i-n]+L*a[j][i-n];
    else {int p=i-n,q=j-n;z=C*int(p==q)*bs[p]+J*bs[p]*bs[q]+L*w[p][q]*(1+int(p==q));}
    Q[i][j]=A[i][j]=z;
  }}
  int k=0;for(;k<t;k++){int p=k;for(int i=k+1;i<t;i++)if(Q[i][i]>Q[p][p])p=i;if(Q[p][p]<1e-8)break;
   if(p!=k){swap(perm[k],perm[p]);for(int j=0;j<t;j++)swap(Q[p][j],Q[k][j]);for(int j=0;j<t;j++)swap(Q[j][p],Q[j][k]);}
   for(int i=k+1;i<t;i++){double v=Q[i][k]/Q[k][k];for(int j=i;j<t;j++)Q[j][i]=Q[i][j]-=v*Q[k][j];}}
  double mx=1e-9;
  for(int z=0;z<k;z++){double v[56]={};v[z]=1;
   for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)v[j]-=v[i]*Q[i][j]/Q[i][i];
   for(int i=k-1;i>=0;i--){for(int j=i+1;j<k;j++)v[i]-=Q[i][j]*v[j];v[i]/=Q[i][i];}
   for(int i=0;i<k;i++){E[perm[i]][perm[z]]=v[i];mx=max(mx,abs(v[i]));}
  }
  D=max(1,min(4096,int(min(4096.,999./mx))));long long B[56][56],H[56][56]={};
  for(int i=0;i<t;i++)for(int j=0;j<t;j++)B[i][j]=llround(max(-1000.,min(1000.,D*E[i][j])));
  for(int i=0;i<t;i++)for(int j=0;j<t;j++){int v=A[i][j];if(v)for(int b=0;b<t;b++)H[i][b]+=v*B[j][b];}
  for(int i=0;i<t;i++){one[i]=0;for(int j=0;j<t;j++){long long v=D*(B[i][j]+B[j][i]);
   for(int r=0;r<t;r++)v-=B[r][i]*H[r][j];N[i][j]=v;
   if(j<n)one[i]+=v;
  }}ones=0;for(int i=0;i<n;i++)ones+=one[i];
  // Apply the same projector to each known column. Strict failure itself witnesses indefinite A.
  for(int h=0;h<t;h++){__int128 u=0;for(int i=0;i<t;i++)for(int j=0;j<t;j++)u+=(__int128)A[h][i]*N[i][j]*A[j][h];
   if(u>(__int128)D*D*A[h][h])return false;}return true;
 }
 bool test(U v,int group,const array<int,3>& d,const int bs[])const{
  int add[3];for(int i=0;i<3;i++)add[i]=C*int(i==group)+J*bs[i]+L*d[i];
  __int128 u=(__int128)J*J*ones;for(U s=v;s;s&=s-1){int i=at(s);u+=(__int128)2*J*L*one[i]+(__int128)L*L*N[i][i];
    for(U b=s&(s-1);b;b&=b-1)u+=(__int128)2*L*L*N[i][at(b)];}
  for(int a=0;a<3;a++){int i=nn+a;long long w=J*one[i];for(U s=v;s;s&=s-1)w+=L*N[i][at(s)];
    u+=(__int128)2*add[a]*w;for(int b=0;b<3;b++)u+=(__int128)add[a]*add[b]*N[i][nn+b];}
  return u<=(__int128)D*D*(C+J);
 }
} projwing[2];

