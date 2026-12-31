#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}const U DB=127ULL<<21, BB=2047ULL<<28;
U g[41],v,w;int h[7],ban[11],id,p,z;vector<int> ll;int t0[9][9],bm[9];const int dd[9]={21,22,23,24,25,26,27,39,40};long long stat[8]={},T[41][41];int M[41][41];bool show;
struct BBProj{
 static const int k=30,b=11;
 long long T[b][b];int D;
 void prepare(){
 int P[k];double A[k][k],U[k][b],X[k][b]={},mx=1e-9;long long S[k][k],L[k][b],Y[k][b],V[k][b]={};
 for(int i=0;i<k;i++){P[i]=i;for(int j=0;j<k;j++)S[i][j]=A[i][j]=27*(i==j)+1-9*int(g[i>=28?i+11:i]>>(j>=28?j+11:j)&1);for(int j=0;j<b;j++)L[i][j]=U[i][j]=1-9*int(g[i>=28?i+11:i]>>(j+28)&1);}
 int r=0;for(;r<k;r++){int j=r;for(int i=r+1;i<k;i++)if(A[i][i]>A[j][j])j=i;if(A[j][j]<1e-7)break;
 if(j!=r){swap(P[r],P[j]);for(int i=0;i<k;i++)swap(A[r][i],A[j][i]);for(int i=0;i<k;i++)swap(A[i][r],A[i][j]);for(int i=0;i<b;i++)swap(U[r][i],U[j][i]);}
 for(int i=r+1;i<k;i++){double c=A[r][i]/A[r][r];for(int t=i;t<k;t++)A[t][i]=A[i][t]-=c*A[r][t];for(int u=0;u<b;u++)U[i][u]-=c*U[r][u];}}
 for(int i=r-1;i>=0;i--)for(int j=0;j<b;j++){double v=U[i][j];for(int q=i+1;q<r;q++)v-=A[i][q]*X[P[q]][j];X[P[i]][j]=v/A[i][i];mx=max(mx,abs(X[P[i]][j]));}
 D=max(1,int(min(16384.,3999./mx)));for(int i=0;i<k;i++)for(int j=0;j<b;j++)Y[i][j]=llround(max(-4000.,min(4000.,X[i][j]*D)));
 for(int i=0;i<k;i++)for(int j=0;j<b;j++)for(int t=0;t<k;t++)V[i][j]+=S[i][t]*Y[t][j];
 for(int i=0;i<b;i++)for(int j=0;j<b;j++){
 long long a=(1LL+27*(i==j))*D*D;for(int t=0;t<k;t++)a+=Y[t][i]*V[t][j]-D*(L[t][i]*Y[t][j]+L[t][j]*Y[t][i]);T[i][j]=a;}
 }
 bool ok(int mask){
 int tags[b],z=0;for(int j=0;j<b;j++)if(mask>>j&1)tags[z++]=j;
 long long G[b][b];double Q[b][b],ys[b]={};int ord[b];double unit=1./D/D;for(int i=0;i<z;i++){ord[i]=i;for(int j=0;j<z;j++)Q[i][j]=unit*(G[i][j]=T[tags[i]][tags[j]]-9LL*D*D*int(g[28+tags[i]]>>(28+tags[j])&1));}
 for(int r=0;r<z;r++){int p=r,w=-1;double mx=Q[r][r];
  for(int i=r;i<z;i++){if(Q[i][i]<-.000001){w=i;ys[i]=1;break;}if(Q[i][i]>mx){mx=Q[i][i];p=i;}}
  if(w<0&&mx<1e-9){for(int i=r;i<z&&w<0;i++)for(int j=r;j<i;j++)if(Q[i][i]+Q[j][j]<2*abs(Q[i][j])-.00001){w=i;ys[i]=1;ys[j]=Q[i][j]>0?-1:1;break;}if(w<0)return true;}
  if(w>=0){for(int j=r-1;j>=0;j--){double v=0;for(int t=j+1;t<z;t++)v+=ys[t]*Q[j][t];ys[j]=-v/Q[j][j];}double d=0;for(int i=0;i<z;i++)d=max(d,abs(ys[i]));for(int s=50;s<=50000;s*=10){long long q[b];for(int i=0;i<z;i++)q[ord[i]]=llround(ys[i]*s/d);__int128 e=0;for(int i=0;i<z;i++)for(int j=0;j<z;j++)e+=(__int128)q[i]*q[j]*G[i][j];if(e<0)return false;}return true;}
  if(p!=r){swap(ord[r],ord[p]);for(int i=0;i<z;i++)swap(Q[r][i],Q[p][i]);for(int i=0;i<z;i++)swap(Q[i][r],Q[i][p]);}
  for(int i=r+1;i<z;i++){double c=Q[r][i]/Q[r][r];for(int j=i;j<z;j++)Q[j][i]=Q[i][j]-=c*Q[r][j];}
 }return true;
 }
};BBProj bp;

