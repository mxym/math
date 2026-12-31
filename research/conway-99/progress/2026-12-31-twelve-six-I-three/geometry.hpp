#include <bits/stdc++.h>
using namespace std;using V=array<int,12>;int pc(int x){return __builtin_popcount((unsigned)x);}int lo(int x){return __builtin_ctz((unsigned)x);}
struct K{int f[14],a[14],n[12],D[12],fc[12][12],cap[12][14],u4,u6;V sig;};int src[12],A[12],tau[12],val[12],dem[12],df[12][12],core[12],eligible[12][4096],T[12],wish,within,edgeO,emask,intra[12],row[6],col[6],fixedO[12],mask6[12],ptr[6],nodeb,tmax=1000000;vector<int>sp1[12];int limit=12;long long node=0,full=0,cank=0,qtab=0;bool done=false,budget=false;

int nr,split,Bh,which[26],nf[70][12],perm[70][26],qty[70];
bool fits(int u,int k,int m){int b=k|(m<<14);
 for(int j=0;j<26;j++)if(!(perm[u][j]&(1<<(b>>j&1))))return false;
 for(int j=0;j<4;j++)if((k>>j&1)!=(nf[u][j]<0)||(k>>(j+10)&1)!=(nf[u][8+j]<0))return false;
 int dtI=4;for(int j=0;j<4;j++)dtI+=2*(nf[u][4+j]-nf[u][j]);dtI+=(pc(m&63)-pc(m>>6))/2;
 int must=0;for(int v=0;v<14;v++)if((k>>v)&1){int r=which[v],w=0;for(int j=0;j<4;j++)w+=nf[r][4+j]-nf[r][j];must+=w==-2;}
 int rem=14-pc(k)-pc(m);if(dtI<must||dtI>must+rem)return false;
 for(int j=0;j<4;j++){
  int t=4+4*nf[u][j+4];for(int z=b;z;z&=z-1)t+=nf[which[lo(z)]][j+4];if(t<0||t>rem)return false;
 }
 return true;}
void getroles(char*fn){ifstream cl(fn);cl>>nr>>split>>Bh;for(int&k:which)cl>>k;for(int u=0;u<nr;u++){cl>>qty[u];for(int &x:nf[u])cl>>x;for(int&v:perm[u])cl>>v;}assert(nr>0&&nr<70&&cl);}

// Exact principal PSD test by fraction-free symmetric elimination.
#include <gmpxx.h>
struct PSD30 {
 int n,rank; vector<vector<mpz_class>> a; vector<int> l;
 bool init(const vector<vector<int>>& G){
 n=G.size();rank=0;a.assign(n,vector<mpz_class>(n));l.resize(n);iota(l.begin(),l.end(),0);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=G[i][j];
 mpz_class last=1;
 for(int k=0;k<n;k++){int p=-1;
  for(int h=k;h<n;h++)if(a[h][h]<0)return false;else if(a[h][h]>0&&p<0)p=h;
  if(p<0){for(int i=k;i<n;i++)for(int j=k;j<i;j++)if(a[i][j]!=0)return false;return true;}
  if(p!=k){swap(a[k],a[p]);for(auto &row:a)swap(row[k],row[p]);swap(l[k],l[p]);}
  mpz_class d=a[k][k];
  for(int i=k+1;i<n;i++)for(int j=i;j<n;j++){
   a[i][j]=a[i][j]*d-a[k][i]*a[k][j];mpz_divexact(a[i][j].get_mpz_t(),a[i][j].get_mpz_t(),last.get_mpz_t());a[j][i]=a[i][j];}
 last=d;rank++;}
 return true;}
 bool extend(const int *v,int diag){
 // Use the same pivot order.  An extra coordinate of a PSD matrix must also give PSD after all these pivots.
 vector<mpz_class> t(n);for(int i=0;i<n;i++)t[i]=v[l[i]];
 mpz_class last=1,dd=diag;
 for(int k=0;k<rank;k++){
  const mpz_class &p=a[k][k];
  dd=dd*p-t[k]*t[k];if(dd<0)return false;mpz_divexact(dd.get_mpz_t(),dd.get_mpz_t(),last.get_mpz_t());
  for(int i=k+1;i<n;i++){t[i]=t[i]*p-t[k]*a[k][i];mpz_divexact(t[i].get_mpz_t(),t[i].get_mpz_t(),last.get_mpz_t());}last=p;
 }for(int j=rank;j<n;j++)if(t[j]!=0)return false;return true;}
} Gm,Gp;
int basal[4][4];long long sky[3];
void baseG(){
 int c[70]={};for(int j=0;j<split;j++)c[j]=qty[j];for(int j:which)c[j]++;
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){int s=0;for(int u=0;u<nr;u++){if(u>=split)assert(!nf[u][4+i]);s+=c[u]*nf[u][4+i]*nf[u][4+j];}basal[i][j]=9*s-44;}
}
bool admitG(const K&g){
 vector<vector<int>> M(30,vector<int>(30)),N(26,vector<int>(26));
 int adj[26];for(int i=0;i<14;i++)adj[i]=g.a[i]|(g.f[i]<<14);for(int i=0;i<12;i++)adj[i+14]=g.n[i]|(A[i]<<14);
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)M[i][j]=basal[i][j];
 for(int i=0;i<26;i++){for(int b=0;b<4;b++)M[i+4][b]=M[b][i+4]=63*nf[which[i]][4+b]+14;
 for(int j=0;j<26;j++){N[i][j]=44*(i==j)-2+11*(adj[i]>>j&1);M[i+4][j+4]=189*(i==j)+7-63*(adj[i]>>j&1);}}
 if(!Gm.init(M)){sky[0]++;return false;}if(!Gp.init(N)){sky[1]++;return false;}sky[2]++;return true;
}
bool plusrow(unsigned int w){int v[26];for(int i=0;i<26;i++)v[i]=11*(w>>i&1)-2;return Gp.extend(v,42);}
bool minusrow(unsigned int w,int u){int v[30];for(int i=0;i<4;i++)v[i]=63*nf[u][4+i]+14;for(int i=0;i<26;i++)v[4+i]=7-63*(w>>i&1);return Gm.extend(v,196);}

