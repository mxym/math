struct Proj{static const int M=37;long long d[M][M]{},h=400;void init(const A39&a){
 double z[M][2*M];int k[M][M];for(int i=0;i<M;i++)for(int j=0;j<M;j++){k[i][j]=27*(i==j)+1-9*int(a[2+i]>>(2+j)&1);z[i][j]=k[i][j];z[i][j+M]=(i==j);}
 for(int i=0;i<M;i++){int x=i;for(int j=i+1;j<M;j++)if(abs(z[j][i])>abs(z[x][i]))x=j;if(abs(z[x][i])<1e-7)return;if(x!=i)for(int l=0;l<2*M;l++)swap(z[i][l],z[x][l]);double f=z[i][i];for(int j=0;j<2*M;j++)z[i][j]/=f;for(int j=0;j<M;j++)if(j!=i){double w=z[j][i];for(int l=0;l<2*M;l++)z[j][l]-=w*z[i][l];}}
 long long T[M][M],R[M][M];for(int i=0;i<M;i++)for(int j=0;j<M;j++){double f=(z[i][j+M]+z[j][i+M])*h*0.5;if(!isfinite(f)||abs(f)>500000)return;T[i][j]=llround(f);}for(int i=0;i<M;i++)for(int j=0;j<M;j++){long long v=h*(i==j);for(int l=0;l<M;l++)v-=k[i][l]*T[l][j];R[i][j]=v;}for(int i=0;i<M;i++)for(int j=0;j<M;j++){long long v=h*T[i][j];for(int l=0;l<M;l++)v+=T[l][i]*R[l][j];d[i][j]=v;}for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(d[i][j]>1000000000LL||d[i][j]<-1000000000LL){for(auto&row:d)for(auto&e:row)e=0;return;}
 }
 long long wo(int wing[],long long cc[]){long long v=0;for(int i=0;i<6;i++)for(int j=0;j<6;j++)v+=(i/3==j/3?1:-1)*d[wing[i]-2][wing[j]-2];for(int k=0;k<12;k++){cc[k]=0;for(int i=0;i<6;i++)cc[k]+=(i<3?-1:1)*d[25+k][wing[i]-2];} return v;}
 bool ok(int gp,int bn,const long long cc[],long long v){int st[8],s[8],n=0;for(int g=gp;g;g&=g-1)st[n]=__builtin_ctz(g),s[n++]=1;for(int g=bn;g;g&=g-1)st[n]=__builtin_ctz(g),s[n++]=-1;assert(n<=8);for(int i=0;i<n;i++){v+=2*s[i]*cc[st[i]];for(int j=0;j<n;j++)v+=s[i]*s[j]*d[25+st[i]][25+st[j]];}return (__int128)63*v<=(__int128)16*h*h;}
};

