#include <cstdio>
#include <array>
#include <algorithm>
#include <vector>
#include <cstdlib>
#include <cstring>
#include <set>
using namespace std; using U=unsigned;
int pc(U x){return __builtin_popcount(x);}
U cv(initializer_list<int>x){U b=0;for(int i:x)b|=1u<<i;return b;}
struct M{
 U B[22],p[4],n[4],pu[4]{},nu[4]{},bfor[12]{}; int v[22][4],cc[22][22]{};vector<U> opts[22];long long nodes=0,sol=0,cap;
 void start(int c){p[0]=cv({8,9,2});p[1]=cv({8,9,6});p[2]=cv({10,11,3});p[3]=cv({10,11,7});n[0]=cv({4,5,7});n[1]=cv({0,1,3});n[2]=cv({4,5,6});n[3]=cv({0,1,2});
  U bases[]={cv({0,1,4,5}),cv({8,9,10,11}),cv({0,1}),cv({4,5}),cv({8,9}),cv({10,11})};copy(bases,bases+6,B);int e=6;
  for(auto a:vector<array<int,3>>{{0,2,3},{4,6,7},{8,2,6},{10,3,7}})for(int i=0;i<2;i++)B[e++]=cv({a[0]+i,a[1],a[2]});
  for(auto a:vector<array<int,3>>{{0,8,2},{0,10,3},{4,8,6},{4,10,7}}){for(int i=0;i<2;i++)B[e++]=cv({a[0]+i,a[1]+(i^(c&1)),a[2]});c/=2;}
  for(int i=0;i<22;i++){for(int k=0;k<4;k++){v[i][k]=(pc(B[i]&n[k])==2)-(pc(B[i]&p[k])==2);if(v[i][k]==1)pu[k]|=1<<i;if(v[i][k]==-1)nu[k]|=1<<i;}for(int j=0;j<12;j++)if(B[i]>>j&1)bfor[j]|=1u<<i;}
  for(int i=0;i<22;i++){U u=0;for(int j=0;j<22;j++)if(i!=j){cc[i][j]=pc(B[i]&B[j]);bool ok=cc[i][j]<=1;for(int k=0;k<4;k++)if(v[i][k]*v[j][k]>0)ok=false;if(ok)u|=1<<j;}
   for(U s=u;;s=(s-1)&u){bool ok=true;for(int k=0;k<4;k++){int a=pc(s&pu[k])+pc(B[i]&p[k]),b=pc(s&nu[k])+pc(B[i]&n[k]);if(a-b!=-4*v[i][k]||(!v[i][k]&&a>3))ok=false;}
    for(int k=0;k<12;k++)if(pc(s&bfor[k])>2-int(B[i]>>k&1))ok=false;
    if(ok)opts[i].push_back(s);if(!s)break;}
  }
 }
 bool comp(int i,U x,int j,U y){int b=x>>j&1;return b==int(y>>i&1)&&pc(x&y)+cc[i][j]<=2-b;}
 void go(vector<vector<U>>& d){
  if(nodes++>=cap)return; bool change=true;while(change){change=false;
   for(int i=0;i<22;i++){if(d[i].empty())return;for(int j=0;j<22;j++)if(i!=j){size_t w=0;for(U x:d[i]){for(U y:d[j])if(comp(i,x,j,y)){d[i][w++]=x;break;}}if(!w)return;if(w!=d[i].size()){change=true;d[i].resize(w);}}}
  }
  int t=-1;for(int i=0;i<22;i++)if(d[i].size()>1&&(t<0||d[i].size()<d[t].size()))t=i;
  if(t<0){sol++;if(sol<=1000000){printf("sol ");for(auto&a:d)printf("%u ",a[0]);puts("");}return;}
  for(U x:d[t]){auto cp=d;cp[t]={x};go(cp);if(nodes>=cap)return;}
 }
};
int main(int ac,char**av){for(int k=0;k<16;k++)if(ac<2||k==atoi(av[1])){M a;a.cap=ac>2?atoll(av[2]):10000;a.start(k);vector<vector<U>> q(a.opts,a.opts+22);printf("board %d initial",k);for(auto&x:q)printf(" %zu",x.size());puts("");fflush(stdout);a.go(q);printf("board %d nodes %lld sols %lld limit %lld\n",k,a.nodes,a.sol,a.cap);fflush(stdout);}}
