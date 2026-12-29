struct Proj{static const int M=37;vector<array<int,M>> ker;bool null(int c[M]){for(auto&w:ker){long long v=0;for(int i=0;i<M;i++)v+=(long long)w[i]*c[i];if(v)return false;}return true;}long long d[M][M]{},h=400;void init(const A39&a){
 double z[M][2*M]{};int k[M][M],col[M],m=0; // elimination merely proposes integral T and kernel witnesses; test all witnesses exactly
 double v0[M][M];for(int i=0;i<M;i++)for(int j=0;j<M;j++)v0[i][j]=k[i][j]=27*(i==j)+1-9*int(a[2+i]>>(2+j)&1);
 for(int j=0;j<M;j++){int p=m;for(int i=m+1;i<M;i++)if(abs(v0[i][j])>abs(v0[p][j]))p=i;
 if(abs(v0[p][j])<1e-8)continue;for(int t=0;t<M;t++)swap(v0[m][t],v0[p][t]);double x=v0[m][j];for(int t=0;t<M;t++)v0[m][t]/=x;
 for(int i=0;i<M;i++)if(i!=m){double q=v0[i][j];for(int t=0;t<M;t++)v0[i][t]-=q*v0[m][t];}col[m++]=j;}
 for(int j=0;j<M;j++)if(find(col,col+m,j)==col+m){
 for(int scale=1;scale<=1024;scale++){array<int,M> w{};w[j]=scale;for(int t=0;t<m;t++)w[col[t]]=llround(-scale*v0[t][j]);bool ok=true;
 for(int h=0;h<M;h++){long long v=0;for(int t=0;t<M;t++)v+=(long long)k[h][t]*w[t];if(v){ok=false;break;}}if(ok){ker.push_back(w);break;}}}
 for(int i=0;i<m;i++)for(int j=0;j<m;j++){z[i][j]=k[col[i]][col[j]];z[i][j+m]=(i==j);}
 for(int i=0;i<m;i++){int x=i;for(int j=i+1;j<m;j++)if(abs(z[j][i])>abs(z[x][i]))x=j;if(abs(z[x][i])<1e-9)return;if(x!=i)for(int l=0;l<2*m;l++)swap(z[i][l],z[x][l]);double f=z[i][i];for(int j=0;j<2*m;j++)z[i][j]/=f;for(int j=0;j<m;j++)if(j!=i){double w=z[j][i];for(int l=0;l<2*m;l++)z[j][l]-=w*z[i][l];}}
 long long T[M][M]{},R[M][M]{};for(int i=0;i<m;i++)for(int j=0;j<m;j++){double f=(z[i][j+m]+z[j][i+m])*h*0.5;if(!isfinite(f)||abs(f)>500000)return;T[col[i]][col[j]]=llround(f);}
 for(int i=0;i<M;i++)for(int j=0;j<M;j++){long long v=h*(i==j);for(int l=0;l<M;l++)v-=k[i][l]*T[l][j];R[i][j]=v;}for(int i=0;i<M;i++)for(int j=0;j<M;j++){long long v=h*T[i][j];for(int l=0;l<M;l++)v+=T[l][i]*R[l][j];d[i][j]=v;}for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(d[i][j]>1000000000LL||d[i][j]<-1000000000LL){for(auto&row:d)for(auto&e:row)e=0;return;}
 }
 long long wo(int wing[],long long cc[]){long long v=0;for(int i=0;i<6;i++)for(int j=0;j<6;j++)v+=(i/3==j/3?1:-1)*d[wing[i]-2][wing[j]-2];for(int k=0;k<12;k++){cc[k]=0;for(int i=0;i<6;i++)cc[k]+=(i<3?-1:1)*d[25+k][wing[i]-2];} return v;}
 bool ok(int gp,int bn,const long long cc[],long long v){int st[8],s[8],n=0;for(int g=gp;g;g&=g-1)st[n]=__builtin_ctz(g),s[n++]=1;for(int g=bn;g;g&=g-1)st[n]=__builtin_ctz(g),s[n++]=-1;assert(n<=8);for(int i=0;i<n;i++){v+=2*s[i]*cc[st[i]];for(int j=0;j<n;j++)v+=s[i]*s[j]*d[25+st[i]][25+st[j]];}return (__int128)63*v<=(__int128)16*h*h;}
};

