#include <bits/stdc++.h>
using namespace std;using A=array<int,5>;int M[73],G[16];int pc(int x){return __builtin_popcount(x);}
#include "h2bid.hpp"

struct Rec{int ord[24];double tr[24];int S,T,grv[12],rdiag;array<A,4> v;array<int,10>M,sg,uid;vector<vector<int>> keys;};
int idtab[65536],mult[128];vector<Rec> rooms[9];long long leaves=0,steps=0;int pdeck=0;vector<int>witness;
int K24[24][24];double I24[24][24];bool nons;
void init24(){
 double A[24][48]={};for(int i=0;i<24;i++)for(int j=0;j<24;j++){bool adj=(i<16&&j<16)?(G[i]>>j&1):(i>=16&&j<16)?(M[i-16]>>j&1):(j>=16&&i<16)?(M[j-16]>>i&1):0;
 A[i][j]=K24[i][j]=27*(i==j)+1-9*adj;A[i][24+j]=i==j;}
 nons=1;for(int i=0;i<24;i++){double p=A[i][i];if(p<1e-6){nons=false;return;}for(int j=0;j<48;j++)A[i][j]/=p;
 for(int k=0;k<24;k++)if(k!=i){double z=A[k][i];for(int j=0;j<48;j++)A[k][j]-=z*A[i][j];}}
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)I24[i][j]=A[i][24+j];
}
void prep24(Rec&r){if(!nons)return;
 for(int i=0;i<16;i++)r.ord[i]=1-2*(r.S>>i&1);for(int i=0;i<8;i++)for(int t=0;t<10;t++)if(r.M[t]==M[i])r.ord[16+i]=t<5?2:-2;
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)r.tr[i]+=I24[i][j]*r.ord[j];
}
double proj24(const Rec&a,const Rec&b){double p=0;for(int i=0;i<24;i++)p+=a.ord[i]*b.tr[i];return 63*p;}
const Rec *rr24[9];double cache24[9][9];
bool check24(const int v[9][9],int k){if(!nons)return true;double a[9][9];
 for(int i=0;i<k;i++)for(int j=0;j<k;j++)a[i][j]=4*(i==j?14:v[i][j])-cache24[i][j];
 for(int i=0;i<k;i++){if(a[i][i]<=1e-9){
   double u[33]={},mx=1;u[24+i]=1;for(int j=i-1;j>=0;j--){for(int l=j+1;l<=i;l++)u[24+j]-=a[j][l]*u[24+l]/a[j][j];}
   for(int j=0;j<24;j++)for(int l=0;l<=i;l++)u[j]-=u[24+l]*rr24[l]->tr[j];for(int j=0;j<24+i+1;j++)mx=max(mx,abs(u[j]));
   long long y[33]={};for(int j=0;j<24+i+1;j++)y[j]=llround(u[j]*1e7/mx);
   __int128 h=0;for(int p=0;p<24;p++){for(int j=0;j<24;j++)h+=(__int128)y[p]*63*K24[p][j]*y[j];for(int l=0;l<=i;l++)h+=(__int128)y[p]*126*rr24[l]->ord[p]*y[24+l];}for(int l=0;l<=i;l++)for(int j=0;j<=i;j++)h+=(__int128)y[24+l]*4*(j==l?14:v[j][l])*y[24+j];
   return h>=0;
  }
  for(int j=i+1;j<k;j++)for(int h=i+1;h<k;h++)a[j][h]-=a[j][i]*a[i][h]/a[i][i];
 }return true;
}
int gp(const Rec&a,const Rec&b){
 int val=11*(16-2*pc(a.S^b.S))+4*a.grv[10]*b.grv[10]; // 2u on 16. Exact integer 44 times projected Gram.
 for(int i=0;i<10;i++)if(a.M[i])for(int j=0;j<10;j++)if(a.M[i]==b.M[j])val+=(a.sg[i]==b.sg[j]?44:-44)/mult[a.uid[i]];return val;
}
bool support26(const Rec&a,const Rec&b,int k){return true;}
int pairbits(const Rec&a,const Rec&b){
 int L[4]={},U[4]={},bi=0,bj=0;int va[2],vb[2],na=0,nb=0;
 for(int i=0;i<10;i++){
  if(!a.M[i]){va[na++]=a.sg[i];continue;}
  for(int j=0;j<10;j++)if(a.M[i]==b.M[j]){
   int k=2*a.sg[i]+b.sg[j];U[k]++;if(mult[a.uid[i]]==1)L[k]++;
  }
 }
 for(int j=0;j<10;j++)if(!b.M[j])vb[nb++]=b.sg[j];assert(na<=2&&nb<=2);
 int H=4-pc(a.S^b.S)/2,ans=0;
 auto test=[&](int *B){
  bool ok=1;int lo=H,hi=H;
  for(int k=0;k<4;k++){int l=L[k]+B[k],u=min(1,U[k]+B[k]);if(u<l){ok=0;break;}if(k==0||k==3){lo+=l;hi+=u;}else{lo-=u;hi-=l;}}
  if(ok&&lo<=0&&0<=hi)ans|=4;
  for(int t=0;t<2;t++){
   int mn=t?-H:H,mx=mn;bool good=true;for(int k=0;k<4;k++){bool agrees=(k==0||k==3)^bool(t);
    if(!agrees&&(L[k]||B[k])){good=false;break;}if(agrees){mn+=L[k]+B[k];mx+=U[k]+B[k];}}
   if(good&&mn<=3&&3<=mx)ans|=t?2:8;
   // (16,16,40) globally impossible.
  }
 };
 int B[4]={};test(B);
 for(int i=0;i<na;i++)for(int j=0;j<nb;j++){int k=2*va[i]+vb[j];B[k]++;test(B);
  if(na==2&&nb==2&&i==0){int k1=2*va[1]+vb[1-j];B[k1]++;test(B);B[k1]--;}
  B[k]--;
 }
 if(ans){int v=gp(a,b);for(int i=1;i<=3;i++)if(ans>>i&1){int u=44*3*(i-2)-v;if(u*u>a.rdiag*b.rdiag)ans^=1<<i;}}
 return ans;
}
int origL[9][9]={{1610,875,0,875,-700,700,315,-315,0},{875,1610,0,700,-315,875,700,0,315},{0,0,1316,0,0,0,0,0,0},{875,700,0,1610,-875,315,0,-700,-315},{-700,-315,0,-875,1610,0,315,875,700},{700,875,0,315,0,1610,875,315,700},{315,700,0,0,315,875,1610,700,875},{-315,0,0,-700,875,315,700,1610,875},{0,315,0,-315,700,700,875,875,1610}}; // ind by nine H native halfs (orientation below).
const int origS[9]={11730,14802,7850,11670,29289,14682,30810,29259,30795};
vector<vector<array<int,6>>> ksig(8);
int meetmin(int i,int a,int j,int b){
 auto x=ksig[i][a],y=ksig[j][b];int cost=pc(M[i]&M[j]);
 for(auto n:x){if(mult[idtab[n]]!=1)continue;cost+=binary_search(y.begin(),y.end(),n);}
 return cost;
}
long long f7checks=0,f7dead=0;
bool fin(const int v[9][9],int k){if(k<=5)return 1;
 int t[9][9];for(int i=0;i<k;i++)for(int j=0;j<k;j++)t[i][j]=(v[i][j]+7)%7;
 int rk=0;for(int c=0;c<k;c++){int i=rk;while(i<k&&!t[i][c])i++;if(i==k)continue;
  if(i!=rk)for(int j=c;j<k;j++)swap(t[i][j],t[rk][j]);
  for(int e=rk+1;e<k;e++)if(t[e][c]){
   int u=t[rk][c],w=t[e][c];for(int j=c;j<k;j++)t[e][j]=(u*t[e][j]-w*t[rk][j]+49)%7;}
  if(++rk>5)return false;
 }return true;
}
// Projection on all 16 actual native vertices. Use negative certified principal minors only.
int gpro[9][9];
bool onepsd(const int v[9][9],int k){
 long long g[9][9];double a[9][9];for(int i=0;i<k;i++)for(int j=0;j<k;j++)a[i][j]=g[i][j]=44*(i==j?14:v[i][j])-gpro[i][j];
 for(int i=0;i<k;i++){if(a[i][i]<1e-9){double x[9]={},mx=1;x[i]=1;for(int j=i-1;j>=0;j--){for(int l=j+1;l<=i;l++)x[j]-=a[j][l]*x[l]/a[j][j];mx=max(mx,abs(x[j]));}
 long long y[9]={};for(int j=0;j<=i;j++)y[j]=llround(x[j]*1e7/mx);__int128 z=0;for(int j=0;j<=i;j++)for(int h=0;h<=i;h++)z+=(__int128)y[j]*g[j][h]*y[h];return z>=0;}
 for(int j=i+1;j<k;j++)for(int h=i+1;h<k;h++)a[j][h]-=a[j][i]*a[i][h]/a[i][i];
 }return true;
}
bool projected(int H[9],int sg[9],const int v[9][9],int k){
 if(k<3)return true;
 long long g[9][9];double a[9][9];
 for(int i=0;i<k;i++)for(int j=0;j<k;j++)a[i][j]=g[i][j]=235*(i==j?14:v[i][j])-sg[i]*sg[j]*origL[H[i]][H[j]];
 for(int i=0;i<k;i++){if(a[i][i]<1e-10){ // use actual g, integer witness only; accept indecisive singularity.
    double x[9]={},mx=1;x[i]=1;for(int j=i-1;j>=0;j--){for(int l=j+1;l<=i;l++)x[j]-=a[j][l]*x[l]/a[j][j];mx=max(mx,abs(x[j]));}
    long long y[9]={};for(int j=0;j<=i;j++)y[j]=llround(x[j]*1e8/mx);
    __int128 val=0;for(int j=0;j<=i;j++)for(int l=0;l<=i;l++)val+=(__int128)y[j]*g[j][l]*y[l];
    return val>=0;
 }
  for(int j=i+1;j<k;j++)for(int h=i+1;h<k;h++)a[j][h]-=a[j][i]*a[i][h]/a[i][i];}
 return true;
}
bool gramok(const vector<vector<int>>&d){
 int m=0,H[9],sg[9],V[9][9]={};for(int i=0;i<9;i++)if(d[i].size()==1)H[m++]=i;
 if (m<4)return 1;
 sort(H,H+m,[&](int i,int j){int a=0,b=0;for(int x=0;x<9;x++)if(d[x].size()==1){if(x!=i)a+=pc(pairbits(rooms[i][d[i][0]],rooms[x][d[x][0]]));if(x!=j)b+=pc(pairbits(rooms[j][d[j][0]],rooms[x][d[x][0]]));}return make_pair(a,i)<make_pair(b,j);});
 for(int i=0;i<m;i++){int s=rooms[H[i]][d[H[i]][0]].S;assert(s==origS[H[i]]||s==(65535^origS[H[i]]));sg[i]=s==origS[H[i]]?1:-1;}
 for(int i=0;i<m;i++)rr24[i]=&rooms[H[i]][d[H[i]][0]];
 for(int i=0;i<m;i++)for(int j=0;j<m;j++)gpro[i][j]=gp(*rr24[i],*rr24[j]);
 if(nons)for(int i=0;i<m;i++)for(int j=0;j<m;j++)cache24[i][j]=proj24(*rr24[i],*rr24[j]);
 unsigned char bm[9][9];for(int i=0;i<m;i++)for(int j=0;j<i;j++)bm[i][j]=pairbits(rooms[H[i]][d[H[i]][0]],rooms[H[j]][d[H[j]][0]]);
 auto rec=[&](auto&&self,int i,int j)->bool{if(i==m)return true;if(j==i){if(!fin(V,i+1)||!onepsd(V,i+1)||!check24(V,i+1)||!projected(H,sg,V,i+1))return false;return self(self,i+1,0);}
  for(int c=1;c<4;c++)if(bm[i][j]>>c&1){V[i][j]=V[j][i]=3*(c-2);if(self(self,i,j+1))return true;}return false;};
 f7checks++;bool ok=rec(rec,0,0);f7dead+=!ok;return ok;
}

