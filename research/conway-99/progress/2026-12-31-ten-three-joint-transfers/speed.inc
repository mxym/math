using ll=long long;using i128=__int128_t;struct Inv{int n,k;ll d,U[30][30];};Inv iv[2];string invpath;
void loadinv(){ifstream f(invpath);assert(f.good());for(auto &z:iv){f>>z.n>>z.k>>z.d;assert(z.n==z.k);int u;for(int i=0;i<z.n;i++){f>>u;assert(u==i);}for(int i=0;i<z.n;i++)for(int j=0;j<z.n;j++)f>>z.U[i][j];ll h;for(int i=0;i<z.n;i++)for(int j=0;j<z.n;j++){f>>h;assert(h==z.d*(i==j));}}}
struct Atom{int mask;ll dc[2],v[2][30],high[2][10];};vector<Atom>ca[10];
unsigned char canI[16][11][1024]; int orderC[10],ams[10],assI[16],assignedC;ll residual[2][10][10];long long countsCol[10],psCuts[2],rowsOK[3];bool forceFull=false;
int coreval(int i,int j,int g,int m){int x=O[i];if(!g){if(j<8)return 63*mask_v[x][j]+7*(1+(j>=4));return 7-63*(j<12?0:(m>>(j-12)&1));}
 if(j<4)return -2+11*(oc[i]>>j&1);return -2+11*(j<8?0:(m>>(j-8)&1));}
ll form(int g,int i,int j){return g?(44*(i==j)-2+11*(ng[i]>>j&1)):(7+189*(i==j)-63*(ng[i]>>j&1));}
unordered_map<int,Atom> hitAtom[10];unordered_set<int> badAtom[10];
void genCols(){
 init33();for(int i=0;i<10;i++){ca[i].clear();int a0=0,a1=0;for(int k=0;k<NI;k++){int v=0,z=1;for(int m:row[k])v|=m>>i&1,z&=m>>i&1;a0|=v<<k;a1|=z<<k;}
 int free=a0&~a1,goal=tar[i]-bc(a1),nf=bc(free),qmax=1<<nf;int one[16],nh=0;for(int v=free;v;v&=v-1)one[nh++]=v&-v;
 for(int q=goal>=0&&goal<=nf?(1<<goal)-1:qmax;q<qmax;){int m=a1;for(int v=q;v;v&=v-1)m|=one[__builtin_ctz(unsigned(v))];
 if(checkOdd(i,m)){auto found=hitAtom[i].find(m);if(found!=hitAtom[i].end()){ca[i].push_back(found->second);}else if(!badAtom[i].count(m)){bool ok=true;Atom a{};a.mask=m;
 for(int g=0;g<2&&ok;g++){int n=iv[g].n;ll vp[30]={};for(int j=0;j<n;j++)vp[j]=coreval(i,j,g,m);
 for(int j=0;j<n;j++)for(int k=0;k<n;k++)a.v[g][j]+=iv[g].U[j][k]*vp[k];
 a.dc[g]=form(g,i,i)*iv[g].d;for(int j=0;j<n;j++)a.dc[g]-=vp[j]*a.v[g][j];
 if(a.dc[g]<0){ok=0;break;}for(int j=0;j<10;j++)for(int k=0;k<n;k++)a.high[g][j]+=a.v[g][k]*coreval(j,k,g,0);}
 if(ok){hitAtom[i][m]=a;ca[i].push_back(a);}else badAtom[i].insert(m);}}if(!q)break;int lb=q&-q,r=q+lb;q=r|(((q^r)>>2)/lb);}orderC[i]=i;}
 sort(orderC,orderC+10,[](int a,int b){return make_pair(ca[a].size(),a)<make_pair(ca[b].size(),b);});}
