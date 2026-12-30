#include<bits/stdc++.h>
using namespace std;
using V=vector<int>;int pc(int m){return __builtin_popcount((unsigned)m);}int cv(int n){return n*(n-1)/2;}
int A[11],g[11],P[11],n; unsigned long long cnt,kept,full,Y3,Hg,iter;using E8=array<int,8>;
using BB=array<int,11>;bool stop=0;ofstream out;
bool feasible(int j,int a){for(int i=0;i<j;i++){int c=pc(P[i]&a);if(c>2-(A[j]>>i&1)-pc(A[j]&A[i]))return false;}return true;}
int T[8][11],YY[11][11],capX[8][8],X[8],aa[8];
bool vertex(int I,int J){
 int d=pc(I),q=10-3*d;for(int b=0;b<11;b++)if(J>>b&1){q-=g[b];for(int c=0;c<b;c++)if((J>>c&1)&&!YY[b][c])return false;}
 if(q<0)return false;for(int i=0;i<8;i++){if(pc(J&X[i])>2-(I>>i&1))return false;
 if(I>>i&1){if(aa[i]<d-1)return false;for(int j=0;j<i;j++)if((I>>j&1)&&!capX[i][j])return false;}}
 for(int b=0;b<11;b++)if(pc(I&P[b])+pc(J&A[b])>2-(J>>b&1))return false;
 for(int i=0;i<8;i++)if(I>>i&1)for(int b=0;b<11;b++)if((J>>b&1)&&!T[i][b])return false;return true;
}
vector<vector<pair<int,int>>> bvi;
struct Hi {int I,J;};
using ULL=unsigned long long;int nativeA[16],fac[8][8],fhits[16],byv[8],physM[16][16];
vector<array<int,8>> decks;unordered_map<ULL, vector<int>> spaces;unordered_map<ULL, vector<array<unsigned short,8>>> lifts;
void setupf(){ifstream f("blinddecks.dat");for(int&i:nativeA)f>>i;array<int,8>v{};while(f>>v[0]){for(int k=1;k<8;k++)f>>v[k];decks.push_back(v);}assert(decks.size()==243);}
vector<array<unsigned short,8>>&allLift(ULL key){
 auto it=lifts.find(key);if(it!=lifts.end())return it->second;auto&cc=lifts[key];set<array<unsigned short,8>>found;
 for(auto &h:decks){array<unsigned short,8>p;auto go=[&](auto&&self,int k,int used)->void{
 if(k==8){found.insert(p);return;}for(int u=0;u<8;u++)if(!(used>>u&1)){
 bool ok=true;for(int i=0;i<k;i++)if(pc(h[u]&p[i])!=fac[k][i]){ok=0;break;}
 if(ok){p[k]=h[u];self(self,k+1,used|1<<u);}}};go(go,0,0);}
 cc.assign(found.begin(),found.end());return cc;}
