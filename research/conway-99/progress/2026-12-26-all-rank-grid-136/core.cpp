#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;using U=uint64_t;
int bits(U a){return __builtin_popcountll(a);}
struct Leg{int z[8][2],adj[8];};vector<Leg> L[3];
using M=array<int,4>;using N=array<int,8>; // physical block rows x target bitmask
int w[3][2]={{1,0},{0,1},{-1,-1}};
void part(int row,int i,const int *dr, int *dc,M&cur,vector<M>&out){
 if(i==4){if(!dc[0]&&!dc[1]&&!dc[2]&&!dc[3])out.push_back(cur);return;}
 for(int mask=0;mask<16;mask++)if(bits(mask)==dr[i]){
  bool ok=1;for(int j=0;j<4;j++)if(mask>>j&1){dc[j]--;if(dc[j]<0)ok=0;}
  if(ok){cur[i]=mask;part(row,i+1,dr,dc,cur,out);}
  for(int j=0;j<4;j++)if(mask>>j&1)dc[j]++;
 }
}
int grade(Leg const&g,int x,int s,int e,int d){return (x/4!=s)-(1-2*s)*(w[e][0]*g.z[x][0]+w[e][1]*g.z[x][1]);}
bool valid(U*A,int n){
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(bits(A[i]&A[j])>2-int(A[i]>>j&1))return 0;
 return 1;
}
constexpr int S=38; // 24 sites plus 7 pairs
void addedge(U*A,int i,int j){A[i]|=1ull<<j;A[j]|=1ull<<i;}
void base(U*A,Leg const* ls[3]){
 fill(A,A+S,U(0));for(int j=24;j<S;j+=2)addedge(A,j,j+1);
 for(int k=0;k<3;k++)if(ls[k])for(int h=0;h<8;h++){
  int n=8*k+h; A[n]|=U(ls[k]->adj[h])<<(8*k);
  addedge(A,n,24+2*(h/4)+(h%4)/2);addedge(A,n,28+2*k+(h%2));
 }
}
struct G{U line[8],rev[8];};
void addG(U*A,int i,int j,const G&g){for(int x=0;x<8;x++){A[8*i+x]|=g.line[x];A[8*j+x]|=g.rev[x];}}
bool hub(U*A,int start,int end) {
 for(int i=start;i<end;i++){
  int h=(i%8)/4, b=(i%4)/2;
  for(int j=0;j<2;j++){
   U m=(0x30303ull << (h*4+j*2));
   if(bits(A[i]&m)>1)return 0;
  }
 }
 return 1;
}
int pack(int i,int j,int p,int q){return (((i*3+j)*150+p)*150+q);}map<int,vector<G>> cache;
vector<G>& compatibility(int i,int j,int p,int q){
 int key=pack(i,j,p,q);auto it=cache.find(key);if(it!=cache.end())return it->second;auto &out=cache[key];
 Leg const&a=L[i][p],&b=L[j][q]; vector<M> mats[4];M cur;
 for(int h=0;h<2;h++)for(int s=0;s<2;s++){
  int dr[4],dc[4];for(int x=0;x<4;x++){dr[x]=grade(a,4*h+x,s,j,0);dc[x]=grade(b,4*s+x,h,i,0);}
  part(0,0,dr,dc,cur,mats[h*2+s]);if(mats[h*2+s].empty())return out;
 }
 const Leg* ls[3]={};ls[i]=&a;ls[j]=&b;U init[S];base(init,ls);
 for(auto&m:mats[0])for(auto&n:mats[1])for(auto&o:mats[2])for(auto&r:mats[3]){
  G g={};for(int x=0;x<8;x++){int t=x<4?m[x]|(n[x]<<4):o[x-4]|(r[x-4]<<4);
  g.line[x]=U(t)<<(8*j);for(int y=0;y<8;y++)if(t>>y&1)g.rev[y]|=1ull<<(8*i+x);}
  U A[S];copy(init,init+S,A);addG(A,i,j,g);
  if(hub(A,8*i,8*i+8)&&hub(A,8*j,8*j+8)&&valid(A,S))out.push_back(g);
 }
 return out;
}
int main(int ac,char**av){
 ifstream in(av[1]);int n,nn[3];in>>n>>nn[0]>>nn[1]>>nn[2];for(int j=0;j<3;j++)for(int k=0;k<nn[j];k++){Leg a;for(auto&z:a.z)in>>z[0]>>z[1];for(auto&v:a.adj)in>>v;L[j].push_back(a);}
 long long tested=0,full=0,three=0;int subset=0;ofstream out;if(ac>2)out.open(av[2]);for(int k=0;k<n;k++){
  int p,q,r;in>>p>>q>>r;const Leg *ls[3]={&L[0][p],&L[1][q],&L[2][r]};auto &ab=compatibility(0,1,p,q);if(ab.empty())continue;
  auto &acg=compatibility(0,2,p,r);if(acg.empty())continue;auto &bc=compatibility(1,2,q,r);if(bc.empty())continue;++three;
  U init[S];base(init,ls);
  for(auto&a:ab)for(auto&b:acg){
   U u[S];copy(init,init+S,u);addG(u,0,1,a);addG(u,0,2,b);if(!hub(u,0,8)||!valid(u,S))continue;
   for(auto&c:bc){tested++;U v[S];copy(u,u+S,v);addG(v,1,2,c);if(!hub(v,8,24)||!valid(v,S))continue;
    full++;if(out.is_open()){out<<p<<' '<<q<<' '<<r;for(int j=0;j<24;j++)out<<' '<<int(v[j]&0xFFFFFF);out<<'\n';}
   }
  }
 }
 cout<<"cases "<<n<<" three "<<three<<" tested "<<tested<<" valid "<<full<<" cache "<<cache.size()<<endl;
}
