struct Gram {
 static constexpr int n=39;
 array<array<int,n>,n> H{};array<array<double,n>,n> V{};
 double tr[n][n]{},q[n]{},s[n]{};int ord[n],r=0,base,off;
 bool neg(const array<double,n>& v,double zz=0,U m=0){
  double hi=fabs(zz);for(double a:v)hi=max(hi,fabs(a));if(hi<1e-22)return false;
  for(double sc:{64.,4096.,262144.,16777216.,1073741824.}){
   long long u[n];for(int i=0;i<n;i++)u[i]=llround(v[i]*sc/hi);long long z=llround(zz*sc/hi);
   __int128 sum=(__int128)base*z*z;for(int i=0;i<n;i++){sum+=(__int128)2*z*u[i]*(off+(off?-9:1)*int(m>>i&1));if(u[i]){long long t=0;for(int j=0;j<n;j++)t+=H[i][j]*u[j];sum+=(__int128)u[i]*t;}}if(sum<0)return true;}return false;
 }
 bool init(G39&g,bool plus){
   base=plus?4:28;off=plus?0:1;
   for(int i=0;i<n;i++){ord[i]=i;V[i].fill(0);V[i][i]=1;for(int j=0;j<n;j++)tr[i][j]=H[i][j]=plus?4*(i==j)+int(g[i]>>j&1):27*(i==j)+1-9*int(g[i]>>j&1);}
   for(r=0;r<n;r++){int best=r;for(int j=r+1;j<n;j++)if(tr[ord[j]][ord[j]]>tr[ord[best]][ord[best]])best=j;swap(ord[r],ord[best]); int i=ord[r]; q[i]=tr[i][i];
    if(q[i]<1e-7)break;
    for(int j=r+1;j<n;j++){int a=ord[j];double d=tr[a][i]/q[i];for(int k=j;k<n;k++){int b=ord[k];tr[b][a]=tr[a][b]-d*tr[i][b];tr[a][b]=tr[b][a];}for(int k=0;k<n;k++)V[a][k]-=d*V[i][k];}
   }
   for(int j=r;j<n;j++){int a=ord[j];if(tr[a][a]<-1e-7&&neg(V[a]))return false;for(int k=j+1;k<n;k++){int b=ord[k];if(fabs(tr[a][b])<1e-7)continue;auto t=V[a];double c=tr[a][b]<0?1:-1;for(int l=0;l<n;l++)t[l]+=c*V[b][l];if(neg(t))return false;}}
   for(int a=0;a<n;a++){s[a]=0;for(int j=0;j<n;j++)s[a]+=V[a][j]*off;}return true;
 }
 bool col(U m){double cost=base,ig[n];for(int j=0;j<n;j++){int a=ord[j];double v=s[a];for(U y=m;y;y&=y-1)v+=(off?-9:1)*V[a][bit(y)];ig[a]=v;if(j<r)cost-=v*v/q[a];else if(fabs(v)>1e-6){auto t=V[a];double f=-(base+1)/(2*v);for(auto &u:t)u*=f;if(neg(t,1,m))return false;}}
  if(cost< -1e-6){array<double,n> t{};for(int j=0;j<r;j++){int a=ord[j];double c=-ig[a]/q[a];for(int k=0;k<n;k++)t[k]+=c*V[a][k];}if(neg(t,1,m))return false;}return true;
 }
};
