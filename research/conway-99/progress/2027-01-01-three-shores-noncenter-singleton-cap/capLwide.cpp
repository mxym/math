#define main parent_main
#include "capL31.cpp"
#undef main
U forbid[40],kt,zm;int root,ng,bg,lim[40],low[40],cur[40],ind[8],bnd[40],eps[40],maxhidden;
struct Row{U v;int de,ei;};vector<Row> rr[7];Row chosen[8];long long steps,sup[10],tot[5],guard;vector<vector<U>> outs;
bool valid(U v,int d,int q){
 int hits=pc(v&dm);if(hits>3||(hits==3&&(v&(x|y))))return false; if(d<q||d>1)return false;
 // Every negative adjacent edge whose endpoints both miss the positive s is isolated and has its cap in Rp.
 for(U t=v&Rn;t;t&=t-1){int i=at(t);
  if(root!=28&&!(g[i]&s) && (d!=1||pc(g[i]&Rp)!=3||pc(g[i]&v&Rp)!=1))return false;}
 if(d-q>maxhidden)return false;
 for(U t=v;t;t&=t-1)if(forbid[at(t)]&v)return false;
 int twice=0;for(int i=0;i<n;i++){int a=pc(g[i]&v);if(a>2-int(v>>i&1))return false;if(v&bi(i))twice+=a;}
 return 2*pc(v)-twice<=14;
}
int dfs(int j,int left,int cost,int maxsol){
 if(++steps>guard)return -1;
 if(j==ng){for(int i=0;i<n;i++)if(cur[i]<low[i])return 0;vector<U> v;for(int k=0;k<ng;k++)v.push_back(chosen[k].v);outs.push_back(v);return outs.size()>=size_t(maxsol);}
 int a=ind[j];auto &ls=rr[a];for(int i=left;i<(int)ls.size();i++){
  Row r=ls[i];if(cost+r.ei>maxhidden*2)continue;U v=r.v;bool ok=true;
  for(U t=v;t;t&=t-1)if(cur[at(t)]>=lim[at(t)]){ok=false;break;}
  if(!ok)continue;for(int k=0;k<j;k++){U h=v&chosen[k].v;if(pc(h)>2){ok=false;break;}
   if(pc(h)==2){for(U t=h;t;t&=t-1)if(M[at(h)][at(t)]<2){ok=false;break;}}if(!ok)break;}
  if(!ok)continue;
  for(U t=v;t;t&=t-1)++cur[at(t)];
  chosen[j]=r;int s=dfs(j+1,(j+1<ng&&ind[j+1]==a)?i+1:0,cost+r.ei,maxsol);
  for(U t=v;t;t&=t-1)--cur[at(t)];if(s)return s;
 }
 return 0;
}
int check(int r,int maxsol){
 root=r;ng=(r==28?6-c:3);bg=(r==28?3+c:3);int k=0;outs.clear();steps=0;
 U av=bi(n)-1;for(int i=0;i<n;i++){if(!M[r][i])av^=bi(i);forbid[i]=0;for(int j=0;j<n;j++)if(!M[i][j])forbid[i]|=bi(j);}
 for(int i=0;i<7;i++){rr[i].clear();for(int j=0;j<M[r][i];j++)ind[k++]=i;}assert(k==ng);
 U extra=av&((dm^x^y)|bits(29,n));U shore=av&bits(0,21);
 for(int i=0;i<7;i++)for(int j=7;j<14;j++)for(int k=14;k<21;k++){
  U triple=bi(i)|bi(j)|bi(k);if(triple&~shore)continue;
  for(U a=extra;;a=(a-1)&extra){U v=triple|a|bi(r);
   int de=pc(v&Rp)-2,ei=de-pc(v&Rn);
   if(valid(v,de,pc(v&Rn)))rr[i].push_back({v,de,ei});
   if(!a)break;}
 }
 for(int i=0;i<n;i++){cur[i]=0;lim[i]=min(nn[i],M[root][i]);low[i]=max(0,M[root][i]-min(bg,nb[i]));}
 return dfs(0,0,0,maxsol);
}
int n0,zlen,pickn,remN[48],mtx[48][48],side[48],dg[48];
U rows[20],newg[20];long long jnodes,jnmax,mult[8],seen4143;bool keep,verbose;
vector<vector<U>> smalls[2];
#include "capLpsd.h"
#include "capLenergy.h"
#include "capLreflect.h"
#include "capLfullbins5.h"
void testboard(){
 ++mult[5]; int big=0;for(int z=0;z<pickn;z++)big+=(pc(rows[z]&dm)==3);if(big>1)return;int nn0=n0+pickn;U G[48];copy(g,g+n0,G);
 for(int i=0;i<pickn;i++){int h=n0+i;G[h]=rows[i]|(newg[i]<<n0);
 for(U v=rows[i];v;v&=v-1)G[at(v)]|=bi(h);}
 if(!reflectCheck(G,nn0))return;
 int MM[48][48],ts[4]={3,3,3+c,47+c},a[48][4],cols[48];
 for(int i=0;i<nn0;i++)for(int j=0;j<=i;j++){
 int m=(i==j?14:2-int(G[i]>>j&1))-pc(G[i]&G[j]);if(m<0)return;MM[i][j]=MM[j][i]=m;}
 for(int i=0;i<nn0;i++){a[i][3]=MM[i][i];for(int j=0;j<3;j++){a[i][j]=MM[i][yy[j]];a[i][3]-=a[i][j];}
 for(int p=0;p<4;p++)if(a[i][p]<0||a[i][p]>ts[p])return;
 int Y=((Yp&bi(i))!=0)-((Yn&bi(i))!=0);
 int b=pc(G[i]&Yp)+4*Y+4-pc(G[i]&Yn);if(b!=a[i][0]+a[i][1]+a[i][2])return;}
 for(int i=0;i<nn0;i++)for(int j=0;j<=i;j++){
 int l=0,u=0;for(int p=0;p<4;p++){l+=max(0,a[i][p]+a[j][p]-ts[p]);u+=min(a[i][p],a[j][p]);}
 if(MM[i][j]<l||MM[i][j]>u)return;}
 int H[48][48];
 for(int i=0;i<nn0;i++)for(int j=0;j<nn0;j++){int t=2*MM[j][j]-MM[i][j];for(U o=G[i];o;o&=o-1)t-=MM[at(o)][j];if(t<0)return;H[i][j]=t;}
 // HV entries on a hidden row obey 0 <= w_j <= 2-v_j.
 for(int i=0;i<nn0;i++){
 int w[4]={0,0,0,14*MM[i][i]};for(int j=0;j<nn0;j++)w[3]-=MM[i][j];
 for(int p=0;p<3;p++){w[p]=H[yy[p]][i];w[3]-=w[p];}
 for(int p=0;p<4;p++)if(w[p]<0||w[p]>2*ts[p]-a[i][p])return;
 for(int j=0;j<nn0;j++){
  int wl=0,wu=0;for(int p=0;p<4;p++){
   int v=ts[p],b=a[j][p],y=a[i][p],m=min(b,y),ml=max(0,b+y-v);wl+=max(0,w[p]-2*(v-b)+y-m);wu+=min(w[p],2*b-ml);}
  if(H[j][i]<wl||H[j][i]>wu)return;
 }}
 if(!psd(G,nn0))return; if(farB.rank38){farB.N=nn0;copy(G,G+nn0,farB.h);if(farB.prime(7,38)>38)return;} if(!cenergy(nn0,MM,H,a,ts)||!pool(G,nn0,MM,a))return;keep=true;seen4143++;
 if(verbose){cout<<"B "<<id<<' '<<nn0;for(int i=0;i<nn0;i++)cout<<' '<<G[i];cout<<'\n';}
}
void fill(int i){
 if(keep&&!verbose)return;
 while(i<pickn&&!dg[i])i++;
 if(i==pickn){testboard();return;}
 int d=dg[i];for(int j=i+1;j<pickn;j++)if(dg[j]&&!(newg[i]&bi(j))&&pc(rows[i]&rows[j])<=1 && !((rows[i]&x)&&(rows[j]&x))&&!((rows[i]&y)&&(rows[j]&y))){
  if(!(rows[i]&s)&&!(rows[j]&s) && (pc(rows[i]&Rp)!=3||pc(rows[j]&Rp)!=3||pc(rows[i]&rows[j]&Rp)!=1))continue;
  dg[i]--;dg[j]--;newg[i]|=bi(j);newg[j]|=bi(i);fill(i);newg[i]^=bi(j);newg[j]^=bi(i);dg[i]++;dg[j]++;
 }}
