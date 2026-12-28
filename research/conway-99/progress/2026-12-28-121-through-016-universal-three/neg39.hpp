bool negative_integer39(const A39&H){
 double a[39][39]{},L[39][39]{};int pm[39];iota(pm,pm+39,0);
 for(int i=0;i<39;i++)for(int j=0;j<39;j++)a[i][j]=27*(i==j)+1-9*int(H[i]>>j&1);
 auto proof=[&](int k,int i,int j,double sg){
   double w[39]{};w[i]=1;if(j>=0)w[j]=sg;
   for(int t=k-1;t>=0;t--){double s=0;for(int b=t+1;b<39;b++)s+=L[b][t]*w[b];w[t]=-s;}
   double mx=0;for(double s:w){if(!isfinite(s))return false;mx=max(mx,abs(s));}if(mx<.1)return false;
   constexpr int scale=1000000;long long u[39]{};
   for(int t=0;t<39;t++){double q=w[t]/mx*scale;if(!isfinite(q)||abs(q)>scale+.01)return false;auto z=llround(q);if(abs(z)>scale)return false;u[pm[t]]=z;}
   __int128 v=0;for(int t=0;t<39;t++)for(int h=0;h<39;h++)v+=(__int128)u[t]*u[h]*(27*(h==t)+1-9*int(H[h]>>t&1));return v<0;};
 for(int k=0;k<39;k++){
   int p=k;for(int i=k;i<39;i++)if(a[i][i]>a[p][p])p=i;
   if(!(a[p][p]>1e-7)){
     for(int i=k;i<39;i++){if(a[i][i]<-1e-8&&proof(k,i,-1,0))return true;
      for(int j=k;j<i;j++)if(a[i][i]+a[j][j]-2*abs(a[i][j])< -1e-8&&proof(k,i,j,a[i][j]>0?-1:1))return true;}
     return false;
   }
   if(k!=p){for(int i=0;i<39;i++)swap(a[k][i],a[p][i]);for(int i=0;i<39;i++)swap(a[i][k],a[i][p]);for(int t=0;t<k;t++)swap(L[k][t],L[p][t]);swap(pm[k],pm[p]);}
   for(int j=k+1;j<39;j++)L[j][k]=a[j][k]/a[k][k];for(int i=k+1;i<39;i++)for(int j=k+1;j<=i;j++)a[j][i]=a[i][j]-=L[i][k]*a[j][k];
 }
 return false;
}
