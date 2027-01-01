struct BBProj{
 static const int k=28+RCNT,b=11;
 long long T[b][b];int D;
 void prepare(){
 int P[k];double A[k][k],U[k][b],X[k][b]={},mx=1e-9;long long S[k][k],L[k][b],Y[k][b],V[k][b]={};
 for(int i=0;i<k;i++){P[i]=i;for(int j=0;j<k;j++)S[i][j]=A[i][j]=27*(i==j)+1-9*int(g[i<28?i:i+11]>>(j<28?j:j+11)&1);for(int j=0;j<b;j++)L[i][j]=U[i][j]=1-9*int(g[i<28?i:i+11]>>(j+28)&1);}
 int r=0;for(;r<k;r++){int j=r;for(int i=r+1;i<k;i++)if(A[i][i]>A[j][j])j=i;if(A[j][j]<1e-7)break;
 if(j!=r){swap(P[r],P[j]);for(int i=0;i<k;i++)swap(A[r][i],A[j][i]);for(int i=0;i<k;i++)swap(A[i][r],A[i][j]);for(int i=0;i<b;i++)swap(U[r][i],U[j][i]);}
 for(int i=r+1;i<k;i++){double c=A[r][i]/A[r][r];for(int t=i;t<k;t++)A[t][i]=A[i][t]-=c*A[r][t];for(int u=0;u<b;u++)U[i][u]-=c*U[r][u];}}
 for(int i=r-1;i>=0;i--)for(int j=0;j<b;j++){double v=U[i][j];for(int q=i+1;q<r;q++)v-=A[i][q]*X[P[q]][j];X[P[i]][j]=v/A[i][i];mx=max(mx,abs(X[P[i]][j]));}
 D=max(1,int(min(16384.,3999./mx)));for(int i=0;i<k;i++)for(int j=0;j<b;j++)Y[i][j]=llround(max(-4000.,min(4000.,X[i][j]*D)));
 for(int i=0;i<k;i++)for(int j=0;j<b;j++)for(int t=0;t<k;t++)V[i][j]+=S[i][t]*Y[t][j];
 for(int i=0;i<b;i++)for(int j=0;j<b;j++){
 long long a=(1LL+27*(i==j))*D*D;for(int t=0;t<k;t++)a+=Y[t][i]*V[t][j]-D*(L[t][i]*Y[t][j]+L[t][j]*Y[t][i]);T[i][j]=a;}
 }
 bool ok(int mask){
 int tags[b],z=0;for(int j=0;j<b;j++)if(mask>>j&1)tags[z++]=j;
 long long G[b][b];double Q[b][b],ys[b]={};int ord[b];double unit=1./D/D;for(int i=0;i<z;i++){ord[i]=i;for(int j=0;j<z;j++)Q[i][j]=unit*(G[i][j]=T[tags[i]][tags[j]]-9LL*D*D*int(g[28+tags[i]]>>(28+tags[j])&1));}
 for(int r=0;r<z;r++){int p=r,w=-1;double mx=Q[r][r];
  for(int i=r;i<z;i++){if(Q[i][i]<-.000001){w=i;ys[i]=1;break;}if(Q[i][i]>mx){mx=Q[i][i];p=i;}}
  if(w<0&&mx<1e-9){for(int i=r;i<z&&w<0;i++)for(int j=r;j<i;j++)if(Q[i][i]+Q[j][j]<2*abs(Q[i][j])-.00001){w=i;ys[i]=1;ys[j]=Q[i][j]>0?-1:1;break;}if(w<0)return true;}
  if(w>=0){for(int j=r-1;j>=0;j--){double v=0;for(int t=j+1;t<z;t++)v+=ys[t]*Q[j][t];ys[j]=-v/Q[j][j];}double d=0;for(int i=0;i<z;i++)d=max(d,abs(ys[i]));for(int s=50;s<=50000;s*=10){long long q[b];for(int i=0;i<z;i++)q[ord[i]]=llround(ys[i]*s/d);__int128 e=0;for(int i=0;i<z;i++)for(int j=0;j<z;j++)e+=(__int128)q[i]*q[j]*G[i][j];if(e<0)return false;}return true;}
  if(p!=r){swap(ord[r],ord[p]);for(int i=0;i<z;i++)swap(Q[r][i],Q[p][i]);for(int i=0;i<z;i++)swap(Q[i][r],Q[i][p]);}
  for(int i=r+1;i<z;i++){double c=Q[r][i]/Q[r][r];for(int j=i;j<z;j++)Q[j][i]=Q[i][j]-=c*Q[r][j];}
 }return true;
 }
};BBProj bp;
