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

 
int sel,current;set<array<unsigned short,8>>shown;ofstream exportH;vector<array<int,16>>aut;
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
 {shown.insert(hh);exportH<<current<<" "<<t;for(auto a:hh)exportH<<" "<<a;exportH<<endl;}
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
 for(int t=sel;t<=sel;t++){
  // Necessary: all nonzero deficits aa can be paid at high Y vertices.
 if(highI(t)){if(t)Y3++;else Hg++;}
 }
}
int main(int ac,char**av){n=7;sel=atoi(av[5]);bool hu=*av[1]=='h';int h[]={28,96,1,1,1,2,2},p[]={10,17,96,1,2,4,4};for(int i=0;i<7;i++){A[i]=hu?h[i]:p[i];g[i]=pc(A[i]);}setupf();ifstream af("blindFauts.dat");array<int,16> pa;while(af>>pa[0]){for(int k=1;k<16;k++)af>>pa[k];aut.push_back(pa);}assert(aut.size()>=8);exportH.open(av[4]);int a=ac>2?atoi(av[2]):0,b=ac>3?atoi(av[3]):100000000;int c=0;while(cin>>P[0]){for(int i=1;i<11;i++)cin>>P[i];if(c>=a&&c<b){current=c;shown.clear();Hg=Y3=0;check();cout<<c<<" "<<Hg<<" "<<Y3<<" "<<lifts.size()<<endl;}c++;}return 0;}