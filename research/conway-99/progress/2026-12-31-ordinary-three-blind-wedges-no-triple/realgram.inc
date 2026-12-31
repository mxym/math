struct RG {
 static const int N=58;int n,r=0,diag,off,delta,ix[N],k[N][N]={};double a[N][N]={},t[N][N]={},base[N]={},v[N][N]={},c0=0,c1[N]={};
 // If entire Gram has an explicit integer negative witness, reject.
 bool negative(int i,bool withnew,U m,double* cf){
 double mx=withnew?1.:0.;for(int j=0;j<n;j++){if(!isfinite(cf[j]))return false;mx=max(mx,abs(cf[j]));}if(!(mx>0)||!isfinite(mx))return false;
 long long x[N];for(int j=0;j<n;j++)x[j]=llround(cf[j]*4e6/mx);long long b=withnew?llround(4e6/mx):0;
 __int128 result=__int128(diag)*b*b;
 for(int j=0;j<n;j++)if(x[j]){long long s=2*b*(off+delta*int((m>>j)&1));for(int l=0;l<n;l++)s+=k[j][l]*x[l];result+=(__int128)x[j]*s;}
 return result<0;
 }
 bool init(int nn,int typ){
 n=nn;diag=typ?42:28;off=typ?-2:1;delta=typ?11:-9;
 for(int i=0;i<n;i++){ix[i]=i;t[i][i]=1.;for(int j=0;j<n;j++)a[i][j]=k[i][j]=i==j?diag:off+delta*int((K[i]>>j)&1);}
 for(int it=0;it<n;it++){int p=it;for(int j=it+1;j<n;j++)if(a[ix[j]][ix[j]]>a[ix[p]][ix[p]])p=j;swap(ix[it],ix[p]);int u=ix[it];if(a[u][u]<1e-7){
 for(int j=it;j<n;j++){int z=ix[j];if(a[z][z]<-1e-7&&negative(z,false,0,t[z]))return false;
 for(int l=it;l<j;l++){int k=ix[l];if(abs(a[z][k])>1e-6){double cf[N];int sign=a[z][k]>0?-1:1;for(int v=0;v<n;v++)cf[v]=t[z][v]+sign*t[k][v];if(negative(0,false,0,cf))return false;}}}break;}
 double d=a[u][u];for(int j=it+1;j<n;j++){int z=ix[j];double f=a[z][u]/d;for(int v=0;v<n;v++)t[z][v]-=f*t[u][v];}
 for(int j=it+1;j<n;j++){int z=ix[j];for(int l=it+1;l<n;l++){int k=ix[l];a[z][k]-=a[z][u]*a[u][k]/d;}}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)v[i][j]+=t[u][i]*t[u][j]/d;r++;}
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)base[i]+=off*v[i][j];c0+=off*base[i];c1[i]=2*delta*base[i];}return true;
 }
 bool allowed(U m){
 double qq=c0;each(m,[&](int i){qq+=c1[i];each(m,[&](int j){qq+=delta*delta*v[i][j];});});
 if(qq>diag+1e-6){double cf[N];for(int i=0;i<n;i++)cf[i]=-base[i];each(m,[&](int j){for(int i=0;i<n;i++)cf[i]-=delta*v[i][j];});
 if(negative(0,true,m,cf))return false;}
 for(int j=r;j<n;j++){int z=ix[j];double tC=0;for(int i=0;i<n;i++)tC+=off*t[z][i];each(m,[&](int i){tC+=delta*t[z][i];});if(abs(tC)>1e-5){
 double cf[N];double sc=-(diag+1)/tC;for(int i=0;i<n;i++)cf[i]=sc*t[z][i];if(negative(0,true,m,cf))return false;}}
 return true;}
};