ll cross2(int g,int i,Atom const&a,int j,Atom const&b){ll px=form(g,i,j)*iv[g].d-a.high[g][j];for(int h=b.mask;h;h&=h-1)px+=(g?-11:63)*a.v[g][(g?8:12)+__builtin_ctz(unsigned(h))];return px;}
bool rqPSD(int n,ll b[10][10]){
 double a[10][10]={},R[10][10];bool used[10]={};double scale=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)scale=max(scale,abs(double(b[i][j])));if(scale==0)return true;
 for(int i=0;i<n;i++){a[i][i]=1;for(int j=0;j<n;j++)R[i][j]=b[i][j]/scale;}
 for(int t=0;t<n;t++){int p=-1;for(int i=0;i<n;i++)if(!used[i]){if(R[i][i]<-1e-12){double M=0;for(int j=0;j<n;j++)M=max(M,abs(a[i][j]));assert(M>0);for(int scale:{128,2048,32768}){ll x[10];for(int j=0;j<n;j++)x[j]=llround(scale*a[i][j]/M);i128 s=0;for(int j=0;j<n;j++)for(int k=0;k<n;k++)s+=i128(x[j])*x[k]*b[j][k];if(s<0)return false;}}
 if(p<0||R[i][i]>R[p][p])p=i;}if(p<0||R[p][p]<1e-11)break;
 used[p]=1;for(int i=0;i<n;i++)if(!used[i]){double h=R[i][p]/R[p][p];for(int j=0;j<n;j++)if(!used[j])R[i][j]-=h*R[p][j];for(int j=0;j<n;j++)a[i][j]-=h*a[p][j];}}
return true;}
int chosen[10];long long maxLoop=10000000,nLoop;bool colSearch(int dep){if(++cnt>lim||nLoop>maxLoop)return true;
 if(dep==10){for(int k=0;k<NI;k++){maskI[k]=assI[k];seen[k]=1;}bool ok=full33();for(int k=0;k<NI;k++)seen[k]=0;if(ok){done++;cout<<currwd;for(int k=0;k<NI;k++)cout<<" "<<maskI[k];cout<<"\n";}return stopReason!=0;}
 int i=orderC[dep];for(int ci=0;ci<(int)ca[i].size();ci++){nLoop++;auto&a=ca[i][ci];int v=a.mask;bool ok=true;
 // Dynamic canonical representative is lexicographically nondecreasing on the fixed column order inside each equal-signature group.
 for(int k=0;k<NI&&ok;k++)if(nextx[k]>=0&&assI[k]==assI[nextx[k]] && (v>>k&1)<(v>>nextx[k]&1))ok=false;
 for(int d=0;d<dep&&ok;d++){int j=orderC[d];auto&b=ca[j][chosen[d]];if(bc(v&b.mask)>room[min(i,j)][max(i,j)]){ok=false;break;}
 for(int g=0;g<2;g++){ll u=cross2(g,i,a,j,b);if(i128(u)*u>i128(a.dc[g])*b.dc[g]){ok=false;break;}residual[g][d][dep]=residual[g][dep][d]=u;}}if(!ok)continue;
 for(int k=0;k<NI&&ok;k++){int tg=assI[k]|(((v>>k)&1)<<i),fix=assignedC|1<<i;if(!canI[k][dep][tg])ok=false;
 if(v>>k&1)for(int l=0;l<k;l++)if((v>>l&1)&&bc(assI[k]&assI[l])+bc(C[k]&C[l])+int(mateI[k]==l)>=2)ok=false;}if(!ok)continue;
 for(int g=0;g<2;g++){residual[g][dep][dep]=a.dc[g];if(dep>=2&&!rqPSD(dep+1,residual[g])){ok=false;psCuts[g]++;break;}}if(!ok)continue;
 assignedC|=1<<i;for(int k=0;k<NI;k++)assI[k]|=((v>>k)&1)<<i;chosen[dep]=ci;countsCol[dep]++;auto u=colSearch(dep+1);assignedC&=~(1<<i);for(int k=0;k<NI;k++)assI[k]&=~(1<<i);if(u)return true;
 }return false;}
bool runCols(){genCols();for(int i=0;i<10;i++)if(ca[i].empty())return false;
 for(int k=0;k<NI;k++){int f=0; for(int d=0;d<10;d++){f|=1<<orderC[d];auto& bits=canI[k][d];memset(bits,0,1024);for(int w:row[k])bits[w&f]=1;}}
 assignedC=0;memset(assI,0,sizeof assI);nLoop=0;return colSearch(0);}
