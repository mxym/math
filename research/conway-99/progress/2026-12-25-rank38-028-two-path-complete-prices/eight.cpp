// Exhaustive finite graph verifier. Labels use lexicographic order on unordered vertex pairs.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;using U=uint64_t;
const int n=8;int ii[9][9],ed[36][2],num=0;U full;
int pc(U w){return __builtin_popcountll(w);}
U bit(int a,int b){return U(1)<<ii[a][b];}
array<int,n> adj(U w){array<int,n>d{};while(w){int i=__builtin_ctzll(w);w&=w-1;int a=ed[i][0],b=ed[i][1];d[a]|=1<<b;d[b]|=1<<a;}return d;}
int rank9(U h,U f,U ell){int G[n][n];for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=i==j?5:(h&bit(i,j))?4:(f&bit(i,j))?5:(ell&bit(i,j))?1:2;
 int rk=0,inv[]={0,1,4,5,2,3,6};for(int j=0;j<n;j++){
 int k=rk;while(k<n&&!G[k][j])k++;if(k==n)continue;for(int i=j;i<n;i++)swap(G[k][i],G[rk][i]);
 for(int i=rk+1;i<n;i++)if(G[i][j]){int z=7-G[i][j]*inv[G[rk][j]]%7;for(int q=j;q<n;q++)G[i][q]=(G[i][q]+z*G[rk][q])%7;}if(++rk>=7)return 7;}return rk;}
long long countH=0,baseF=0,tests=0,ok[8]{};U exampleH=0,exampleF=0,exampleL=0;set<U>seen;
void Hprobe(U h){if(pc(h)<11||seen.count(h))return;seen.insert(h);auto d=adj(h);U fopts=0;for(int i=0;i<n;i++){for(int j=i+1;j<n;j++){int co=pc(d[i]&d[j]);if(d[i]>>j&1){if(co>1)return;}else if(!co)fopts|=bit(i,j);}}
 countH++;vector<U> F={0};for(U k=fopts;k;k&=k-1){U b=k&-k;F.push_back(b);int q=__builtin_ctzll(b);for(U t=k^b;t;t&=t-1){U a=t&-t;int p=__builtin_ctzll(a);if(ed[p][0]!=ed[q][0]&&ed[p][1]!=ed[q][0]&&ed[p][0]!=ed[q][1]&&ed[p][1]!=ed[q][1])F.push_back(a|b);}}
 for(U f:F){int low=3*pc(f)+2*pc(h)-28;if(low<0)continue;baseF++;U avail=full^h^f;auto valid=[&](U el){
 if(pc(f)==2){int p=__builtin_ctzll(f),q=__builtin_ctzll(f&(f-1));int a=ed[p][0],b=ed[p][1],c=ed[q][0],d=ed[q][1];auto r=[&](int j,int k){return (h&bit(j,k))?8:(el&bit(j,k))?11:10;};if(r(a,d)+r(b,c)!=r(a,c)+r(b,d))return;}
 tests++;int rk=rank9(h,f,el);ok[rk]++;if(rk<=6){cout<<"candidate "<<h<<" "<<f<<" "<<el<<"\n";exampleH=h;exampleF=f;exampleL=el;}};
 auto subset=[&](auto&& self,U el,U it,int need)->void{valid(el);if(need<=0)return;while(it){U b=it&-it;it^=b;self(self,el|b,it,need-1);}};subset(subset,0,avail,low);}}
void bip(){for(int s=2;s<=4;s++){U H=0;for(int i=0;i<s;i++)for(int j=s;j<n;j++)H|=bit(i,j);
 auto del=[&](auto&& self,U h,U it,int need)->void{Hprobe(h);if(!need)return;while(it){U b=it&-it;it^=b;self(self,h^b,it,need-1);}};del(del,H,H,pc(H)-11);}}
void odd(){U core=0;for(int i=0;i<5;i++)core|=bit(i,(i+1)%5);
 for(int m=0;m<7;m++){U H=core;if(m&1)H|=bit(5,6);if(m&2)H|=bit(5,7);if(m&4)H|=bit(6,7);
 auto ext=[&](auto&& self,U h,int v)->void{if(v==8){auto d=adj(h);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if((h&bit(i,j))&&(d[i]&d[j]))return;Hprobe(h);return;}
 self(self,h,v+1);for(int x=0;x<5;x++){self(self,h|bit(v,x),v+1);self(self,h|bit(v,x)|bit(v,(x+2)%5),v+1);}};ext(ext,H,5);}}
void tri(){vector<pair<int,int>>p;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)p.push_back({i,j});set<int> sv;
 U tri=bit(0,1)|bit(0,2)|bit(1,2);
 for(int m=0;m<1<<10;m++){if(__builtin_popcount(m)<3||sv.count(m))continue;
 int tr[5][5]{};for(int i=0;i<10;i++)if(m>>i&1){auto[a,b]=p[i];tr[a][b]=tr[b][a]=1;}
 array<int,5> perm={0,1,2,3,4};do{int w=0;for(int i=0;i<10;i++){auto[a,b]=p[i];w|=tr[perm[a]][perm[b]]<<i;}sv.insert(w);}while(next_permutation(perm.begin(),perm.end()));
 U h=tri;for(int i=0;i<10;i++)if(m>>i&1)h|=bit(p[i].first+3,p[i].second+3);
 auto rec=[&](auto&& self,U g,int v,int mx)->void{if(pc(g)+8-v<11)return;if(v==8){Hprobe(g);return;}self(self,g,v+1,mx);for(int c=0;c<min(3,mx+1);c++)self(self,g|bit(c,v),v+1,max(mx,c+1));};rec(rec,h,3,0);}}
int main(){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ii[i][j]=ii[j][i]=num;ed[num][0]=i;ed[num++][1]=j;}full=(U(1)<<num)-1;bip();odd();tri();cout<<"blue graphs "<<countH<<" red choices "<<baseF<<" matrices "<<tests<<" ranks ";for(int i=0;i<=7;i++)cout<<ok[i]<<' ';cout<<" example "<<exampleH<<' '<<exampleF<<' '<<exampleL<<'\n';}