bool pinboard(const vector<Hi>&hi,const array<unsigned short,8>&h){
 int ex[16][8],eb[16][11];for(int k=0;k<16;k++){int m=0;for(int i=0;i<8;i++)if(h[i]>>k&1)m|=1<<i;fhits[k]=m;if(pc(m)!=2)abort();
 for(int i=0;i<8;i++)ex[k][i]=2-(m>>i&1)-pc(nativeA[k]&h[i]);
 for(int b=0;b<11;b++)eb[k][b]=2-pc(P[b]&m);
 }
 for(int s=0;s<8;s++)for(int z=8;z<16;z++)physM[s][z]=2-(nativeA[s]>>z&1)-pc(fhits[s]&fhits[z]);
 vector<pair<int,V>>opts;for(int id=0;id<(int)hi.size();id++){
 auto y=hi[id];int v=10-3*pc(y.I);for(int b=0;b<11;b++)if(y.J>>b&1)v-=g[b];
 V ls;for(int s=0;s<8;s++)for(int e=8;e<16;e++){if(physM[s][e]<=0)continue;int w=1<<s|1<<e;bool ok=1;for(int i=0;i<8;i++){
 int fee=2-(y.I>>i&1)-pc(X[i]&y.J)-pc(h[i]&w);
 if(fee<0||fee>v||((y.I>>i&1)&&(ex[s][i]<1||ex[e][i]<1)))ok=false;}
 for(int k=0;k<16;k++)if(pc(y.I&fhits[k])+pc(nativeA[k]&w)>2-(w>>k&1))ok=false;
 for(int b=0;b<11;b++)if((y.J>>b&1)&&(eb[s][b]<1||eb[e][b]<1))ok=false;if(ok)ls.push_back(w);
 }if(ls.empty())return false;opts.push_back({id,ls});}
 sort(opts.begin(),opts.end(),[](const auto&a,const auto&b){return a.second.size()<b.second.size();});V chosen;
 auto go=[&](auto&&self,int i)->bool{
 if(i==(int)hi.size())return true;auto y=hi[opts[i].first];
 for(int w:opts[i].second){int s=__builtin_ctz(w),e=31-__builtin_clz(w);bool ok=1;if(!physM[s][e])continue;
 for(int j=0;j<i;j++){auto v=hi[opts[j].first];if(pc(w&chosen[j])+pc(y.I&v.I)+pc(y.J&v.J)>2){ok=false;break;}}
 if(!ok)continue;
 for(int k:{s,e}){for(int x=0;x<8;x++)if((y.I>>x&1)&&ex[k][x]<1)ok=0;
 for(int b=0;b<11;b++)if((y.J>>b&1)&&eb[k][b]<1)ok=0;}if(!ok)continue;
 auto mv=[&](int d){physM[s][e]+=d;for(int k:{s,e}){for(int x=0;x<8;x++)if(y.I>>x&1)ex[k][x]+=d;for(int b=0;b<11;b++)if(y.J>>b&1)eb[k][b]+=d;}};
 mv(-1);chosen.push_back(w);if(self(self,i+1))return true;chosen.pop_back();mv(1);
 }return false;};return go(go,0);}

bool ybud(const vector<Hi>&H,int D[8][11],int E[11][11],int *dy){
 int yd[11];for(int b=0;b<11;b++){int u=12-2*g[b]-dy[b];for(int c=0;c<11;c++)if(c!=b)u-=E[b][c];yd[b]=u;if(u<0)return false;}
 // Respect high-high adjacency choices abstractly, as well as individual d=1 and d=0 Y-neighbors.
 int hN=H.size();vector<int>w(hN);vector<array<int,11>>r(hN);vector<pair<int,int>>al;
 for(int j=0;j<hN;j++){auto h=H[j];w[j]=10-3*pc(h.I);for(int b=0;b<11;b++){if(h.J>>b&1)w[j]-=g[b];r[j][b]=2-(h.J>>b&1)-pc(P[b]&h.I)-pc(A[b]&h.J);}
 for(int i=0;i<j;i++)if(pc(H[i].I&h.I)+pc(H[i].J&h.J)<=1)al.push_back({i,j});}
 auto verify=[&]()->bool{
 for(int j=0;j<hN;j++){auto h=H[j];if(w[j]<0)return false;int n=0,lo=0,hi=0;for(int b=0;b<11;b++){int t=r[j][b];if(t<0)return false;n+=t;lo+=max(0,t-yd[b]);hi+=t;}
 if(lo>2*w[j]||hi<2*w[j])return false;
 // exactly w residual d1 neighbors, with pairs chosen among the remaining B-pairs; their X pin must be compatible with h.
 vector<pair<int,int>>choices;
 for(int s=0;s<11;s++)for(int t=0;t<s;t++)if(E[s][t]&&r[j][s]&&r[j][t]){
 int bm=1<<s|1<<t;int d=pc(bm&h.J);if(d>1)continue;int cap=0;
 for(int i=0;i<8;i++)if(D[i][s]&&D[i][t]&&pc(bm&X[i])<=1&&d+(h.I>>i&1)<=1)cap++;if(cap)choices.push_back({bm,min(cap,E[s][t])});}
 auto sub=[&](auto&&self,int k,int nw)->bool{
 if(!nw){for(int b=0;b<11;b++)if(r[j][b]>yd[b])return false;return true;}
 for(int l=k;l<(int)choices.size();l++){auto [m,cap]=choices[l];int s=__builtin_ctz(m),t=31-__builtin_clz(m);if(!cap||!r[j][s]||!r[j][t])continue;
 r[j][s]--;r[j][t]--;choices[l].second--;bool ok=self(self,l,nw-1);choices[l].second++;r[j][s]++;r[j][t]++;if(ok)return true;}return false;};
 if(!sub(sub,0,w[j]))return false;
 }
 return true;};
 auto aa=[&](auto&&self,int i)->bool{
 if(i==(int)al.size())return verify();auto [s,t]=al[i];if(self(self,i+1))return true;
 if(w[s]<pc(H[t].I)||w[t]<pc(H[s].I))return false;
 for(int b=0;b<11;b++)if((H[t].J>>b&1)&&!r[s][b]||(H[s].J>>b&1)&&!r[t][b])return false;
 w[s]-=pc(H[t].I);w[t]-=pc(H[s].I);
 for(int b=0;b<11;b++){r[s][b]-=H[t].J>>b&1;r[t][b]-=H[s].J>>b&1;}
 bool ok=self(self,i+1);
 for(int b=0;b<11;b++){r[s][b]+=H[t].J>>b&1;r[t][b]+=H[s].J>>b&1;}w[s]+=pc(H[t].I);w[t]+=pc(H[s].I);return ok;
 };return aa(aa,0);
}