bool add(U m,int j){
 for(U a=m;a;a&=a-1)if(!remN[at(a)])return 0;
 for(int i=0;i<j;i++)if(pc(rows[i]&m)>2)return 0;
 for(U a=m;a;a&=a-1)for(U b=a;b;b&=b-1)if(!mtx[at(a)][at(b)])return 0;
 rows[j]=m;for(U a=m;a;a&=a-1){--remN[at(a)];for(U b=a;b;b&=b-1)--mtx[at(a)][at(b)];}return true;
}
void undo(U m){for(U a=m;a;a&=a-1){++remN[at(a)];for(U b=a;b;b&=b-1)++mtx[at(a)][at(b)];}}
void finish(int j,int last){
 if(++jnodes>jnmax || (keep&&!verbose))return;
 if(j==pickn){for(int i=0;i<n0;i++)if(remN[i])return;
  mult[4]++;for(int i=0;i<j;i++){dg[i]=pc(rows[i]&Rp)-2-pc(rows[i]&Rn);newg[i]=0;}
  fill(0);return;}
 int a=ind[j-6];auto &v=rr[a];int left=pickn-j;
 for(int i=0;i<n0;i++)if(remN[i]>left)return;
 for(int i=last;i<int(v.size());i++)if(add(v[i].v,j)){
  finish(j+1,(j+1<pickn&&ind[j-5]==a)?i+1:0);undo(v[i].v);
  if(jnodes>jnmax||(keep&&!verbose))return;
 }}