int wval(int u){int s=0;for(int j=0;j<4;j++)s+=nf[u][j+4]-nf[u][j];return s;}
int A26[26],WU[26],ZZ[26],bn[13],UU[26],oddsgn[26];long long cutsHere[6]{};
int fminceil(int x,int d){return x<=0?x/d:(x+d-1)/d;}
bool adm(int q,int n){if(n<0)return false;q=abs(q);if(n<11*q)return false;
 if(q==0 && (n>0&&n<14||n==16||n==24||n==26))return false;
 if(q==1&&n<=21)return false;
 if(q==2&&(n==24||n==28||n==30))return false;
 return true;}
bool shifts(const K&k){
 for(int i=0;i<14;i++)A26[i]=k.a[i]|(k.f[i]<<14);for(int i=0;i<12;i++)A26[i+14]=k.n[i]|(A[i]<<14);
 for(int i=0;i<26;i++)oddsgn[i]=i<14?0:i<20?1:-1;
 for(int i=0;i<26;i++){WU[i]=wval(which[i]);int sm=pc((A26[i]>>14)&63)-pc(A26[i]>>20);
 assert((WU[i]+sm-3*oddsgn[i])%2==0);UU[i]=(WU[i]+sm-3*oddsgn[i])/2;ZZ[i]=nf[which[i]][0]+nf[which[i]][1]-UU[i];}
 const int zNorm=122-14*wish;array<int,26> c;copy(ZZ,ZZ+26,c.begin());
 auto rec=[&](auto&&fn,int begin,int q,int n,int depth)->bool{
 if(!adm(q,n))return false;
 int b=0,x=0;for(int z:c){b+=z*z;x+=z;}if(b+(q>0?x:q<0?-x:abs(x))>n-11*abs(q))return false;
 if(depth==3)return true;
 for(int j=begin;j<26;j++)if(abs(c[j])>=2){int v=c[j]<0?1:-1;
  int nn=n+23+2*v*(7*c[j]+2*q);for(int z=A26[j];z;z&=z-1)c[lo(z)]-=v;c[j]+=3*v;
  bool ok=fn(fn,j+1,q+v,nn,depth+1);
  c[j]-=3*v;for(int z=A26[j];z;z&=z-1)c[lo(z)]+=v;if(!ok)return false;
 }return true;};
 return rec(rec,0,0,zNorm,0);
}
int tv(int u);
// H,J recovered directly from the ten K incidences and from T, including at all 73 exterior stations.
int HJ[2][26],dmiss[2],posm[2],doub[2],vshort[26],vdelta[26],vnorm,vq;
bool prepReceipts(K&k){
 int originalNorm=0; for(int i=0;i<10;i++)originalNorm+=7*pc(k.a[i]&1023);
 int s0[2]={117,906};int dx[2]={-1,-1};
 for(int a=0;a<2;a++){int pm=0,dm=0;for(int i=0;i<26;i++){
  int si=nf[which[i]][0]-nf[which[i]][1]+nf[which[i]][2]-nf[which[i]][3]+nf[which[i]][4]-nf[which[i]][5]+nf[which[i]][6]-nf[which[i]][7];
  int x=3*(s0[a]>>i&1)-pc(A26[i]&s0[a])+(a?si:-si);HJ[a][i]=x;
  if(x>1||x< -2)return false;if(x==1){pm|=1<<i;if(!(s0[a]>>i&1))dx[a]=i;}if(x==-2)dm|=1<<i;
 }
 dmiss[a]=6-pc(pm)-pc(dm);if(dmiss[a]<0||dmiss[a]>1)return false;posm[a]=pm;doub[a]=dm;
 for(int i=0;i<26;i++){if((pm>>i&1)&&(A26[i]&pm))return false;
  int seen=0;for(int j=0;j<26;j++)if(A26[i]>>j&1)seen+=HJ[a][j];
  int b=-10-4*HJ[a][i]-seen,n=14-pc(A26[i]);
  if(b>0||b< -n-dmiss[a])return false; if((pm>>i&1)&&pc(pm)==6&&pc(A26[i])!=-seen)return false;
  if((pm>>i&1)&&dm){bool saw0=false;for(int j=0;j<26;j++)if((A26[i]>>j&1)&&HJ[a][j]==0)saw0=true;if(saw0&&!(A26[i]&dm))return false;}
 }
 }
 // After adding the exceptional H-positive column, subtracting its J counterpart when present: all L+226 types obey the resulting (cost,charge), without assuming the result has unit entries.
 vnorm=originalNorm-162;vq=0;int pp[2]={dx[0],dx[1]};
 for(int i=0;i<26;i++){int T=tv(which[i]);vshort[i]=T-HJ[0][i]+HJ[1][i];vdelta[i]=0;}
 for(int a=0;a<2;a++)if(pp[a]>=0){int i=pp[a],s=a?-1:1;vnorm+=23+2*s*(7*vshort[i]+2*vq);vq+=s;
  vshort[i]+=3*s;for(int t=A26[i];t;t&=t-1)vshort[lo(t)]-=s;vdelta[i]=s;}
 if(!adm(vq,vnorm))return false;int ps=0,ms=0;
 for(int i=0;i<26;i++){ps+=vshort[i]*vshort[i];ms+=vshort[i];
  if(!adm(vq+1,vnorm+23+2*(7*vshort[i]+2*vq))||!adm(vq-1,vnorm+23-2*(7*vshort[i]+2*vq)))return false;
 }
 if(ps+abs(-11*vq-ms)>vnorm)return false;
 if(vnorm==20&&vq==0)for(int i=0;i<26;i++)for(int j=0;j<i;j++)if((A26[i]>>j&1)&&vshort[i]&&vshort[i]==vshort[j])return false;
 return true;
}
int rv(int k,int m){int w=k|(m<<14),v=pc(k&117)-pc(k&906);for(int t=w;t;t&=t-1)v-=vdelta[lo(t)];return v;}
bool receiptRow(int u,int k,int m){
 int w=k|(m<<14);for(int a=0;a<2;a++){int x=-pc(k&(a?906:117));if(x< -2||x==-2&&!dmiss[a])return false;
  if(pc(posm[a])==6&&(w&posm[a])&&x!=-1)return false;
  if(x==0&&doub[a])for(int p=w&posm[a];p;p&=p-1)if(!(A26[lo(p)]&doub[a]))return false;
  int seen=0;for(int b=w;b;b&=b-1)seen+=HJ[a][lo(b)];
  int r=-10-4*x-seen, rem=14-pc(w);if(r>0||r< -rem-(dmiss[a]&&x!=-2))return false;
 }
 int z=rv(k,m);if(!adm(vq+1,vnorm+23+2*(7*z+2*vq))||!adm(vq-1,vnorm+23-2*(7*z+2*vq)))return false;
 if(vnorm==20&&vq==0&&z)for(int t=w;t;t&=t-1)if(vshort[lo(t)]==z)return false;
 return true;
}


