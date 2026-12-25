#include <bits/stdc++.h>
using namespace std;static_assert(sizeof(unsigned long)>=8);using L=uint64_t;
int pc(L u){return __builtin_popcountll(u);}
struct T{int id,b,fl,k,t,ey,ev,cm;int m[22],ss[22],hr[22],nn[22],R[22][22];L one=0,two=0,go=0;int key(int a,int b,int c){return 32*k+4*a+2*b+c;}
void prep(){for(int i=0;i<22;i++){ss[i]=m[i]&511;hr[i]=pc(m[i]&504);nn[i]=pc(m[i]&7);for(int j=0;j<22;j++)R[i][j]=2-(m[i]>>j&1)-pc(m[i]&m[j]);}
 int z=0;one=two=go=0;for(int i=0;i<9;i++)for(int j=0;j<i;j++,z++){int use=pc((m[i]&m[j])>>9);int rem=2-(m[i]>>j&1)-pc(ss[i]&ss[j]);one|=L(use>=1)<<z;two|=L(use>=2)<<z;go|=L(rem==1)<<z;}
}
};
long allfull=0, alltest=0, negcert=0; int ai_,bi_,OPT,SH; struct Sol{
L M[35]{};int obs[35][35]{};int U[8],V[8],mx=-1,my=-1;long nodes=0;L rowres=0;int prohibitedX=-1,prohibitedU=-1;
bool add(int i,int j){if(obs[i][j]>=2)return false;
 for(L m=M[j];m;m&=m-1){int k=__builtin_ctzll(m);if(obs[i][k]>=2-static_cast<int>(M[i]>>k&1))return false;}
 for(L m=M[i];m;m&=m-1){int k=__builtin_ctzll(m);if(obs[j][k]>=2-static_cast<int>(M[j]>>k&1))return false;}
 for(L m=M[j];m;m&=m-1){int k=__builtin_ctzll(m);obs[i][k]++;obs[k][i]++;}
 for(L m=M[i];m;m&=m-1){int k=__builtin_ctzll(m);obs[j][k]++;obs[k][j]++;}
 M[i]|=1UL<<j;M[j]|=1UL<<i;return true;}
void undo(int i,int j){M[i]^=1UL<<j;M[j]^=1UL<<i;for(L m=M[j];m;m&=m-1){int k=__builtin_ctzll(m);obs[i][k]--;obs[k][i]--;}for(L m=M[i];m;m&=m-1){int k=__builtin_ctzll(m);obs[j][k]--;obs[k][j]--;}}
bool ok(T&a,T&b){for(int i=9;i<22;i++)for(int j=9;j<22;j++)if(pc(a.ss[i]&b.ss[j])>2)return false;return true;}
void init(const T&a,const T&b){auto idx=[](int j){return j<9?j:j+13;};
 for(int i=0;i<22;i++)M[i]=a.m[i];
 for(int i=0;i<22;i++)for(int j=0;j<22;j++)if((b.m[i]>>j)&1)M[idx(i)]|=1UL<<idx(j);
 for(int i=0;i<35;i++)for(int j=0;j<35;j++)obs[i][j]=pc(M[i]&M[j]);}
int order[36];double upper[36][36],Ldiag[36];int Wg[36][36];long full=0,p0=0,p1=0;
int gram(int i,int j){
 if(i==36&&j==36){int z=0;for(int a=9;a<17;a++)for(int b=9;b<17;b++)z+=27*(a==b)+1-9*int((M[a]>>b)&1);return z;}
 if(i==36)swap(i,j);
 if(j==36){if(i==35)return 8;if(i>=22&&i<30)return 8-9*Vinit[i-22];int e=pc(M[i]&(((1UL<<8)-1)<<9));return 27*(i>=9&&i<17)+8-9*e;}
 return 27*(i==j)+1-9*int(i==35||j==35?0:((M[i]>>j)&1));}
int Vinit[8];
int workW[36][36];
bool neg(int n){double v[36]{};v[n]=1;for(int i=n-1;i>=0;i--){double a=0;for(int j=i+1;j<=n;j++)a+=upper[i][j]*v[j];v[i]=-a/upper[i][i];}
 double m=1;for(int i=0;i<=n;i++)m=max(m,abs(v[i]));for(long long scale:{100LL,10000LL,1000000LL,100000000LL,10000000000LL}){long long c[36];for(int i=0;i<=n;i++)c[i]=llround(v[i]/m*scale);
 if(scale<=1000000){long long z=0;for(int k=0;k<=n;k++)if(c[k]){long long row=c[k]*workW[k][k];for(int l=0;l<k;l++)row+=2*c[l]*workW[k][l];z+=c[k]*row;}if(z<0){negcert++;return true;}}
 else{__int128 z=0;for(int k=0;k<=n;k++)if(c[k]){__int128 row=(__int128)c[k]*workW[k][k];for(int l=0;l<k;l++)row+=2*(__int128)c[l]*workW[k][l];z+=c[k]*row;}if(z<0){negcert++;return true;}}}cerr<<"UNCERTIFIED "<<ai_<<" "<<bi_<<" "<<n<<endl;exit(3);}
bool pushrow(int n){int v=order[n];for(int j=0;j<=n;j++){int w=order[j];double tv=(workW[n][j]=gram(v,w))+(j==n?1e-7:0.);
 for(int k=0;k<j;k++)tv-=upper[k][n]*upper[k][j];if(n==j){if(tv<=0){if(!neg(n))abort();return false;}upper[j][j]=sqrt(tv);}else upper[j][n]=tv/upper[j][j];}return true;}
bool gramstart(){int n=0;for(int i=0;i<36;i++)if(i<9||i>16)order[n++]=i;order[n++]=36;for(int i=9;i<16;i++)order[n++]=i;assert(n==36);
 copy(V,V+8,Vinit);for(int j=0;j<29;j++)if(!pushrow(j))return false;return true;}
bool can(int i,int j){if(obs[i][j]>=2)return false;for(L m=M[j];m;m&=m-1){int k=__builtin_ctzll(m);if(obs[i][k]>=2-int(M[i]>>k&1))return false;}for(L m=M[i];m;m&=m-1){int k=__builtin_ctzll(m);if(obs[j][k]>=2-int(M[j]>>k&1))return false;}return true;}
void rows(int used,int lev){nodes++;if(lev==8){full++;allfull++;cout<<"OK "<<ai_<<" "<<bi_<<" 0 0 0 0";for(auto m:M)cout<<" "<<m;cout<<'\n';return;}
 int best=999,next=-1,opts=0,cols[8]={};for(int i=0;i<8;i++)if(!(used>>i&1)){int mask=0;if(U[i])for(int j=0;j<8;j++)if(V[j]&&!(i==prohibitedX&&j==prohibitedU)&&can(i+9,j+22)){mask|=1<<j;cols[j]++;}
 int c=pc(mask);if(c<U[i])return;int score=!U[i]?1:U[i]==1?c:c*(c-1)/2;if(score<best){best=score;next=i;opts=mask;}}
 for(int j=0;j<8;j++)if(cols[j]<V[j])return;int i=next; if(lev<7)order[29+lev]=9+i;
 auto cont=[&](){if(lev==7||pushrow(29+lev))rows(used|(1<<i),lev+1);};
 if(!U[i])cont();else for(int j=0;j<8;j++)if(opts>>j&1){if(!add(9+i,22+j))continue;V[j]--;if(U[i]==1)cont();else for(int k=j+1;k<8;k++)if(opts>>k&1){if(add(9+i,22+k)){V[k]--;cont();V[k]++;undo(9+i,22+k);}}V[j]++;undo(9+i,22+j);}
}
bool yrec(int y,int occ){if(y==5){p0++;if(!gramstart())return false;p1++;rows(0,0);return false;}
 for(int j=0;j<5;j++)if(!(y==4&&j==4)&&!(occ>>j&1)&&add(17+y,30+j)){if(yrec(y+1,occ|1<<j))return true;undo(17+y,30+j);}return false;}
bool all(const T&a,const T&b){
 if(a.t!=3||a.ey!=OPT||a.ev!=OPT)return false;
 int ca=0;for(int k=0;k<3;k++){int h=3-a.hr[k];if(h< -1||h>1)return false;
 if(!a.nn[k]&&(h!=-1||(a.m[21]>>k&1)||(b.m[21]>>k&1)))return false;
 if(h==1){if(!(a.m[21]>>k&1)||!(b.m[21]>>k&1))return false;ca++;}}
 if(ca>1-OPT)return false;
 for(int i=9;i<17;i++){if(pc(a.m[i]&130567)&&!(a.m[21]>>i&1))return false;if(pc(b.m[i]&130567)&&!(b.m[21]>>i&1))return false;}
 for(int x0=-1;x0<8;x0++)if((!a.ev&&x0<0)||(a.ev&&x0>=0&&(a.cm>>x0&1)))
 for(int u0=-1;u0<8;u0++)if((!b.ev&&u0<0)||(b.ev&&u0>=0&&(b.cm>>u0&1))){
   if(OPT&&(!(a.m[21]>>(9+x0)&1)||!(b.m[21]>>(9+u0)&1)||pc(a.m[9+x0]&130567)||pc(b.m[9+u0]&130567)))continue;
   prohibitedX=x0;prohibitedU=u0;
   if(x0>=0&&!add(9+x0,34))continue;
   if(u0>=0&&!add(22+u0,21)){if(x0>=0)undo(9+x0,34);continue;}
   int su=0,sv=0;for(int i=0;i<8;i++){U[i]=a.hr[9+i]+(i==x0)-a.nn[9+i];V[i]=b.hr[9+i]+(i==u0)-b.nn[9+i];su+=U[i];sv+=V[i];}
   if(su==sv&&yrec(0,0)){mx=x0;my=u0;return true;}
   if(x0>=0)undo(9+x0,34);if(u0>=0)undo(22+u0,21);
 }return false;}
};
int main(int ac,char**av){OPT=atoi(av[5]);SH=atoi(av[6]);ifstream f(av[1]);int g=0,n;f>>g;vector<vector<array<int,9>>> autos(g);for(int i=0;i<g;i++){int j,num;f>>j>>num;autos[j].resize(num);for(auto&p:autos[j])for(int&v:p)f>>v;}
f>>n;vector<T>r(n);map<int,vector<T>>buckets;int a0=ac>2?atoi(av[2]):0,b0=ac>3?atoi(av[3]):n;int keep=ac>4?atoi(av[4]):0;
for(int i=0;i<n;i++){auto&z=r[i];f>>z.id>>z.b>>z.fl>>z.k>>z.t>>z.ey>>z.ev>>z.cm;for(int&m:z.m)f>>m;z.prep();
 for(auto&p:autos[z.k]){T u=z;int q[22];copy(p.begin(),p.end(),q);for(int j=9;j<22;j++)q[j]=j;
 for(int j=0;j<22;j++){u.m[j]=0;for(int h=0;h<22;h++)u.m[j]|=(z.m[q[j]]>>q[h]&1)<<h;}u.prep();buckets[u.key(u.t,u.ey,u.ev)].push_back(u);}}
long all=0,pass=0,pass2=0,pass3=0,totaln=0;int nc=0;for(int i=a0;i<min(b0,n);i++){auto&a=r[i];bool any=false;if(a.t!=3||a.ey!=OPT||a.ev!=OPT)continue;int shape=0;for(int j=3;j<9;j++)shape=8*shape+(a.m[j]&7);if(shape!=SH)continue;if(SH==int(0124567)){int center=-1,b4=-1,mate=-1;for(int j=0;j<3;j++)if(!a.nn[j])center=j;for(int j=3;j<9;j++)if((a.m[j]&7)==(1<<center))b4=j;for(int j=9;j<17;j++)if(a.m[j]>>center&1)mate=j;assert(center>=0&&b4>=0&&mate>=0);if(a.m[mate]>>b4&1)continue;}for(auto&b:buckets[a.key(a.t-a.ev+a.ey,a.ev,a.ey)]){all++;ai_=i;bi_=b.id;
 if((a.one & b.one & a.go)||(a.two & b.one)||(a.one & b.two))continue;pass++;
 Sol sol;if(!sol.ok(a,b))continue;pass2++;if(keep){sol.init(a,b);if(!sol.all(a,b)){totaln+=sol.nodes;continue;}totaln+=sol.nodes;pass3++;any=true;
 cout<<"OK "<<i<<" "<<a.b<<" "<<b.id<<" "<<b.b<<" "<<sol.mx<<" "<<sol.my;for(auto m:sol.M)cout<<" "<<m;cout<<endl;break;}
 }nc+=any;if((i-a0+1)%200==0)cerr<<i<<" "<<all<<" "<<pass<<" "<<pass2<<" "<<pass3<<" "<<totaln<<endl;}
cerr<<"EXACT NEGATIVE "<<negcert<<endl;cerr<<"COMPLETE "<<allfull<<endl;cerr<<"TOTAL "<<a0<<" "<<min(b0,n)<<" "<<all<<" "<<pass<<" "<<pass2<<" "<<pass3<<" "<<totaln<<endl;}
