using W=__int128_t;using Z=int64_t;
struct Gram{
 static constexpr int S0=32;static constexpr Z T=Z(1)<<36;int n,p[S0];Z d[S0],a[S0][S0];int M[S0][S0];bool initialize(int n0){
  n=n0;Z H[S0][S0];for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i][j]=Z(M[i][j])*T;
  // Pivot only to fixed host vertices. At every stage all remaining diagonal entries, including the optional next station, receive n+1 ticks.
  for(int i=0;i<n;i++)p[i]=i;
  for(int s=0;s<n;s++){int best=s;for(int j=s;j<n;j++){if(H[p[j]][p[j]]<0)return false;if(H[p[j]][p[j]]>H[p[best]][p[best]])best=j;}
   swap(p[s],p[best]);int u=p[s];Z t=d[s]=H[u][u];assert(t<=10000*T);
   for(int l=s+1;l<n;l++){int j=p[l];Z b=a[s][j]=H[u][j];if(W(b)*b>W(t)*H[j][j])return false;}
   for(int l=s+1;l<n;l++){int i=p[l];for(int jj=s+1;jj<=l;jj++){int j=p[jj];Z v=H[i][j]-(t?Z(W(a[s][i])*a[s][j]/t):0)+(i==j?n+1:0);H[i][j]=H[j][i]=v;}}
  }return true;
 }
 bool append(int*b,int val)const{
  Z v[S0],h=val*T;for(int i=0;i<n;i++)v[i]=Z(b[i])*T;
  for(int s=0;s<n;s++){Z t=d[s],c=v[p[s]];if(h<0||W(c)*c>W(t)*h)return false;
   if(t&&c){for(int l=s+1;l<n;l++){int j=p[l];v[j]-=Z(W(c)*a[s][j]/t);}h-=Z(W(c)*c/t);}
   h+=n+1;
  }return h>=0;
 }
};
bool spec0(Solver&s,Gram&A,Gram&B){
 auto pop=[&](int i,int j,int t,int u){return i<j?pp[i][j][t][u]:pp[j][i][u][t];};
 auto f=[](int t){return (t==0)-(t==1);};
 auto u=[](int t){return t<2?5:t==2?14:-4;};auto y=[](int t){return t<2?540:t==2?-252:-54;};
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){int e=(s.g[i]>>j)&1;A.M[i][j]=27*(i==j)+1-9*e;B.M[i][j]=396*(i==j)-18+99*e;}
 for(int i=0;i<4;i++)for(int j=0;j<N;j++){int t=s.cl[i+2][j];A.M[24+i][j]=A.M[j][24+i]=63*f(t);A.M[28+i][j]=A.M[j][28+i]=u(t);B.M[24+i][j]=B.M[j][24+i]=y(t);}
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){int g=i==j?14:0,r=0;if(i!=j)for(int a=0;a<2;a++)for(int b=0;b<2;b++){int t=pop(i+2,j+2,a,b);g+=t*f(a)*f(b);r+=t*f(a);}
 int k=i==j?70:abs(g)==1?7:abs(g)==2?-2:16;A.M[24+i][24+j]=63*g; A.M[28+j][24+i]=A.M[24+i][28+j]=63*r;A.M[28+i][28+j]=k;B.M[24+i][24+j]=693*abs(g)-1372-11*k;}
 return A.initialize(32)&&B.initialize(28);
}
bool specAtom(const Sta&st,const Gram&A,const Gram&B){
 int x[32],y[28];for(int i=0;i<24;i++){int e=(st.p>>i)&1;x[i]=1-9*e;y[i]=99*e-18;}
 for(int i=0;i<4;i++){int t=st.t[i+2];x[24+i]=63*((t==0)-(t==1));x[28+i]=t<2?5:t==2?14:-4;y[24+i]=t<2?540:t==2?-252:-54;}
 return A.append(x,28)&&B.append(y,378);
}