bool chargeLow(vector<Hi>&H){
 // BB residual pair multiplicity must all be supplied by d=1 stations.
 int D[8][11],E[11][11],degY[11]={},usedX[8]={};memcpy(D,T,sizeof D);memcpy(E,YY,sizeof E);
 for(auto h:H){
  for(int b=0;b<11;b++)if(h.J>>b&1){degY[b]++;for(int c=0;c<b;c++)if(h.J>>c&1){if(--E[b][c]<0)return false;E[c][b]--;}}
  for(int i=0;i<8;i++)if(h.I>>i&1){usedX[i]++;for(int b=0;b<11;b++)if((h.J>>b&1)&&--D[i][b]<0)return false;}
 }
 int CT=0;for(int b=0;b<11;b++){int deg=0,w=0;for(int c=0;c<11;c++)if(c!=b)deg+=E[b][c];if(deg+degY[b]>12-2*g[b])return false;
 // Every pair of high Ys has at most two joint neighbors, including X and B; if they have >=2, they are nonadjacent.
 for(auto h:H){int need=pc(P[b]&h.I)+pc(A[b]&h.J),adj=(h.J>>b&1);if(need>2-adj)return false;}
 }
 for(int i=0;i<8;i++){int cnt=0;for(int b=0;b<11;b++)cnt+=D[i][b];if(cnt!=2*(6-usedX[i]))return false;}
 return ybud(H,D,E,degY);

}
int current;set<array<unsigned short,8>>shown;ofstream exportH;vector<array<int,16>>aut;
array<unsigned short,8>normh(array<unsigned short,8> h){auto best=h;for(auto&p:aut){array<unsigned short,8>q{};for(int i=0;i<8;i++)for(int z=h[i];z;z&=z-1)q[i]|=1<<p[__builtin_ctz(z)];best=min(best,q);}return best;}
bool highI(int t){
 vector<int>II;vector<V> J(256);int rq=accumulate(aa,aa+8,0);int L2=rq/2-3*t;
 for(int I=1;I<256;I++){
 int d=pc(I);if(d!=2&&(d!=3||!t))continue;bool ok=true;for(int i=0;i<8;i++)if((I>>i&1)&&aa[i]<d-1)ok=false;if(!ok)continue;
 for(int U=1;U<2048;U++)if(pc(U)==1+d&&vertex(I,U))J[I].push_back(U);if(!J[I].empty())II.push_back(I);
 }
 int R[8],cap[8][8];memcpy(cap,capX,sizeof cap);copy(aa,aa+8,R);V flags;
 auto ff=[&](auto&&self,int rem,int tri,int pos)->bool{
 if(!rem&&!tri){
 ULL bits=0;for(int i=0;i<8;i++)for(int j=0;j<i;j++){fac[i][j]=cap[i][j];bits=3*bits+cap[i][j];}
 auto &boards=allLift(bits);if(!boards.size())return false;
 for(auto &h:boards){auto hh=normh(h);if(shown.count(hh))continue;
 vector<pair<int,V>> opts;for(int I:flags){V ss;
 for(int U:J[I]){vector<Hi>u{{I,U}};if(pinboard(u,h))ss.push_back(U);}if(!ss.size())break;opts.push_back({I,ss});}
 if(opts.size()!=flags.size())continue;sort(opts.begin(),opts.end(),[](const auto&a,const auto&b){return a.second.size()<b.second.size();});vector<Hi>H;
 auto pay=[&](auto&&next,int k)->bool{
 if(k==(int)opts.size())return pinboard(H,h)&&chargeLow(H);
 int I=opts[k].first;for(int U:opts[k].second){bool ok=true;for(auto q:H){if(q.I==I&&q.J>=U||pc(I&q.I)+pc(U&q.J)>2)ok=false;}if(!ok)continue;
 H.push_back({I,U});if(next(next,k+1))return true;H.pop_back();}return false;};if(pay(pay,0)){shown.insert(hh);exportH<<current<<" "<<t;for(auto a:hh)exportH<<" "<<a;exportH<<endl;}
 }return false;
 }
 for(int ix=pos;ix<(int)II.size();ix++){int i0=II[ix],d=pc(i0);if((d==3)!=bool(tri))continue;bool ok=true;
 for(int i=0;i<8;i++)if(i0>>i&1){if(R[i]<d-1)ok=false;for(int j=0;j<i;j++)if((i0>>j&1)&&!cap[i][j])ok=false;}if(!ok)continue;
 auto mc=[&](int v){for(int i=0;i<8;i++)if(i0>>i&1){R[i]-=v*(d-1);for(int j=0;j<i;j++)if(i0>>j&1)cap[i][j]-=v;}};
 mc(1);flags.push_back(i0);if(self(self,rem-(d==2),tri-(d==3),tri?0:ix))return true;mc(-1);flags.pop_back();
 }
 return false;};return ff(ff,L2,t,0);
}


