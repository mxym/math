using ll=long long;const int SEP=512,sz=32;
struct Sk{int x[sz]={},c[sz]={},u[sz]={};ll d=0;};struct Mod{bool fail=false;int n,G[sz][sz];double L[sz][sz];
 bool init(){fail=false;for(int i=0;i<n;i++)for(int j=0;j<=i;j++){double z=G[i][j]+.001*(i==j);for(int k=0;k<j;k++)z-=L[i][k]*L[j][k];if(i==j){if(z<1e-7){double w[32]={};w[i]=1;double ma=1;for(int k=i-1;k>=0;k--){double q=0;for(int j=k+1;j<=i;j++)q-=w[j]*L[j][k];w[k]=q/L[k][k];ma=max(ma,abs(w[k]));}for(int scale:{256,4096,65536}){ll p[32];for(int j=0;j<=i;j++)p[j]=llround(w[j]*scale/ma);__int128 u=0;for(int a=0;a<=i;a++)for(int b=0;b<=i;b++)u+=(__int128)p[a]*G[a][b]*p[b];if(u<0){fail=true;break;}}return false;}L[i][j]=sqrt(z);}else L[i][j]=z/L[j][j];}return true;}
 void get(Sk&s,int norm){double v[sz]={},w[sz]={};for(int i=0;i<n;i++){double z=s.x[i];for(int j=0;j<i;j++)z-=v[j]*L[i][j];v[i]=z/L[i][i];}for(int i=n-1;i>=0;i--){double z=v[i];for(int j=i+1;j<n;j++)z-=w[j]*L[j][i];w[i]=z/L[i][i];s.c[i]=llround(max(-32768.,min(32768.,SEP*w[i])));}
 ll s0=SEP*SEP*norm;for(int i=0;i<n;i++){int y=-SEP*s.x[i];for(int j=0;j<n;j++)y+=G[i][j]*s.c[j];s.u[i]=y;s0+=(ll)s.c[i]*(y-SEP*s.x[i]);}s.d=s0;}
 ll cross(const Sk&a,const Sk&b,int norm)const{ll u=norm*SEP*SEP;for(int i=0;i<n;i++)u+=(ll)a.c[i]*b.u[i]-(ll)a.x[i]*SEP*b.c[i];return u;}};
struct Psd{Sk s[2];};int fld[27][12],g12[12][12];Mod models[2][2];bool modok[2][2];Psd leftSk[19][256];unordered_map<int,Psd> colSk[8];int version[19][256]={},cfg=0;
int charge(int i){return 1+(i>=4&&i<8);}
void setup(int side){cfg++;int K=side?19:10; // side 0 = base anchors+odd ten, to price each F/T. side 1 = base anchors+F/T19 to price columns.
 for(int k=0;k<2;k++){auto &M=models[side][k];int d=k?8:12;M.n=K+d;for(int i=0;i<d;i++)for(int j=0;j<d;j++)M.G[i][j]= k?(44*(i==j)+11*(C[i]>>j&1)-2):(9*g12[i][j]-11*charge(i)*charge(j));
 for(int i=0;i<K;i++){int s1=side?i:(i<8?19+i:i-8);for(int j=0;j<d;j++)M.G[d+i][j]=M.G[j][d+i]=k?(-2+11*(side?(C[i+8]>>j&1):(i<8&&j==cw[i]))):(63*fld[s1][j]+7*charge(j));
 for(int j=0;j<K;j++){int e=side?(cc[i]>>j&1):(ga[i]>>j&1);M.G[d+i][d+j]=k?44*(i==j)+11*e-2:189*(i==j)+7-63*e;}}
 modok[side][k]=M.init();}}
void fillSig(int side,int a,int z,Psd&v){int K=side?19:10;int gg=side?19+a:a;int mask=side?z:(z|(fi[a]<<8));for(int k=0;k<2;k++){
 if(!modok[side][k]){v.s[k].d=1;continue;}auto &sk=v.s[k];int d=k?8:12;for(int i=0;i<d;i++)sk.x[i]=k?(-2+11*(side?(i==cw[a]):(C[8+a]>>i&1))):(63*fld[gg][i]+7*charge(i));
 for(int i=0;i<K;i++)sk.x[d+i]=k?(-2+11*(mask>>i&1)):(7-63*(mask>>i&1));models[side][k].get(sk,k?42:196);}}
Psd* price(int a,int m){if(a>=19){auto&mp=colSk[a-19];auto it=mp.find(m);if(it!=mp.end())return &it->second;auto&w=mp[m];fillSig(1,a-19,m,w);return &w;}if(a<2)return nullptr;auto&w=leftSk[a][m];if(version[a][m]!=cfg){fillSig(0,a,m,w);version[a][m]=cfg;}return &w;}
int eof(int a,int b){return a>=19?(ga[a-19]>>(b-19)&1):(cc[a]>>b&1);}
bool comp(int a,int x,int b,int y){if(a<2||b<2)return true;int s=a>=19;Psd*u=price(a,x),*v=price(b,y);int e=eof(a,b);for(int k=0;k<2;k++){if(!modok[s][k])continue;ll t=models[s][k].cross(u->s[k],v->s[k],k?-2+11*e:7-63*e);if((__int128)t*t>(__int128)u->s[k].d*v->s[k].d)return false;}return true;}
bool checkPSD(const array<V,27>&Ds){for(int s=0;s<2;s++){int ids[24],ms[24],num=0;for(int a=s?19:2;a<(s?27:19);a++)if(Ds[a].size()==1){ids[num]=a;ms[num++]=Ds[a][0];}
 if(num<3)continue;for(int k=0;k<2;k++){if(!modok[s][k])continue;auto &M=models[s][k];double L[24][24]={};ll G[24][24];for(int i=0;i<num;i++){auto&a=price(ids[i],ms[i])->s[k];for(int j=0;j<=i;j++){auto&b=price(ids[j],ms[j])->s[k];int e=eof(ids[i],ids[j]);ll z=i==j?a.d:M.cross(a,b,k? -2+11*e:7-63*e);G[i][j]=G[j][i]=z;}}
 // For any rationally witnessed negative direction: never use floating sign as elimination.
 bool full=true;for(int i=0;i<num&&full;i++){for(int j=0;j<i;j++){double v=G[i][j];for(int h=0;h<j;h++)v-=L[i][h]*L[j][h];L[i][j]=v/L[j][j];}
 double v=G[i][i];for(int j=0;j<i;j++)v-=L[i][j]*L[i][j];
 if(v>0.1){L[i][i]=sqrt(v);continue;}if(v<-.1){double w[24]={};w[i]=1;long double maxabs=1;for(int j=i-1;j>=0;j--){double z=0;for(int h=j+1;h<=i;h++)z-=L[h][j]*w[h];w[j]=z/L[j][j];maxabs=max(maxabs,(long double)abs(w[j]));}for(int sc:{128,2048,65536}){ll p[24];for(int g=0;g<=i;g++)p[g]=llround(w[g]*sc/maxabs);__int128 t=0;for(int g=0;g<=i;g++)for(int h=0;h<=i;h++)t+=(__int128)p[g]*G[g][h]*p[h];if(t<0)return false;}}full=false;}}
 }return true;}
