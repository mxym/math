// Conditional Gram completion on any two still unplaced blind stations.
bool biprop(int done,int *must,int *forb){
 const int b=11;double V[b][b]={},Q[b][b];long long G[b][b];U nb[b];double sc=1./bp.D/bp.D;
 for(int i=0;i<b;i++){nb[i]=(g[28+i]>>28)&2047;V[i][i]=1;must[i]=forb[i]=0;
  for(int j=0;j<b;j++)Q[i][j]=sc*(G[i][j]=bp.T[i][j]-9LL*bp.D*bp.D*int(nb[i]>>j&1));}
 int left=done,used=0;while(left){int i=-1;for(int z=left;z;z&=z-1)if(i<0||Q[at(z)][at(z)]>Q[i][i])i=at(z);
 if(Q[i][i]<1.e-7)break;
 int update=2047&~(used|(1<<i));for(int z=update;z;z&=z-1){int j=at(z);double c=Q[j][i]/Q[i][i];for(int k=0;k<11;k++)V[j][k]-=c*V[i][k];}
 for(int z=update;z;z&=z-1){int j=at(z);double c=Q[j][i]/Q[i][i];for(int y=z;y;y&=y-1){int k=at(y);Q[j][k]-=c*Q[i][k];Q[k][j]=Q[j][k];}}
 left^=1<<i;used|=1<<i;}
 auto witness=[&](int i,int j,double a,double c,int e){
  double v[b],mx=0;for(int k=0;k<b;k++){v[k]=a*V[i][k]+c*V[j][k];mx=max(mx,abs(v[k]));}if(mx<1e-10)return false;
  for(int scale:{80,8000}){long long w[b];for(int k=0;k<b;k++)w[k]=llround(v[k]*scale/mx);
   __int128 q=0;for(int k=0;k<b;k++)if(w[k])for(int l=0;l<b;l++)q+=(__int128)w[k]*w[l]*G[k][l];
   if(e!=int(nb[i]>>j&1))q-=(__int128)18*bp.D*bp.D*w[i]*w[j]*(e-int(nb[i]>>j&1));if(q<0)return true;}return false;};
 int free=2047&~done;for(int z=free;z;z&=z-1){int i=at(z);if(Q[i][i]<-.00001&&witness(i,i,1,0,nb[i]>>i&1))return false;
 for(int y=z&(z-1);y;y&=y-1){int j=at(y);int old=(nb[i]>>j)&1;bool fail[2]={false,false};
  for(int e=0;e<=1;e++){if(e<old||e&&(ban[i]>>j&1))continue;double t=Q[i][j]-9*(e-old);
   if(t*t<=Q[i][i]*Q[j][j]+1e-5)continue;
   double a=Q[i][i],b=Q[j][j];if(a>=b&&a>1e-7)fail[e]=witness(i,j,-t,a,e);
   else if(b>1e-7)fail[e]=witness(i,j,b,-t,e);else fail[e]=witness(i,j,1,t>0?-1:1,e);}
  if(fail[0]){if((ban[i]>>j&1)||fail[1])return false;must[i]|=1<<j;must[j]|=1<<i;}
  if(fail[1]){if(old)return false;forb[i]|=1<<j;forb[j]|=1<<i;}}
 }return true;}