bool linear_all(int t,int i=0); // later
void check(){
 full++;for(int i=0;i<8;i++){X[i]=0;aa[i]=6;for(int b=0;b<11;b++)if(P[b]>>i&1){X[i]|=1<<b;aa[i]-=g[b];}if(pc(X[i])!=4||aa[i]<0)return;}
 for(int i=0;i<8;i++){for(int j=0;j<i;j++)if((capX[i][j]=capX[j][i]=2-pc(X[i]&X[j]))<0)return;
 for(int b=0;b<11;b++)if((T[i][b]=2-pc(X[i]&(A[b]|1<<b)))<0)return;}
 for(int b=0;b<11;b++)for(int c=0;c<b;c++)YY[b][c]=YY[c][b]=2-(A[b]>>c&1)-pc(A[b]&A[c])-pc(P[b]&P[c]);
 kept++;
 for(int t=1;t<=1;t++){
  // Necessary: all nonzero deficits aa can be paid at high Y vertices.
 if(highI(t)){if(t)Y3++;else Hg++;}
 }
}
int main(int ac,char**av){n=7;bool hu=*av[1]=='h';int h[]={28,96,1,1,1,2,2},p[]={10,17,96,1,2,4,4};for(int i=0;i<7;i++){A[i]=hu?h[i]:p[i];g[i]=pc(A[i]);}setupf();ifstream af("blindFauts.dat");array<int,16> pa;while(af>>pa[0]){for(int k=1;k<16;k++)af>>pa[k];aut.push_back(pa);}assert(aut.size()>=8);exportH.open(av[4]);int a=ac>2?atoi(av[2]):0,b=ac>3?atoi(av[3]):100000000;int c=0;while(cin>>P[0]){for(int i=1;i<11;i++)cin>>P[i];if(c>=a&&c<b){current=c;shown.clear();Hg=Y3=0;check();cout<<c<<" "<<Hg<<" "<<Y3<<" "<<lifts.size()<<endl;}c++;}return 0;}