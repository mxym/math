#include <bits/stdc++.h>
using namespace std;using A=array<int,5>;int M[73],G[16];int pc(int x){return __builtin_popcount(x);}
#include "h2bid.hpp"

struct Rec{int id,all[90],ord[24];double tr[24];int S,T,grv[12],rdiag;array<A,4> v;array<int,10>M,sg,uid;vector<vector<int>> keys;};
int omit=-1,budget8=200,active=0,sec=0; map<pair<int,int>,vector<vector<int>>> rootsZ; int fixedZ[9][8]={};bool fixZ=false;int idtab[65536],mult[128];vector<Rec> rooms[9];long long leaves=0,steps=0;int pdeck=0;vector<int>witness;
int K24[24][24];double I24[24][24];bool nons;
void init24(){
 double A[24][48]={};for(int i=0;i<24;i++)for(int j=0;j<24;j++){bool adj=(i<16&&j<16)?(G[i]>>j&1):(i>=16&&j<16)?(M[i-16]>>j&1):(j>=16&&i<16)?(M[j-16]>>i&1):0;
 A[i][j]=K24[i][j]=27*(i==j)+1-9*adj;A[i][24+j]=i==j;}
 nons=1;for(int i=0;i<24;i++){double p=A[i][i];if(p<1e-6){nons=false;return;}for(int j=0;j<48;j++)A[i][j]/=p;
 for(int k=0;k<24;k++)if(k!=i){double z=A[k][i];for(int j=0;j<48;j++)A[k][j]-=z*A[i][j];}}
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)I24[i][j]=A[i][24+j];
}
void prep24(Rec&r){
 for(int i=0;i<16;i++)r.ord[i]=1-2*(r.S>>i&1);for(int i=0;i<8;i++)for(int t=0;t<10;t++)if(r.M[t]==M[i])r.ord[16+i]=t<5?2:-2;
 if(!nons)return;for(int i=0;i<24;i++)for(int j=0;j<24;j++)r.tr[i]+=I24[i][j]*r.ord[j];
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
int pairraw(const Rec&a,const Rec&b){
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
vector<unsigned char> memo;int numrec=0;
int pairbits(const Rec&a,const Rec&b){int i=min(a.id,b.id),j=max(a.id,b.id);auto &t=memo[(size_t)i*numrec+j];if(t==255)t=4&pairraw(a,b);return t;}
int origL[9][9]={{1610,875,0,875,-700,700,315,-315,0},{875,1610,0,700,-315,875,700,0,315},{0,0,1316,0,0,0,0,0,0},{875,700,0,1610,-875,315,0,-700,-315},{-700,-315,0,-875,1610,0,315,875,700},{700,875,0,315,0,1610,875,315,700},{315,700,0,0,315,875,1610,700,875},{-315,0,0,-700,875,315,700,1610,875},{0,315,0,-315,700,700,875,875,1610}}; // ind by nine H native halfs (orientation below).
const int origS[9]={11730,14802,7850,11670,29289,14682,30810,29259,30795};
vector<vector<array<int,6>>> ksig(8);
int meetmin(int i,int a,int j,int b){
 auto x=ksig[i][a],y=ksig[j][b];int cost=pc(M[i]&M[j]);
 for(auto n:x){if(mult[idtab[n]]!=1)continue;cost+=binary_search(y.begin(),y.end(),n);}
 return cost;
}
long long f7checks=0,f7dead=0;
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
int fsite(int i){return i<8?1:i<16?-1:0;}
int atp=0;
struct OpVar{int a,b;bool blind;};
struct JoinPair{vector<OpVar> vars;vector<int> opt[5];}; JoinPair gjoin[9][9];
JoinPair core_join(const Rec&a,const Rec&b,int i,int j){JoinPair out;int cells[4]={};vector<int> cv;
 for(int x=0;x<10;x++)for(int y=0;y<10;y++)if(a.M[x]==b.M[y]){int c=2*a.sg[x]+b.sg[y];if(a.M[x]&&mult[a.uid[x]]==1)cells[c]++;
 else{cv.push_back(c);out.vars.push_back({10*i+x,10*j+y,!a.M[x]});}}
 int t=cv.size();assert(t<=14);int H=4-pc(a.S^b.S)/2;
 for(int f=0;f<(1<<t);f++){int co[4];copy(cells,cells+4,co);int ur=0,us=0;bool ok=1;for(int h=0;h<t;h++)if(f>>h&1){co[cv[h]]++;auto&w=out.vars[h];if(w.blind){int x=w.a%10,y=w.b%10;if((ur>>x&1)||(us>>y&1)){ok=false;break;}ur|=1<<x;us|=1<<y;}}if(!ok)continue;
 int v=H+co[0]+co[3]-co[1]-co[2];
 if(!v&&*max_element(co,co+4)<=1)out.opt[2].push_back(f);
 if(v==3&&!(co[1]+co[2]))out.opt[3].push_back(f);
 if(v==-3&&!(co[0]+co[3]))out.opt[1].push_back(f);
 }return out;
}
struct JoinState{signed char par[90],flip[90];int eq[18],neq[18];
 JoinState(){iota(par,par+90,0);fill(flip,flip+90,0);fill(neq,neq+18,0);for(int i=0;i<18;i++)eq[i]=1<<i;}
 int root(int i,int &p){while(par[i]!=i){p^=flip[i];i=par[i];}return i;}
 bool add(const OpVar&e,bool same){if(!e.blind){int v=!same,r=root(e.a,v),s=root(e.b,v);if(r==s)return !v;par[r]=s;flip[r]=v;return true;}
 int i=2*(e.a/10)+(e.a%10>=5),j=2*(e.b/10)+(e.b%10>=5); if(same){
 if(neq[i]&eq[j])return false;int un=eq[i]|eq[j],ban=neq[i]|neq[j];for(int m=un;m;m&=m-1){int b=__builtin_ctz(m);eq[b]=un;neq[b]=ban;}
 }else{if(eq[i]&eq[j])return false;int g1=eq[i],g2=eq[j];for(int m=g1;m;m&=m-1)neq[__builtin_ctz(m)]|=g2;for(int m=g2;m;m&=m-1)neq[__builtin_ctz(m)]|=g1;}return true;}
};
const vector<vector<int>>* current_kd=nullptr;long long cschecks=0,csfails=0;
bool cardok(const Rec&r,int pos,int c,int d){int mm=M[pos],aa=pc(mm&r.T&255),bb=pc(mm&r.S&65280),ss=r.all[0];ss=0;
 for(int y=0;y<10;y++)if(r.M[y]==mm)ss=y<5?1:-1;
 int A=aa+c,B=bb+d,A1=2-aa+d,B1=2-bb+c;
 if(A-B!=-4*ss||A1-B1!=4*ss)return 0;
 if(ss==0)return A<=3&&A1<=3;
 return ss>0?(A==0&&B==4&&A1==4&&B1==0):(A==4&&B==0&&A1==0&&B1==4);
}
#include "physical5b.inc"
#include "whole83.inc"
#include "fivetar.inc"
bool sameh2(int m,JoinState &S){if(m<3||!current_kd)return true;cschecks++;
 int bl[9][2],nc=0;map<int,int>seen;
 for(int i=0;i<m;i++)for(int s=0;s<2;s++){bl[i][s]=-1;for(int y=s*5;y<s*5+5;y++)if(!rr24[i]->M[y]){int e=S.eq[2*i+s];
 if(!seen.count(e)){int a=nc++;seen[e]=a;}bl[i][s]=seen[e];}}
 if(nc>11)return true; // unused in nine distinct halfs, also safe relaxation
 using BV=bitset<2048>;int N=1<<nc;BV admiss;for(int b=0;b<N;b++){int c=pc(b);if(c<=4&&4-c<=11-nc)admiss.set(b);}
 array<int,8>ords; iota(ords.begin(),ords.end(),0);sort(ords.begin(),ords.end(),[&](int i,int j){return (*current_kd)[i].size()<(*current_kd)[j].size();});
 for(int t:ords){if((*current_kd)[t].size()>64)continue; // skip too-wide states, conservative.
  // Precompute nine-by-4-by-4 private blind selections, union corresponding B masks.
  BV bm[9][3][3];for(int i=0;i<m;i++)for(int b=0;b<N;b++)if(admiss[b]){int x=bl[i][0]<0?0:(b>>bl[i][0])&1,y=bl[i][1]<0?0:(b>>bl[i][1])&1;bm[i][x][y].set(b);}
  bool pass=false;
  for(int key:(*current_kd)[t]){
   int add[6][2][2]={},var[6]={};auto &ks=ksig[t][key];bool free=false;
   for(int k=0;k<6;k++){int tag=ks[k];int r0=-1,f0=-1;
    for(int i=0;i<m;i++)for(int z=0;z<10;z++)if(rr24[i]->M[z]==tag){
     int b=0,rr=S.root(10*i+z,b);if(r0==-1)r0=rr,f0=b;
     if(mult[idtab[tag]]==2&&rr!=r0){free=true;break;}
     int si=int(z>=5);if(mult[idtab[tag]]==1){add[k][0][si]|=1<<i;}else{var[k]=1;add[k][b^f0][si]|=1<<i;}
    }
   }
   if(free){pass=true;break;}
   auto rec=[&](auto&&self,int k,int C[],int D[])->bool{if(k==6){
    BV ans=admiss;for(int i=0;i<m&&ans.any();i++){BV ok;for(int x=0;x<=1;x++)for(int y=0;y<=1;y++)if(cardok(*rr24[i],t,C[i]+x,D[i]+y))ok|=bm[i][x][y];ans&=ok;}
    return ans.any();}
    for(int op=0;op<=var[k];op++){int p=add[k][op][0],q=add[k][op][1];
     for(int a=p;a;a&=a-1)C[__builtin_ctz(a)]++;for(int a=q;a;a&=a-1)D[__builtin_ctz(a)]++;
     if(self(self,k+1,C,D))return true;
     for(int a=p;a;a&=a-1)C[__builtin_ctz(a)]--;for(int a=q;a;a&=a-1)D[__builtin_ctz(a)]--;
    }return false;};int C[9]={},D[9]={};if(rec(rec,0,C,D)){pass=true;break;}
  }if(!pass){csfails++;return false;}
 }return true;
}

bool checkjoin(const int V[9][9],int m){
 struct Bn{const JoinPair*g;const vector<int>*o;};vector<Bn>s;JoinState base;
 for(int i=0;i<m;i++){base.neq[2*i]=1<<(2*i+1);base.neq[2*i+1]=1<<(2*i);for(int j=0;j<i;j++){const auto& a=gjoin[i][j];const auto&op=a.opt[2+V[i][j]/3];
 if(op.empty())return false;if(!a.vars.empty())s.push_back({&a,&op});}}
 sort(s.begin(),s.end(),[](const Bn&a,const Bn&b){return a.o->size()<b.o->size();});
 int tries=0;auto rec=[&](auto&&self,int at,const JoinState&ct)->bool{
 if(++tries>5000)return true;if(at==(int)s.size()){JoinState z=ct;return (m==5?fullstars5(m,z):sameh2(m,z));}auto &t=s[at];for(int mask:*t.o){JoinState cp=ct;bool ok=1;for(int h=0;h<t.g->vars.size();h++)if(!cp.add(t.g->vars[h],(mask>>h)&1)){ok=false;break;}if(ok&&self(self,at+1,cp))return true;}return false;};return rec(rec,0,base);
}

bool gramok(const vector<vector<int>>&d){
 int m=0,H[9],sg[9],V[9][9]={};for(int i=0;i<9;i++)if((active>>i&1)&&d[i].size()==1)H[m++]=i;
 if (m<4)return 1;
 sort(H,H+m,[&](int i,int j){int a=0,b=0;for(int x=0;x<9;x++)if((active>>x&1)&&d[x].size()==1){if(x!=i)a+=pc(pairbits(rooms[i][d[i][0]],rooms[x][d[x][0]]));if(x!=j)b+=pc(pairbits(rooms[j][d[j][0]],rooms[x][d[x][0]]));}return make_pair(a,i)<make_pair(b,j);});
 for(int i=0;i<m;i++){int s=rooms[H[i]][d[H[i]][0]].S;assert(s==origS[H[i]]||s==(65535^origS[H[i]]));sg[i]=s==origS[H[i]]?1:-1;}
 for(int i=0;i<m;i++)rr24[i]=&rooms[H[i]][d[H[i]][0]];
 for(int i=0;i<m;i++)for(int j=0;j<m;j++)gpro[i][j]=gp(*rr24[i],*rr24[j]);
 if(nons)for(int i=0;i<m;i++)for(int j=0;j<m;j++)cache24[i][j]=proj24(*rr24[i],*rr24[j]);
 for(int i=0;i<m;i++)for(int j=0;j<i;j++)gjoin[i][j]=core_join(*rr24[i],*rr24[j],i,j);
 unsigned char bm[9][9];for(int i=0;i<m;i++)for(int j=0;j<i;j++)bm[i][j]=pairbits(rooms[H[i]][d[H[i]][0]],rooms[H[j]][d[H[j]][0]]);
 auto rec=[&](auto&&self,int i,int j)->bool{if(i==m)return checkjoin(V,m);if(j==i){if(!onepsd(V,i+1)||!check24(V,i+1)||!projected(H,sg,V,i+1))return false;return self(self,i+1,0);}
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
    for(int h=0;h<9;h++)if(active>>h&1){bool hit=false;for(int a:dom[h]){auto&c=rooms[h][a].keys[j];if(binary_search(c.begin(),c.end(),key)){hit=true;break;}}if(!hit)return true;}return false;
  }),ds.end());if(!ds.size())return false;if(ds.size()!=cur)change=1;}
  for(int i=0;i<9;i++)if(active>>i&1){auto &di=dom[i];auto cur=di.size();di.erase(remove_if(di.begin(),di.end(),[&](int a){auto&A=rooms[i][a];
    for(int j=0;j<8;j++){auto&z=A.keys[j];bool ok=false;for(int k:kd[j])if(binary_search(z.begin(),z.end(),k)){ok=true;break;}if(!ok)return true;}
    for(int h=0;h<9;h++)if(i!=h&&(active>>h&1)){bool ok=false;for(int b:dom[h])if(pairbits(A,rooms[h][b])){ok=true;break;}if(!ok)return true;}
    return false;
  }),di.end());if(!di.size())return false;if(di.size()!=cur)change=1;}
 }
 current_kd=&kd;
 if(!jointstar(kd)||!gramok(dom))return false;
 int ns=0;for(auto&a:dom)ns+=a.size()==1;
 if(ns>=3&&ns<8){for(int q=0;q<9;q++)if(dom[q].size()>1){vector<int>keep,cpy=dom[q];for(int zz:cpy){dom[q]={zz};if(gramok(dom))keep.push_back(zz);}dom[q]=keep;if(keep.empty())return false;}}
 
 int ix=-1,m=100000;
 for(int j=0;j<9;j++)if(dom[j].size()>1&&dom[j].size()<m)ix=j,m=dom[j].size();
 if(ix<0){leaves++;for(int j=0;j<9;j++)sel.push_back(!(active>>j&1)?-1:dom[j][0]);return true;}
 auto ds=dom[ix];for(int v:ds){auto dd=dom,kk=kd;dd[ix]={v};if(solve(dd,kk,sel,budget))return true;}return false;
}
void runone(int i,int zcase){loadcols(i);loadtar5(i);
 vector<vector<int>>ds(9),kd(8);int sum=0;
 for(int j=0;j<9;j++){ds[j].resize(!(active>>j&1)?0:rooms[j].size());iota(ds[j].begin(),ds[j].end(),0);if(fixZ)ds[j].erase(remove_if(ds[j].begin(),ds[j].end(),[&](int a){for(int t=0;t<8;t++)if(rooms[j][a].ord[16+t]!=2*fixedZ[j][t])return true;return false;}),ds[j].end());sum+=ds[j].size();}
 for(int j=0;j<8;j++){kd[j].resize(domain[j].size());iota(kd[j].begin(),kd[j].end(),0);}
 for(int j=0;j<8;j++){ksig[j].resize(kd[j].size());for(auto [key,idx]:domain[j])ksig[j][idx]=key;}
 numrec=0;for(auto&vs:rooms)for(auto&r:vs)r.id=numrec++;
 memo.assign((size_t)numrec*numrec,255);
 steps=leaves=f7checks=f7dead=0;vector<int>sel;bool res=solve(ds,kd,sel,budget8);
 cout<<i<<" "<<zcase<<" "<<sum<<" "<<res<<" "<<steps<<" "<<leaves<<" "<<f7checks<<" "<<f7dead;for(int s:sel)cout<<" "<<s;cout<<endl;
}
int hh5[2][5]={{2,3,1,7,6},{2,0,5,4,8}};
void run(int ix){if(!fixZ){runone(ix,-1);return;}for(auto &[index,vec]:rootsZ){if(index.first!=ix)continue;for(int t=0;t<8;t++)for(int j=0;j<5;j++)fixedZ[hh5[sec][j]][t]=vec[t][j];runone(ix,index.second);}}
int main(int argc,char**argv){sec=atoi(argv[1]);budget8=atoi(argv[2]);for(int hh:hh5[sec])active|=1<<hh;
 if(argc>3){fixZ=1;ifstream f(argv[3]);int d,z;while(f>>d>>z){vector<vector<int>>v(8,vector<int>(5));for(auto&r:v)for(int&x:r)f>>x;rootsZ[{d,z}]=v;}}
 ifstream ff("deckinput_full.txt"); string line;getline(ff,line);getline(ff,line);int n;ff>>n; vector<array<int,72>>d(n);for(auto&row:d)for(int&x:row)ff>>x;
 int cols[8]={43,86,89,101,149,172,178,202};for(int i=0;i<8;i++)G[8+i]=cols[i];for(int i=0;i<8;i++)for(int j=8;j<16;j++)G[i]|=(G[j]>>i&1)<<j;
 int prev=-1,i,h,s,t;while(cin>>i>>h>>s>>t){
  if(i!=prev){if(prev!=-1)run(prev);for(auto&a:rooms)a.clear();copy(d[i].begin(),d[i].end(),M);init24();h2init();initkeys();prev=i;fill(mult,mult+128,0);for(int k=0;k<72;k++)idtab[M[k]]=k; for(int k=0;k<72;k++)mult[idtab[M[k]]]++;}
  Rec a={};a.S=s;a.T=t;for(int k=0;k<10;k++){int v;cin>>v;a.M[k]=a.v[k/5][k%5]=v;a.sg[k]=k/5;a.uid[k]=idtab[v];}
  multi=1;half=h;memset(flags,0,sizeof(flags));
  if(!h2good(s,t,a.v))continue;a.keys.resize(8);for(int j=0;j<8;j++)for(int k=0;k<(int)domain[j].size();k++)if(flags[j][k])a.keys[j].push_back(k);
  for(int t=0;t<10;t++)if(!a.M[t])a.grv[10]+=t<5?1:-1;a.rdiag=44*14-gp(a,a);assert(a.rdiag>=0);prep24(a);atp=16;for(int p=0;p<16;p++)a.all[p]=1-2*(a.S>>p&1);for(int k=0;k<72;k++)if(mult[idtab[M[k]]]==1){int z=0;for(int j=0;j<10;j++)if(a.M[j]==M[k])z=j<5?2:-2;a.all[atp++]=z;}rooms[h].push_back(a);
 }
 if(prev!=-1)run(prev);
}