struct ZR{U v;int h,de,a[15],k;};vector<ZR> VData;int demand[104],remBin[3][48],target,depth,Nc,Oth;long long jj[8],deeper[5];bool live;
#include "capLpregram.h"
#include "capLprojpair.h"
vector<vector<unsigned char>> pairOK;int chosenid[21];vector<vector<long long>> allbil[2];
#include "capLbiggram.h"
bool allowed(int a){
 auto &t=VData[a];if(t.de>target)return false;
 for(int k=0;k<t.k;k++)if(!demand[t.a[k]])return false;
 for(U b=t.v;b;b&=b-1){int i=at(b);if(!remBin[t.h][i])return false;for(U o=b;o;o&=o-1)if(!mtx[i][at(o)])return false;}
 for(int i=0;i<depth;i++)if(!pairOK[a][chosenid[i]])return false;
 int forced=0;for(int i=0;i<depth;i++)if(pairOK[a][chosenid[i]]==2){if(++forced>1)return false;for(int j=0;j<depth;j++)if(pairOK[chosenid[j]][chosenid[i]]==2)return false;}
 return true;
}
void take(int a,int q){auto &t=VData[a];for(int k=0;k<t.k;k++)demand[t.a[k]]-=q;
 for(U b=t.v;b;b&=b-1){int i=at(b);remBin[t.h][i]-=q;for(U o=b;o;o&=o-1)mtx[i][at(o)]-=q;}
 target-=q*t.de;if(q==1){chosenid[depth]=a;rows[depth++]=t.v;}else depth--;}
