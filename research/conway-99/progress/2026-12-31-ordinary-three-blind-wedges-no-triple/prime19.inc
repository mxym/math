// Independent real-rank necessary: an integral principal matrix cannot have greater rank
// modulo 19 than over R. No 7-rank assumption or fixed determinant class.
struct P19 {int n,r=0,J[58],ix[58],e0[58]={},e1[58][58]={},q0=0,q1[58]={},q[58][58]={},inv[19]={};int m(int x){return (x%19+19)%19;}
 P19(int n):n(n){int a[58][58],g[58][58],v[58][116]={};
 for(int i=1;i<19;i++)for(int j=1;j<19;j++)if(i*j%19==1)inv[i]=j;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=g[i][j]=i==j?9:(K[i]>>j&1)?11:1;
 for(int i=0;i<n;i++)ix[i]=-1;
 for(int c=0;c<n;c++){int k=r;while(k<n&&!a[k][c])k++;if(k==n)continue;ix[c]=r;J[r]=c;if(k!=r)for(int j=c;j<n;j++)swap(a[k][j],a[r][j]);int u=inv[a[r][c]];for(k=r+1;k<n;k++)if(a[k][c]){int d=u*a[k][c]%19;for(int j=c;j<n;j++)a[k][j]=m(a[k][j]-d*a[r][j]);}r++;}
 if(r<41||r>44)return;
 for(int i=0;i<r;i++){for(int j=0;j<r;j++)v[i][j]=g[J[i]][J[j]];v[i][i+r]=1;}
 for(int c=0;c<r;c++){int k=c;while(k<r&&!v[k][c])k++;assert(k<r);if(k!=c)for(int j=0;j<2*r;j++)swap(v[k][j],v[c][j]);int p=inv[v[c][c]];for(int j=0;j<2*r;j++)v[c][j]=p*v[c][j]%19;
 for(int i=0;i<r;i++)if(i!=c&&v[i][c]){int u=v[i][c];for(int j=0;j<2*r;j++)v[i][j]=m(v[i][j]-u*v[c][j]);}}
 for(int i=0;i<r;i++)for(int j=0;j<r;j++){int d=v[i][j+r];q0+=d;q1[J[i]]-=18*d;q[J[i]][J[j]]=81*d;}
 for(int i=0;i<n;i++)if(ix[i]<0){e0[i]=1;e1[i][i]=-9;for(int j=0;j<r;j++){int u=0;for(int k=0;k<r;k++)u+=g[i][J[k]]*v[k][r+j];u%=19;e0[i]-=u;e1[i][J[j]]+=9*u;}}
 }
 pair<U,int> des(U mask){if(r<41)return {0,0};int s=0;U e=0;for(int i=0;i<n;i++)if(ix[i]<0){int a=e0[i];each(mask,[&](int j){a+=e1[i][j];});a=m(a);if(a&&!s)s=inv[a];e=19*e+(a*s)%19;}
 int b=q0;each(mask,[&](int i){b+=q1[i];each(mask,[&](int j){b+=q[i][j];});});return {e,m(9-b)};}
};
