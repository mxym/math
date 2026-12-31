#include<bits/stdc++.h>
using namespace std;using H=array<unsigned short,8>;using U=unsigned long long;using V=vector<int>;int pc(U m){return __builtin_popcountll(m);}
int A[11]={10,17,96,1,2,4,4},P[11],X[8],g[11],W[8],cap[8][8],need[8],actualI,actualJ;
template<class T>void each(U x,T f){while(x){int i=__builtin_ctzll(x);x&=x-1;f(i);}}
using ULL=unsigned long long;
int nativeA[16],fac[8][8],fhits[16],byv[8],physM[16][16];
vector<array<int,8>> decks;unordered_map<ULL, vector<int>> spaces;unordered_map<ULL, vector<array<unsigned short,8>>> lifts;
void setupf(){ifstream f("blinddecks.dat");for(int&i:nativeA)f>>i;array<int,8>v{};while(f>>v[0]){for(int k=1;k<8;k++)f>>v[k];decks.push_back(v);}assert(decks.size()==243);}
vector<array<unsigned short,8>>&allLift(ULL key){
 auto it=lifts.find(key);if(it!=lifts.end())return it->second;auto&cc=lifts[key];set<array<unsigned short,8>>found;
 for(auto &h:decks){array<unsigned short,8>p;auto go=[&](auto&&self,int k,int used)->void{
 if(k==8){found.insert(p);return;}for(int u=0;u<8;u++)if(!(used>>u&1)){
 bool ok=true;for(int i=0;i<k;i++)if(pc(h[u]&p[i])!=fac[k][i]){ok=0;break;}
 if(ok){p[k]=h[u];self(self,k+1,used|1<<u);}}};go(go,0,0);}
 cc.assign(found.begin(),found.end());return cc;}
vector<array<int,16>>auts;U K[58];H h;
#include "realgram.inc"
int x1;set<tuple<H,int,int,int>> once;int count0,count1,count2;
void emit(int jj){auto& s=once;
 int m=0;int I=actualI,J=actualJ;for(int x=0;x<8;x++)for(int j=0;j<x;j++)fac[x][j]=cap[x][j];
 ULL key=0;for(int i=0;i<8;i++)for(int j=0;j<i;j++)key=key*3+fac[i][j];auto &l=allLift(key);
 for(const auto &raw:l){H v=raw,y=v;for(auto&p:auts){H tmp={};for(int i=0;i<8;i++)each(v[i],[&](int f){tmp[i]|=1<<p[f];});y=min(y,tmp);}v=y;
 int cv[8],f=0;for(int i=0;i<8;i++)cv[i]=2-(I>>i&1)-pc(X[i]&J)-(i==x1);
 for(int a=0;a<8;a++)for(int b=8;b<16;b++){bool ok=1;int pins=1<<a|1<<b;
 for(int i=0;i<8;i++)if(pc(pins&v[i])!=cv[i])ok=false;if(!ok||!s.insert({v,a,b,x1}).second)continue;
 count0++;fill(K,K+58,0);auto edge=[&](int i,int j){K[i]|=1ull<<j;K[j]|=1ull<<i;};
 for(int k=0;k<16;k++)K[k]=nativeA[k];for(int k=0;k<8;k++)each(v[k],[&](int t){edge(t,16+k);});
 for(int t=0;t<11;t++){each(P[t],[&](int i){edge(24+t,16+i);});each(A[t],[&](int c){edge(24+t,24+c);});}
 edge(a,35);edge(b,35);each(I,[&](int i){edge(16+i,35);});each(J,[&](int t){edge(24+t,35);});
 for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(pc(K[i]&K[j])>2-int(K[i]>>j&1))ok=0;if(!ok)continue;
 count1++;RG rg[2];if(!rg[0].init(36,0)||!rg[1].init(36,1))continue;count2++;
 cout<<jj<<" "<<I<<" "<<J<<" "<<x1<<" "<<a<<" "<<b;for(auto vv:v)cout<<" "<<vv;cout<<'\n';
 }}
}
void find(int j,int k,int st){
 if(k==3){for(int i=0;i<8;i++)if(need[i])return;emit(j);return;}
 for(int u=st;u<28;u++){int i=1;while(i*(i+1)/2<=u)i++;int l=u-(i*(i-1)/2);
 if(need[i]>0&&need[l]>0&&cap[i][l]>0){--need[i];--need[l];--cap[i][l];find(j,k+1,u);need[i]++;need[l]++;cap[i][l]++;}}
}
int main(int ac,char**av){int low=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):41410;setupf();ifstream a("blindFauts.dat");array<int,16> p;while(a>>p[0]){for(int i=1;i<16;i++)a>>p[i];auts.push_back(p);}assert(auts.size()==16);
 ifstream all("blindp7.can");map<int,vector<pair<int,int>>> tt;int j,i,b;while(cin>>j>>i>>b)tt[j].push_back({i,b});int h=0,num=0;
 while(all>>P[0]){for(int i=1;i<11;i++)all>>P[i];j=h++;if(j<low||j>=hi)continue;for(int b=0;b<11;b++)g[b]=pc(A[b]);
 for(int x=0;x<8;x++){X[x]=0;W[x]=6;for(int b=0;b<11;b++)if(P[b]>>x&1){X[x]|=1<<b;W[x]-=g[b];}}
 for(auto[I,J]:tt[j]){once.clear();actualI=I;actualJ=J;num++;for(int i=0;i<8;i++){need[i]=W[i]-2*(I>>i&1);
 for(int l=0;l<i;l++)cap[i][l]=2-pc(X[i]&X[l])-int((I>>i&I>>l)&1);}bool ok=true;for(int x=0;x<8;x++){if(need[x]<0)ok=false;for(int y=0;y<x;y++)if(cap[x][y]<0)ok=false;}if(ok)for(x1=0;x1<8;x1++)find(j,0,0);}
 }
 cerr<<"roots roles "<<h<<" "<<num<<"; pin/degrees/PSD "<<count0<<" "<<count1<<" "<<count2<<"\n";
}