struct Star{int m; array<int,6>K;};
vector<Star> stk[8];
using DV=vector<vector<int>>;
bool jointstar(const vector<vector<int>>&kd){
 int hh[8];iota(hh,hh+8,0);sort(hh,hh+8,[&](int a,int b){return kd[a].size()<kd[b].size();});
 int cnt[128]={},pick[8];int visits=0;
 auto rec=[&](auto&&self,int n,int cost)->bool{
 if(n==8)return true;if(++visits>60000)return true;int i=hh[n];
 for(int k:kd[i]){bool ok=true;for(int m=0;m<n;m++)if(meetmin(i,k,hh[m],pick[m])>2){ok=false;break;}if(!ok)continue;
 auto &ss=ksig[i][k];int extra=0;for(int z:ss){int u=idtab[z];extra+=cnt[u]++/mult[u];}
 pick[n]=k;if(cost+extra<=9&&self(self,n+1,cost+extra))return true;
 for(int z:ss)cnt[idtab[z]]--; }return false;};
 return rec(rec,0,0);
}
bool solve(vector<vector<int>>&dom,vector<vector<int>>&kd,vector<int>&sel,unsigned long long budget){
 steps++; if(steps>=budget)return true; // UNDECIDED
 bool change=1;
 while(change){
  change=0;
  for(int j=0;j<8;j++){auto &ds=kd[j];auto cur=ds.size();ds.erase(remove_if(ds.begin(),ds.end(),[&](int key){
    for(int jj=0;jj<8;jj++)if(jj!=j){bool hit=false;for(int kk:kd[jj])if(meetmin(j,key,jj,kk)<=2){hit=true;break;}if(!hit)return true;}
    for(int h=0;h<9;h++){bool hit=false;for(int a:dom[h]){auto&c=rooms[h][a].keys[j];if(binary_search(c.begin(),c.end(),key)){hit=true;break;}}if(!hit)return true;}return false;
  }),ds.end());if(!ds.size())return false;if(ds.size()!=cur)change=1;}
  for(int i=0;i<9;i++){auto &di=dom[i];auto cur=di.size();di.erase(remove_if(di.begin(),di.end(),[&](int a){auto&A=rooms[i][a];
    for(int j=0;j<8;j++){auto&z=A.keys[j];bool ok=false;for(int k:kd[j])if(binary_search(z.begin(),z.end(),k)){ok=true;break;}if(!ok)return true;}
    for(int h=0;h<9;h++)if(i!=h){bool ok=false;for(int b:dom[h])if(pairbits(A,rooms[h][b])){ok=true;break;}if(!ok)return true;}
    return false;
  }),di.end());if(!di.size())return false;if(di.size()!=cur)change=1;}
 }
 if(!jointstar(kd)||!gramok(dom))return false;
 int ix=-1,m=100000;
 for(int j=0;j<9;j++)if(dom[j].size()>1&&dom[j].size()<m)ix=j,m=dom[j].size();
 if(ix<0){leaves++;for(int j=0;j<9;j++)sel.push_back(dom[j][0]);return true;}
 auto ds=dom[ix];for(int v:ds){auto dd=dom,kk=kd;dd[ix]={v};if(solve(dd,kk,sel,budget))return true;}return false;
}
void run(int i){
 vector<vector<int>>ds(9),kd(8);int sum=0;
 for(int j=0;j<9;j++){ds[j].resize(rooms[j].size());iota(ds[j].begin(),ds[j].end(),0);sum+=ds[j].size();}
 for(int j=0;j<8;j++){kd[j].resize(domain[j].size());iota(kd[j].begin(),kd[j].end(),0);}
 for(int j=0;j<8;j++){ksig[j].resize(kd[j].size());for(auto [key,idx]:domain[j])ksig[j][idx]=key;}
 steps=leaves=f7checks=f7dead=0;vector<int>sel;bool res=solve(ds,kd,sel,5000);
 cout<<i<<" "<<sum<<" "<<res<<" "<<steps<<" "<<leaves<<" "<<f7checks<<" "<<f7dead;for(int s:sel)cout<<" "<<s;cout<<endl;
}
int main(){
 ifstream ff("deckinput_full.txt"); string line;getline(ff,line);getline(ff,line);int n;ff>>n; vector<array<int,72>>d(n);for(auto&row:d)for(int&x:row)ff>>x;
 int cols[8]={43,86,89,101,149,172,178,202};for(int i=0;i<8;i++)G[8+i]=cols[i];for(int i=0;i<8;i++)for(int j=8;j<16;j++)G[i]|=(G[j]>>i&1)<<j;
 int prev=-1,i,h,s,t;while(cin>>i>>h>>s>>t){
  if(i!=prev){if(prev!=-1)run(prev);for(auto&a:rooms)a.clear();copy(d[i].begin(),d[i].end(),M);init24();h2init();initkeys();prev=i;fill(mult,mult+128,0);for(int k=0;k<72;k++)idtab[M[k]]=k; for(int k=0;k<72;k++)mult[idtab[M[k]]]++;}
  Rec a={};a.S=s;a.T=t;for(int k=0;k<10;k++){int v;cin>>v;a.M[k]=a.v[k/5][k%5]=v;a.sg[k]=k/5;a.uid[k]=idtab[v];}
  multi=1;half=h;memset(flags,0,sizeof(flags));
  if(!h2good(s,t,a.v))continue;a.keys.resize(8);for(int j=0;j<8;j++)for(int k=0;k<(int)domain[j].size();k++)if(flags[j][k])a.keys[j].push_back(k);
  for(int t=0;t<10;t++)if(!a.M[t])a.grv[10]+=t<5?1:-1;a.rdiag=44*14-gp(a,a);assert(a.rdiag>=0);prep24(a);rooms[h].push_back(a);
 }
 if(prev!=-1)run(prev);
}