void solve(const vector<int>& room);
void pick(const vector<int>&room,const vector<int>&vs,int st,int left){
 if(keep||jnodes>jnmax)return;
 if(!left){solve(room);return;}
 for(int i=st;i+left<=int(vs.size());i++){int a=vs[i];if(!allowed(a))continue;take(a,1);pick(room,vs,i+1,left-1);take(a,-1);if(keep||jnodes>jnmax)return;}
}
void solve(const vector<int>&room){
 if(++jnodes>jnmax||keep)return;
 if(depth==pickn){if(target||any_of(demand,demand+Nc,[](int x){return x!=0;}))return;
  mult[4]++;for(int i=0;i<pickn;i++){dg[i]=pc(rows[i]&Rp)-2-pc(rows[i]&Rn);newg[i]=0;}
  fill(0);return;}
 LargeBase base[2];for(int k=0;k<2;k++)base[k].prepare(k);
 int left[3]={3,3,6-c};for(int u=0;u<depth;u++)--left[fine[chosenid[u]].h];
 for(int i=0;i<n0;i++){
  int used[3];for(int r=0;r<3;r++)used[r]=M[i][yy[r]]-remBin[r][i];
  bool good=false;for(auto &o:opts[i]){bool ok=true;for(int r=0;r<3;r++)if(o.a[3+r]<used[r]||o.a[3+r]>used[r]+left[r])ok=false;if(ok){good=true;break;}}if(!good)return;
 }
 int cnt[104]={},ap[3][48]={};vector<int> vs;int maxsum=0;
 for(int k:room)if(allowed(k)&&base[0].allow(k)&&base[1].allow(k)){auto&t=VData[k];vs.push_back(k);maxsum+=t.de;
 for(U b=t.v;b;b&=b-1)++ap[t.h][at(b)];
 for(int i=0;i<t.k;i++)++cnt[t.a[i]];}
 if(maxsum<target||vs.size()<size_t(pickn-depth))return;
 for(int r=0;r<3;r++)for(int i=0;i<n0;i++)if(remBin[r][i]-min((r==2?3+c:3),nb[i])>ap[r][i])return;
 int best=-1;double val=1e100;
 for(int k=0;k<Nc;k++)if(demand[k]){int t=demand[k],m=cnt[k];if(m<t)return;
 double u=1;for(int j=1;j<=min(t,m-t);j++)u=u*(m+1-j)/j;if(u<val){val=u;best=k;}}
 if(best<0)return;vector<int> opts;
 for(int a:vs){auto &t=VData[a];if(find(t.a,t.a+t.k,best)!=t.a+t.k)opts.push_back(a);}
 pick(vs,opts,0,demand[best]);
}
int main(int argc,char**v){farB.rank38=argc>2&&string(v[2])=="r38";guard=0;jnmax=argc>1?atoll(v[1]):20000;verbose=argc>2&&string(v[2])=="boards";string ln;long long stats[5]={};int open=0;
 while(getline(cin,ln)){istringstream is(ln);is>>id>>n>>yy[0]>>yy[1];yy[2]=28;
 for(int i=0;i<n;i++)is>>g[i];x=bi(yy[0]);y=bi(yy[1]);c=pc(g[28]&cm);h=2-c;
 Yp=dm;Yn=le|bits(29,n);Rp=s|(le&~(g[yy[0]]|g[yy[1]]|g[28]))|bits(29,n);Rn=((dm^x)^y)|(g[28]&cm);assert(readpos()&&full());n0=n;
 maxhidden=1+epos;for(U t=Rn;t;t&=t-1)maxhidden-=nn[at(t)];target=2*maxhidden;depth=0;pickn=12-c;
 bool origBad=false; for(U a=Rn;a;a&=a-1)if(pc(g[at(a)]&Rp)>3)origBad=true;
 if(origBad||!prepold()){stats[0]++;continue;}
 VData.clear();fine.clear();Nc=n+63+3;for(int i=0;i<n;i++){demand[i]=nn[i];for(int j=i;j<n;j++)mtx[i][j]=M[i][j];}
 for(int p=0;p<3;p++){
  int r=yy[p];check(r,1);demand[n+63+p]=ng;
  for(int i=0;i<n;i++)remBin[p][i]=M[r][i];for(int i=0;i<21;i++)demand[n+p*21+i]=M[r][i];
  for(int z=0;z<7;z++)for(auto u:rr[z]){auto m=u.v;ZR t;t.v=m;t.h=p;t.de=u.ei;t.k=0;
   for(U b=m;b;b&=b-1)t.a[t.k++]=at(b);
   for(U b=m&bits(0,21);b;b&=b-1)t.a[t.k++]=n+p*21+at(b);t.a[t.k++]=n+63+p;assert(t.k<=15);FF f;if(smallrow(t,f)){VData.push_back(t);fine.push_back(f);}}
 }
 for(int k=0;k<2;k++){qr[k].resize(fine.size());for(int i=0;i<(int)fine.size();i++)projrow(smallproj[k],fine[i],qr[k][i]);}
 for(int k=0;k<2;k++){auto &P=smallproj[k];int n=fine.size();allbil[k].assign(n,vector<long long>(n));for(int i=0;i<n;i++){allbil[k][i][i]=qr[k][i].diag;for(int j=0;j<i;j++)allbil[k][i][j]=allbil[k][j][i]=P.D*P.D*P.J-dv1(P,qr[k][i],fine[j]);}}
 pairOK.assign(fine.size(),vector<unsigned char>(fine.size()));for(int i=0;i<(int)fine.size();i++)for(int j=0;j<i;j++)pairOK[i][j]=pairOK[j][i]=bothGram(i,j,fixedPortPair(i,j));
 vector<int> ord(VData.size());iota(ord.begin(),ord.end(),0);jnodes=0;keep=false;solve(ord);stats[0]++;
 if(jnodes>jnmax){stats[1]++;open++;if(!verbose)cout<<ln<<'\n';}else if(keep){stats[2]++;open++;if(!verbose)cout<<ln<<'\n';}stats[3]+=jnodes;
 if(stats[0]%1000==0)cerr<<stats[0]<<' '<<stats[1]<<' '<<stats[2]<<' '<<stats[3]<<'\n';
 }cerr<<"END ";for(int z=0;z<4;z++)cerr<<stats[z]<<' ';cerr<<" FIN "<<mult[4]<<" EXT "<<mult[5]<<" SURV "<<seen4143<<" GUARDS "<<binstage[4]<<' '<<binstage[6]<<" FULL "<<farB.good<<' '<<farB.nfull<<'\n';}

