#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
struct Scan{
 int m,E;vector<pair<int,int>>ps,freev;array<int,10> ne{};int g[10][10]{};uint64_t base=0,ceil=0,grams=0,survive=0;
 Scan(int m0,int e):m(m0),E(e){for(int i=0;i<m;i++)for(int j=0;j<i;j++)ps.emplace_back(i,j);}
 bool possible(){
  for(int u=0;u<(1<<m);u++){int b=__builtin_popcount((unsigned)u);
   int dg[10]{},quad=0;
   for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(u>>j&1)dg[i]+=g[i][j];
   for(int i=0;i<m;i++)if(u>>i&1)quad+=dg[i];
   for(int k=1;k<=4;k++){
    int n=20*k*k-18*k*b+quad,w=20*k-9*b;
    if(n==24||n<0||(n>0&&n<14))return false;
    if(n>18)continue;
    if(n==0&&w)return false;
    for(auto [a,b]:ps)if(ne[a]>>b&1){
        int t=abs(w+dg[a]+dg[b]-18*k);
        if(n==14 && t>6)return false;
        if(n==16 && t>8)return false;
        if(n==18 && ((t>10&&t!=18)||t==9))return false;
    }
    for(int a=0;a<m;a++){int v=dg[a]-9*k;
     if(n==0&&v)return false;
     if(n==14&&(abs(v)>5||abs(v+w)>6))return false;
     if(n==16&&((abs(v)>3&&abs(v)!=16)||abs(v+w)>8))return false;
     if(n==18&&(abs(v)>8||(abs(v+w)>10&&abs(v+w)!=18)||abs(v+w)==9))return false;
    }
   }
  }
  return true;
 }
 void choices(int st,int lim){
  grams++;if(possible()){survive++;if(survive==1){cerr<<"example "<<m<<" "<<E<<":";for(auto [i,j]:ps)cerr<<g[i][j];cerr<<"\n";}}
  if(!lim)return;
  for(int a=st;a<(int)freev.size();a++){auto [i,j]=freev[a];g[i][j]=g[j][i]=2;choices(a+1,lim-1);g[i][j]=g[j][i]=3;}
 }
 void finish(){base++;for(int i=0;i<m;i++)if(ne[i]==0)return;int c=0;freev.clear();for(int i=0;i<m;i++)g[i][i]=16;
  for(auto [i,j]:ps){int h=ne[i]>>j&1?1:(ne[i]&ne[j])?2:3;
   if(h==3)freev.emplace_back(i,j);if(h==2)c++;g[i][j]=g[j][i]=h;}
  int ub=1000;
  for(int k=1;k<=5;k++)if(20*k!=9*m)
    ub=min(ub,20*k*k-18*k*m+16*m+3*m*(m-1)-4*E-2*c);
  if(ub<14)return;ceil++;choices(0,(ub-14)/2);
 }
 void gen(int st,int left){if(!left){finish();return;}
  for(int q=st;q<=(int)ps.size()-left;q++){auto [i,j]=ps[q];ne[i]^=1<<j;ne[j]^=1<<i;gen(q+1,left-1);ne[i]^=1<<j;ne[j]^=1<<i;}
 }
};
int main(){
 const uint64_t expect[2][5][3]={
  {{6,6,6},{252,60,60},{3003,645,16485},{20349,2625,75705},{98280,5880,111720}},
  {{1,0,0},{210,0,0},{5005,100,1270},{54264,0,0},{376740,1680,1680}}
 };
 for(int e:{5,6})for(int m=4;m<=8;m++){
  Scan s(m,e);s.gen(0,e);const auto &ex=expect[e-5][m-4];
  assert(s.base==ex[0]&&s.ceil==ex[1]&&s.grams==ex[2]&&s.survive==0);
  cout<<"PASS "<<m<<" "<<e<<" : "<<s.base<<"/"<<s.ceil<<"/"<<s.grams<<"/"<<s.survive<<endl;
 }
}