// Seven actual directions: Z,V,T and the four original b. Whole 99-vertex inner products obtained from their station identities; no unmarked contact guessed.
int HH[2][26],Vphys[26],Tphys[26],totalWf[12],wT0=-999;int vx0=-1,vx1=-1;
int tv(int u){return nf[u][0]-nf[u][1]+nf[u][2]-nf[u][3]+nf[u][4]-nf[u][5]+nf[u][6]-nf[u][7];}
bool transfers(const K&k){
 int sh[]={117,906},nn[7]={122-14*wish,0,52,26,26,26,26},q[7]={0,0,0,2,2,2,2},r[7][26],h[7][7]{},c[70]{};
 for(int j=0;j<split;j++)c[j]=qty[j];for(int j:which)c[j]++;
 int wt=0;for(int u=0;u<nr;u++)wt+=c[u]*wval(u)*tv(u);
 int ne=0;for(int a=0;a<10;a++)ne+=pc(k.a[a]&1023);nn[1]=7*ne-162;
 int s[26]={};for(int i=0;i<26;i++){
  int a=A26[i];Tphys[i]=tv(which[i]);s[i]=((sh[0]>>i)&1)-((sh[1]>>i)&1);
  HH[0][i]=3*((sh[0]>>i)&1)-pc(a&sh[0])-Tphys[i];HH[1][i]=3*((sh[1]>>i)&1)-pc(a&sh[1])+Tphys[i];
  Vphys[i]=r[1][i]=3*Tphys[i]-3*s[i]+pc(a&117)-pc(a&906);
  r[0][i]=ZZ[i];r[2][i]=Tphys[i];for(int b=0;b<4;b++)r[b+3][i]=nf[which[i]][4+b];}
 for(int i=0;i<7;i++)h[i][i]=nn[i];int wv=3*wt;
 for(int i=0;i<26;i++)wv-=7*s[i]*WU[i];
 auto dotU=[&](int b,int wf){for(int i=0;i<26;i++)wf-=7*oddsgn[i]*r[b][i];assert(wf%2==0);return wf/2;};
 h[0][1]=7*(r[1][0]+r[1][1])-dotU(1,wv);h[0][2]=7*(r[2][0]+r[2][1])-dotU(2,wt);h[1][2]=3*52-140;
 for(int b=0;b<4;b++){
  int wb=0,tb=0,sb=0;for(int u=0;u<nr;u++){wb+=c[u]*wval(u)*nf[u][4+b];tb+=c[u]*tv(u)*nf[u][4+b];}
  for(int i=0;i<26;i++)sb+=s[i]*r[3+b][i];
  h[0][3+b]=7*(r[3+b][0]+r[3+b][1])+8-dotU(3+b,wb);h[1][3+b]=3*tb-7*sb;h[2][3+b]=tb;
  for(int j=0;j<b;j++)h[j+3][b+3]=(basal[b][j]+44)/9;
 }
 auto trial=[&](int Q,int n,const array<int,26>&base)->bool{
   if(n<0||!adm(Q,n))return false;if(n>95)return true;
   array<int,26> row=base;
   auto fn=[&](auto&&go,int q0,int n0,int rem,int start)->bool{
    if(!adm(q0,n0))return false;int sq=0,ss=0;
    for(int z:row){sq+=z*z;ss+=z;}
    int rr=abs(-11*q0-ss),d=rr/73;int extra=73*d*d+(rr%73)*(2*d+1);if(sq+extra>n0)return false;
    if(rem==0)return true;
    for(int p=start;p<26;p++)if(abs(row[p])>=2){int v=row[p]<0?1:-1;int ns=n0+23+2*v*(7*row[p]+2*q0);
     for(int w=A26[p];w;w&=w-1)row[lo(w)]-=v;row[p]+=3*v;bool ok=go(go,q0+v,ns,rem-1,p+1);row[p]-=3*v;for(int w=A26[p];w;w&=w-1)row[lo(w)]+=v;if(!ok)return false;
    }return true;
   };return fn(fn,Q,n,2,0);
 };
 for(int a=0;a<=1;a++)for(int b=-1;b<=1;b++)for(int t=-1;t<=1;t++){if(!a&&!b&&!t)continue;int v[]={a,b,t,0,0,0,0};
  for(int add=-1;add<8;add++){if(add>=0)v[3+add/2]=add%2?-1:1;
   int Q=0,n=0;for(int i=0;i<7;i++)if(v[i]){Q+=q[i]*v[i];n+=nn[i]*v[i]*v[i];for(int j=i+1;j<7;j++)n+=2*v[i]*v[j]*h[i][j];}
   array<int,26> row{};if(n<=95){for(int i=0;i<26;i++)for(int j=0;j<7;j++)row[i]+=r[j][i]*v[j];if(!trial(Q,n,row))return false;}
   if(add>=0)v[3+add/2]=0;
  }
 }
 return true;
}

