// Exact Schur residual of station Gram on 41 sites mod 7.
struct Schur {
 int det=1,iso=0,r=0,n=41, g[41][41]={},a[41][41]={},v[41][82]={},ii[41]={},off[41]={}, inv[7]={0,1,4,5,2,3,6};
 int w[41]={},q[41][41]={},q0=0, q1[41]={},e0[41]={},e1[41][41]={};using A=array<unsigned char,41>;
 void init(){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=g[i][j]=i==j?0:(K[i]>>j&1)?6:1;
 for(int j=0;j<n;j++){int k=r;while(k<n&&!a[k][j])++k;if(k==n)continue;ii[r]=j;if(k!=r)for(int i=0;i<n;i++)swap(a[k][i],a[r][i]);int z=inv[a[r][j]];
 for(k=r+1;k<n;k++)if(a[k][j]){int t=z*a[k][j]%7;for(int i=j;i<n;i++)a[k][i]=(a[k][i]+42-t*a[r][i])%7;}r++;}
 for(int i=0;i<r;i++){for(int j=0;j<r;j++)v[i][j]=g[ii[i]][ii[j]];v[i][i+r]=1;}
 for(int c=0;c<r;c++){int j=c;while(j<r&&!v[j][c])j++;assert(j<r);if(c!=j)for(int i=0;i<2*r;i++)swap(v[c][i],v[j][i]);if(j!=c)det=7-det;det=det*v[c][c]%7;int t=inv[v[c][c]];for(int i=0;i<2*r;i++)v[c][i]=t*v[c][i]%7;
 for(j=0;j<r;j++)if(j!=c&&v[j][c]){t=v[j][c];for(int i=0;i<2*r;i++)v[j][i]=(v[j][i]+42-t*v[c][i])%7;}}
 int d=38-r;iso=d<0?-1:d/2;int z=(d/2%2==0?1:6)*det%7;if(d>=0&&d%2==0&&z!=1&&z!=2&&z!=4)iso--;
 for(int i=0;i<n;i++)off[i]=-1;for(int i=0;i<r;i++)off[ii[i]]=i;
 // k(m)=1-2 chi_m mod7. B(m,m)=k_J^t G_JJ^-1 k_J.
 for(int i=0;i<r;i++)for(int j=0;j<r;j++){int z=v[i][r+j];q0+=z;q1[ii[i]]-=4*z;q[ii[i]][ii[j]]=4*z;}
 for(int i=0;i<n;i++)if(off[i]<0){for(int j=0;j<r;j++){int coef=0;for(int k=0;k<r;k++)coef+=g[i][ii[k]]*v[k][r+j];coef%=7;e0[i]-=coef;e1[i][ii[j]]+=2*coef;}e0[i]+=1;e1[i][i]-=2;}
 }
 pair<int,int> desc(U m)const{int ee=0,scale=0;if(r>=34)for(int i=0;i<n;i++)if(off[i]<0){int a=e0[i];each(m,[&](int j){a+=e1[i][j];});a=(a%7+7)%7;if(!scale&&a)scale=inv[a];ee=ee*7+(scale*a)%7;}
 int b=q0;each(m,[&](int i){b+=q1[i];each(m,[&](int j){b+=q[i][j];});});return {ee,(b%7+7)%7};}
};

