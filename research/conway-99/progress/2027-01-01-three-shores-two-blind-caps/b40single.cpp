#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}const U DB=127ULL<<21, BB=2047ULL<<28;
U g[40],v;int h[7],ban[11],id,p,z;vector<int> ll;int t0[8][8],bm[8];const int dd[8]={21,22,23,24,25,26,27,39};long long stat[8]={},T[40][40];int M[40][40];bool show;
int re(int i,int j){return 2+12*(i==j)-int((g[i]>>j)&1)-pc(g[i]&g[j]);}
bool row(int i){for(int j=0;j<40;j++)if(re(i,j)<0)return false;return true;}
void setM(){for(int i=0;i<40;i++)for(int j=0;j<40;j++)M[i][j]=re(i,j);}
int edgeflow(int i,int j){int t=2*M[j][j]-M[i][j];for(U s=g[i];s;s&=s-1)t-=M[at(s)][j];return t;}
void init0(){U save[11];for(int t=0;t<11;t++){save[t]=g[28+t];g[28+t]&=~BB;}setM();for(int i=0;i<8;i++){bm[i]=(g[dd[i]]>>28)&2047;for(int j=0;j<8;j++)t0[i][j]=edgeflow(dd[i],dd[j]);}for(int t=0;t<11;t++)g[28+t]=save[t];}
bool upper(int done){int cnt[11][8];
 for(int b=0;b<11;b++){int edges=(g[28+b]>>28)&2047,need=pc(g[28+b]&DB)-pc(edges);
 int allow=2047&~(edges|done|ban[b]|(1<<b));for(int k=0;k<8;k++)cnt[b][k]=pc(edges&bm[k])+min(need,pc(allow&bm[k]));}
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(t0[i][j]<0){int v=t0[i][j];for(int z=bm[i];z;z&=z-1)v+=cnt[at(z)][j];if(v<0)return false;}return true;}
void add(int x,int y){g[x]|=1ULL<<y;g[y]|=1ULL<<x;}void del(int x,int y){g[x]^=1ULL<<y;g[y]^=1ULL<<x;}
void full(){for(int k=0;k<7;k++){int f=0,cp=0;U b=g[21+k]&BB;for(U s=b;s;s&=s-1)f+=pc(g[at(s)]&b);if(k<4)cp=pc(g[21+(k^1)]&b);if(f/2+cp<h[k]-(k>=4?2:0))return;}stat[2]++;setM();
 for(int i=0;i<40;i++)for(int j=0;j<40;j++){int z=edgeflow(i,j);if(z<0)return;T[i][j]=z;}stat[3]++;
 for(int i=0;i<40;i++){int d=M[i][i],s=14*d,q=12*d+2*d*d-T[i][i];for(int j=0;j<40;j++){s-=M[i][j];q-=M[i][j]*M[i][j];}
 int b2=(q-s)/2,b1=2*s-q,b0=59-b1-b2;
 if((q-s)%2||min({b2,int(b1-T[i][i]),int(b0-d+T[i][i]),int(d-T[i][i])})<0)return;}
 stat[4]++;if(show){cout<<"K "<<id<<' '<<p<<" 40";for(U a:g)cout<<' '<<a;cout<<' '<<ll.size();for(int x:ll)cout<<' '<<x;cout<<'\n';}}
void dfs(int done){stat[1]++;int depth=pc(done);
 if((depth==0||depth==3||depth==6||depth>=8)&&!upper(done))return;
 int best=-1,key=1000,opts=0,nr=0;for(int j=0;j<11;j++)if(!(done>>j&1)){int x=28+j;int r=pc(g[x]&DB)-pc(g[x]&BB);
 int av=2047&~(ban[j]|done|(1<<j)|int((g[x]&BB)>>28));for(int z=av;z;z&=z-1){int k=at(z),y=k+28;if(pc(g[y]&BB)==pc(g[y]&DB)||re(x,y)<=0)av^=1<<k;}if(r<0||pc(av)<r)return;int n=1;for(int k=1;k<=r;k++)n=n*(pc(av)-r+k)/k;if(n<key){best=j;key=n;opts=av;nr=r;}}
 if(best<0){full();return;}int x=best+28;for(int sel=opts;;sel=(sel-1)&opts){if(pc(sel)==nr){for(int t=sel;t;t&=t-1)add(x,28+at(t));bool ok=row(x);for(int t=sel;t&&ok;t&=t-1)ok=row(28+at(t));if(ok)dfs(done|(1<<best));for(int t=sel;t;t&=t-1)del(x,28+at(t));}if(!sel)break;}}
int main(int argc,char**argv){show=argc>1;while(cin>>v>>id>>p){for(int &x:h)cin>>x;for(int i=0;i<39;i++)cin>>g[i];for(int &x:ban)cin>>x;cin>>z;ll.resize(z);for(int &x:ll)cin>>x;g[39]=0;for(U t=v;t;t&=t-1)add(39,at(t));stat[0]++;
 bool ok=true;for(int i=0;i<40;i++)if(!row(i))ok=false;if(ok){init0();dfs(0);}}
 cerr<<"END";for(int i=0;i<=4;i++)cerr<<' '<<stat[i];cerr<<'\n';}