// On a fixed literal board the local allowable 14-neighbor choices are invariant under choice of all remaining high footprints.
struct Option{int k;vector<int> roles;};
vector<int> klookup[13],kr[16384];vector<Option> ecache[4096];unsigned long epoch=0,lastM[4096]{};
void startKcache(){
 for(auto&b:klookup)b.clear();for(auto&b:kr)b.clear();
 for(int u=0;u<nr;u++)if(u>=split||qty[u]>0){
  int fixed=0;for(int j=0;j<4;j++){fixed|=(nf[u][j]<0)<<j;fixed|=(nf[u][j+8]<0)<<(j+10);}
  for(int x=0;x<64;x++){int k=fixed|(x<<4),l=pc(k&117),r=pc(k&906);if(l>2||r>2)continue;
   int s=6+2*(r-l);if(kr[k].empty())klookup[s].push_back(k);kr[k].push_back(u);
 }}
}
bool Irole(int,int);
const vector<Option>& candidates(const K&g,int m){
 if(lastM[m]==epoch)return ecache[m];lastM[m]=epoch;auto&opt=ecache[m];opt.clear();int tr=0;for(int r=m;r;r&=r-1)tr+=val[lo(r)];
 if(abs(tr)>6)return opt;int unionO[12]={};
 for(int i=0;i<12;i++)unionO[i]=g.n[i]|(A[i]<<14);
 for(int k:klookup[tr+6]){
  int w=k|(m<<14);bool good=true;for(int j=0;j<26;j++)if(pc(w&A26[j])+((w>>j)&1)>2){good=false;break;}if(!good)continue;
  for(int t=w;t&&good;t&=t-1){int j=lo(t);for(int y=w&((1<<j)-1);y;y&=y-1){int i=lo(y);if(pc(A26[i]&A26[j])+((A26[i]>>j)&1)>=2){good=false;break;}}}
  if(!good||!receiptRow(0,k,m))continue;vector<int>v;for(int u:kr[k])if(Irole(u,m)&&fits(u,k,m))v.push_back(u);if(v.empty()||!plusrow(w))continue;
  for(int j=v.size();j--;)if(!minusrow(w,v[j]))v.erase(v.begin()+j);if(v.size())opt.push_back({k,move(v)});
 }
 return opt;
}