int re(int i,int j){return 2+12*(i==j)-int((g[i]>>j)&1)-pc(g[i]&g[j]);}
bool row(int i){for(int j=0;j<41;j++)if(re(i,j)<0)return false;return true;}
void setM(){for(int i=0;i<41;i++)for(int j=0;j<41;j++)M[i][j]=re(i,j);}
int edgeflow(int i,int j){int t=2*M[j][j]-M[i][j];for(U s=g[i];s;s&=s-1)t-=M[at(s)][j];return t;}
void init0(){U save[11];for(int t=0;t<11;t++){save[t]=g[28+t];g[28+t]&=~BB;}setM();for(int i=0;i<9;i++){bm[i]=(g[dd[i]]>>28)&2047;for(int j=0;j<9;j++)t0[i][j]=edgeflow(dd[i],dd[j]);}for(int t=0;t<11;t++)g[28+t]=save[t];}
bool upper(int done){int cnt[11][9];
 for(int b=0;b<11;b++){int edges=(g[28+b]>>28)&2047,need=pc(g[28+b]&DB)-pc(edges);
 int allow=2047&~(edges|done|ban[b]|(1<<b));for(int k=0;k<9;k++)cnt[b][k]=pc(edges&bm[k])+min(need,pc(allow&bm[k]));}
 for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(t0[i][j]<0){int v=t0[i][j];for(int z=bm[i];z;z&=z-1)v+=cnt[at(z)][j];if(v<0)return false;}return true;}
void add(int x,int y){g[x]|=1ULL<<y;g[y]|=1ULL<<x;}void del(int x,int y){g[x]^=1ULL<<y;g[y]^=1ULL<<x;}
void full(){if(!bp.ok(2047))return;for(int k=0;k<7;k++){int f=0,cp=0;U b=g[21+k]&BB;for(U s=b;s;s&=s-1)f+=pc(g[at(s)]&b);if(k<4)cp=pc(g[21+(k^1)]&b);if(f/2+cp<h[k]-(k>=4?2:0))return;}stat[2]++;setM();
 for(int i=0;i<41;i++)for(int j=0;j<41;j++){int z=edgeflow(i,j);if(z<0)return;T[i][j]=z;}stat[3]++;
 for(int i=0;i<41;i++){int d=M[i][i],s=14*d,q=12*d+2*d*d-T[i][i];for(int j=0;j<41;j++){s-=M[i][j];q-=M[i][j]*M[i][j];}
 int b2=(q-s)/2,b1=2*s-q,b0=58-b1-b2;
 if((q-s)%2||min({b2,int(b1-T[i][i]),int(b0-d+T[i][i]),int(d-T[i][i])})<0)return;}
 stat[4]++;if(show){cout<<"K "<<id<<' '<<p<<" 41";for(U a:g)cout<<' '<<a;cout<<' '<<ll.size();for(int x:ll)cout<<' '<<x;cout<<'\n';}}
void dfs(int done){stat[1]++;int depth=pc(done);if(depth==0||depth==2||depth==5||depth==8){if(!bp.ok(done))return;for(int j=0;j<11;j++)if(!(done>>j&1)&&!bp.ok(done|(1<<j)))return;}
 if((depth==0||depth==3||depth==6||depth>=8)&&!upper(done))return;
 int best=-1,key=1000,opts=0,nr=0;for(int j=0;j<11;j++)if(!(done>>j&1)){int x=28+j;int r=pc(g[x]&DB)-pc(g[x]&BB);
 int av=2047&~(ban[j]|done|(1<<j)|int((g[x]&BB)>>28));for(int z=av;z;z&=z-1){int k=at(z),y=k+28;if(pc(g[y]&BB)==pc(g[y]&DB)||re(x,y)<=0)av^=1<<k;}if(r<0||pc(av)<r)return;int n=1;for(int k=1;k<=r;k++)n=n*(pc(av)-r+k)/k;if(n<key){best=j;key=n;opts=av;nr=r;}}
 if(best<0){full();return;}int x=best+28;for(int sel=opts;;sel=(sel-1)&opts){if(pc(sel)==nr){for(int t=sel;t;t&=t-1)add(x,28+at(t));bool ok=row(x);for(int t=sel;t&&ok;t&=t-1)ok=row(28+at(t));if(ok)dfs(done|(1<<best));for(int t=sel;t;t&=t-1)del(x,28+at(t));}if(!sel)break;}}
int main(int argc,char**argv){show=argc>1;while(cin>>v>>w>>id>>p){for(int &x:h)cin>>x;for(int i=0;i<39;i++)cin>>g[i];for(int &x:ban)cin>>x;cin>>z;ll.resize(z);for(int &x:ll)cin>>x;g[39]=g[40]=0;for(U t=v;t;t&=t-1)add(39,at(t));for(U t=w;t;t&=t-1)add(40,at(t));stat[0]++;
 bool ok=true;for(int i=0;i<41;i++)if(!row(i))ok=false;if(ok){init0();bp.prepare();dfs(0);}}
 cerr<<"END";for(int i=0;i<=4;i++)cerr<<' '<<stat[i];cerr<<'\n';}

