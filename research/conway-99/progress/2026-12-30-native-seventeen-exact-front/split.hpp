struct Choice {U x;int bits;I z[N],a;};
struct Split {
 int Lm,Rm,Ls[N],Rs[N],nl,nr;U known,seed;
 I V[N][N],D;int ord[N],r;
 vector<Choice> lists[N];vector<int>ix[N];int use[N];
 long long nodes=0,raw=0,ok=0;Set&F;const vector<Rel>&re;
 Split(Set&f,const vector<Rel>&rr):F(f),re(rr){}
 int h(int i,int j){return i==j?22:(seed>>pos(i,j)&1)?-5:4;}
 bool prepare(U g,U kn){seed=g;known=kn;Lm=Rm=0;int allv=(1<<N)-1;
 int last=c[N-1],ri=0;for(int p=0;p<N;p++)if(c[p]==last)ri|=1<<p;
 Lm=allv^ri;assert(!((scope(Lm)|scope(ri))&~kn));
 if(!Lm){fprintf(stderr,"NO SPLIT\n");exit(2);}Rm=Lm^allv;nl=nr=0;for(int i=0;i<N;i++)if(Lm>>i&1)Ls[nl++]=i;else Rs[nr++]=i;
 I T[N][N]{};for(int i=0;i<nl;i++){ord[i]=Ls[i];for(int j=0;j<nl;j++)T[i][j]=h(Ls[i],Ls[j]);}
 I d=1;r=0;for(int i=0;i<nl;i++){int j=i;for(int k=i;k<nl;k++)if(T[k][k]<0)return false;while(j<nl&&!T[j][j])j++;if(j==nl){for(int k=i;k<nl;k++)for(int l=i;l<nl;l++)if(T[k][l])return false;break;}
 if(j!=i){swap(ord[i],ord[j]);for(int k=0;k<nl;k++)swap(T[i][k],T[j][k]);for(int k=0;k<nl;k++)swap(T[k][i],T[k][j]);}I p=T[i][i];for(int k=i+1;k<nl;k++)for(int l=i+1;l<nl;l++){I v=T[k][l]*p-T[k][i]*T[i][l];I dv=i==0?9:d;assert(v%dv==0);T[k][l]=v/dv;}d=p;r++;}
 I A[N][2*N]{};for(int i=0;i<r;i++)for(int j=0;j<r;j++){int u=ord[i],v=ord[j],o=ord[0]; A[i][j]=i==0&&j==0?22:!i?(h(o,v)-22)/3:!j?(h(u,o)-22)/3:(h(u,v)+22-h(u,o)-h(o,v))/9;A[i][r+j]=i==j;}d=1;
 for(int j=0;j<r;j++){I p=A[j][j];for(int i=0;i<r;i++)if(i!=j){I b=A[i][j];for(int k=0;k<2*r;k++)if(k!=j){I v=A[i][k]*p-b*A[j][k];assert(v%d==0);A[i][k]=v/d;}A[i][j]=0;}d=p;}D=9*d;for(int i=0;i<r;i++)for(int j=0;j<r;j++)V[i][j]=0;
for(int i=0;i<r;i++)for(int j=0;j<r;j++){I t=A[i][r+j];int a=i?1:3,b=j?1:3;V[i][j]+=a*b*t;if(i)V[0][j]-=b*t;if(j)V[i][0]-=a*t;if(i&&j)V[0][0]+=t;}
I div=D;for(int i=0;i<r;i++)for(int j=0;j<r;j++){I a=V[i][j];if(a<0)a=-a;I v=div;while(a){I t=v%a;v=a;a=t;}div=v;}D/=div;for(int i=0;i<r;i++)for(int j=0;j<r;j++)V[i][j]/=div;return true;}
 bool triple(U kn,U g){
  int a[N]{},zero[N]{};for(int i=0;i<N;i++)for(int j=0;j<i;j++){U bit=U(1)<<pos(i,j);int *b=g&bit?a:kn&bit?zero:nullptr;if(b){b[i]|=1<<j;b[j]|=1<<i;}}
 for(int i=0;i<N;i++)for(int s=a[i]&((1<<i)-1);s;s&=s-1){int j=__builtin_ctz(s),v=a[i]&a[j];for(int w=v&((1<<j)-1);w;w&=w-1){int k=__builtin_ctz(w);int Z=zero[i]&zero[j]&zero[k],used=0,ec=0;for(int v=Z;v;v&=v-1){int u=__builtin_ctz(v);int d=__builtin_popcount(a[u]&Z);if(d)used|=1<<u;ec+=d;}if(__builtin_popcount(used)>3||(kn==all&&ec&&ec!=6))return false;for(int t=v&a[k]&((1<<k)-1);t;t&=t-1){int l=__builtin_ctz(t);if((v&a[k]&a[l])||(zero[i]&zero[j]&zero[k]&zero[l]))return false;}}}
 return true;}
 U scs[N];int finalidx[1<<N];
  void make(int j){int p=Rs[j];auto&L=lists[j];L.clear();U sc=0;for(int i=0;i<nl;i++)sc|=U(1)<<pos(Ls[i],p);scs[j]=sc;int b=0;for(int y=0;y<N;y++)if(y!=p&&(seed>>pos(y,p)&1))b|=1<<y;
 for(int v=0;v<1<<nl;v++){int bm=0;U x=0;for(int i=0;i<nl;i++)if(v>>i&1){x|=U(1)<<pos(Ls[i],p);bm|=1<<Ls[i];}if((x^(seed&sc))&known)continue;
 int ax=(b&Rm)|bm,cum=0;for(int v=ax;v;v&=v-1)cum^=c[__builtin_ctz(v)];if(cum)continue;
 bool keep=true;for(auto R:re){int need=2*((R.plus>>p&1)-(R.minus>>p&1))+4*(pop(R.plus)-pop(R.minus))/9;if(pop(ax&R.plus)-pop(ax&R.minus)!=need){keep=false;break;}}if(!keep)continue;
 Choice q{};q.x=x;q.bits=bm;int yy[N];for(int k=0;k<r;k++)yy[k]=(bm>>ord[k]&1)?-5:4;
 for(int k=0;k<r;k++)for(int l=0;l<r;l++)q.z[k]+=V[k][l]*yy[l];
 for(int t=r;t<nl;t++){I v=0;for(int k=0;k<r;k++)v+=h(ord[t],ord[k])*q.z[k];if(v!=D*((bm>>ord[t]&1)?-5:4)){keep=false;break;}}if(!keep)continue;
 q.a=22*D;for(int k=0;k<r;k++)q.a-=yy[k]*q.z[k];if(q.a<0||!triple(known|sc,seed|q.x))continue;L.push_back(q);}}
 int order[N];
 int prime, inv[200],GH[N][N]; vector<vector<short>> pairtab[N][N];bool twins[N][N]{};
 int md(I v){int x=int(v%prime);return x<0?x+prime:x;}
 void tables(){
 prime=0;for(int p:{101,103,107,109,113,127,131,137,139,149,151,157,163,167,173})if(D%p){prime=p;break;}assert(prime);
 for(int v=1;v<prime;v++)for(int t=1;t<prime;t++)if((v*t)%prime==1){inv[v]=t;break;}
 for(int i=0;i<nr;i++)for(int j=0;j<nr;j++)if(i!=j){int p=Rs[i],q=Rs[j];bool same=c[p]==c[q];for(int t=0;t<N&&same;t++)if(t!=p&&t!=q)same=!(((known>>pos(p,t)^known>>pos(q,t))&1)||((seed>>pos(p,t)^seed>>pos(q,t))&1));twins[i][j]=same;
 if(i>j)continue;
 pairtab[i][j].assign(lists[i].size(),vector<short>(lists[j].size()));pairtab[j][i].assign(lists[j].size(),vector<short>(lists[i].size()));
 for(int h=0;h<(int)lists[i].size();h++)for(int k=0;k<(int)lists[j].size();k++){auto&a=lists[i][h];auto&b=lists[j][k];
 I t=D*this->h(p,q);for(int l=0;l<r;l++)t-=a.z[l]*((b.bits>>ord[l]&1)?-5:4);
 int code=t*t>a.a*b.a?-1:md(t);
 pairtab[i][j][h][k]=pairtab[j][i][k][h]=code;
 }}
 }
 bool modular(int n){if(n<=14-r)return true;int H[N][N];for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i][j]=GH[i][j];int rk=0;
 for(int j=0;j<n;j++){int b=rk;while(b<n&&!H[b][j])b++;if(b==n)continue;if(rk>=14-r)return false;if(b!=rk)for(int t=j;t<n;t++)swap(H[b][t],H[rk][t]);for(int i=rk+1;i<n;i++)if(H[i][j]){int k=(prime-H[i][j])*inv[H[rk][j]]%prime;for(int t=j+1;t<n;t++)H[i][t]=(H[i][t]+k*H[rk][t])%prime;}rk++;}return true;}
 void go(int z,U kn,U g){++nodes;
 if(z==nr){for(int i=0;i<nl;i++){int t=0,p=Ls[i];for(int j=0;j<N;j++)if(j!=p&&(g>>pos(j,p)&1))t^=c[j];if(t)return;}raw++;if(realcheck(g,kn,re)&&triple(kn,g)&&ok11(g,wmasks)&&psd(g,0)){ok++;F.insert(can.run(g));}return;}
 int j=order[z],p=Rs[j];U sc=0;for(int i=0;i<nl;i++)sc|=U(1)<<pos(Ls[i],p);
 int begin=0,end=lists[j].size();
 if(z+1==nr&&c[p]){int match=0;for(int i=0;i<nl;i++){int h=Ls[i],v=0;for(int k=0;k<N;k++)if(k!=p&&k!=h&&(g>>pos(k,h)&1))v^=c[k];if(v&&v!=c[p])return;if(v)match|=1<<h;}begin=finalidx[match];if(begin<0)return;end=begin+1;}
 for(int a=begin;a<end;a++){auto&q=lists[j][a];bool pass=true;for(int l=0;l<z;l++){
  int k=order[l],t=Rs[k],ix=use[k];int val=pairtab[j][k][a][ix];
 if(val<0 || (twins[j][k] && q.bits<lists[k][ix].bits)){pass=false;break;}GH[z][l]=GH[l][z]=val;
 }if(!pass)continue;GH[z][z]=md(q.a);if(!modular(z+1))continue;use[j]=a;go(z+1,kn|sc,g|q.x);}}
 void run(U g,U kn){if(!prepare(g,kn)||!triple(kn,g))return;for(int j=0;j<nr;j++){make(j);order[j]=j;}stable_sort(order,order+nr,[&](int a,int b){return lists[a].size()<lists[b].size();});
 tables();memset(finalidx,-1,sizeof(finalidx));for(int i=0;i<(int)lists[order[nr-1]].size();i++)finalidx[lists[order[nr-1]][i].bits]=i;fprintf(stderr,"split n%d/r%d lists",nl,r);for(int j=0;j<nr;j++)fprintf(stderr," %zu",lists[order[j]].size());fprintf(stderr,"\n");go(0,kn,g);}
};