int reqI[12],iwant,ipoints;
int intype(int u){
 if(wval(u)!=-2)return 0;int w=0,b=0;for(int j=0;j<4;j++){w|=(nf[u][j]<0)<<j;b|=(nf[u][4+j]<0)<<j;}
 if(w==3||w==6||w==12||w==9)return 0;
 if(w==1||w==4)return w==1?1:-1;if(w==2||w==8)return w==2?2:-2;
 if(!w){if(b==3||b==12)return b==3?3:-3;if(b==5||b==10)return b==5?4:-4;if(b==6||b==9)return b==6?5:-5;}return 0;
}
int imax[70],isize[11];
void Iprep(){
 memset(isize,0,sizeof isize);int qty0[70]{};for(int j=0;j<split;j++)qty0[j]=qty[j];for(int j:which)qty0[j]++;for(int j=0;j<nr;j++)if(intype(j))isize[5+intype(j)]+=qty0[j];
 for(int u=0;u<nr;u++){int g=intype(u);imax[u]=g?isize[5-g]:0;}
 int mask=0;ipoints=22;for(int i=0;i<14;i++)if(WU[i]==-2){mask|=1<<i;ipoints--;}assert(ipoints==16);iwant=0;
 for(int i=0;i<12;i++){int a=14+i;reqI[i]=4+2*WU[a]+(pc(A[i]&63)-pc(A[i]>>6))/2-pc(A26[a]&mask);iwant+=reqI[i];}
}
bool Irole(int u,int m){if(wval(u)!=-2)return true;int d=(pc(m&63)-pc(m>>6))/2;return d>=0&&d<=imax[u];}

struct Eq{int b;vector<pair<int,int>> a;}; int pX[4096],steps2=0;
