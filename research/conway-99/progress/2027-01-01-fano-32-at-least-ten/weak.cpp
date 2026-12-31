#include <array>
#include <algorithm>
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <cmath>
#include <cstdint>
#include <cassert>
using namespace std;
struct P{int t,u;array<int,4>v;};
vector<P>X;
int dp(P x,P y){return (x.v[0]*y.v[0]+x.v[1]*y.v[1]+x.v[2]*y.v[2]+3*x.v[3]*y.v[3])%7;}
int norm(int q){q%=7;return min(q,7-q);}
constexpr int W=44;
struct Bits{
  uint64_t a[W]{};
  void set(int i){a[i>>6]|=uint64_t(1)<<(i&63);}
  void drop(int i){a[i>>6]&=~(uint64_t(1)<<(i&63));}
  int pop(){for(int k=0;k<W;k++)if(a[k]){int i=k*64+__builtin_ctzll(a[k]);a[k]&=a[k]-1;return i;}return -1;}
  int size()const{int s=0;for(auto t:a)s+=__builtin_popcountll(t);return s;}
  Bits intersect(const Bits&b)const{Bits c;for(int i=0;i<W;i++)c.a[i]=a[i]&b.a[i];return c;}
  void remove(const Bits&b){for(int i=0;i<W;i++)a[i]&=~b.a[i];}
};
Bits weak[2800];
char blue[700][700],strong[700][700];
int targetK=4,extension=19,starts=0;
long long census[8]{},nodes=0,survive=0;
vector<int>current;
bool clique(Bits b,int goal){
 ++nodes;
 if(!goal)return true;
 if(b.size()<goal)return false;
 vector<int>order,cols;
 Bits left=b;
 for(int col=1;;col++){
    Bits free=left;
    int j=free.pop(); if(j<0)break;
    while(j>=0){
       order.push_back(j);cols.push_back(col);
       left.drop(j);free.remove(weak[j]);j=free.pop();
    }
 }
 for(int i=(int)order.size()-1;i>=0;i--){
   if(cols[i]<goal)return false;
   int v=order[i];b.drop(v);
   if(clique(b.intersect(weak[v]),goal-1))return true;
 }
 return false;
}
void go(vector<int>const&c,Bits bag,int k){
 census[k]++;
 if(k==targetK){
   if(clique(bag,extension)){
     ++survive;
     if(survive==1){cout<<"first";for(int u:current)cout<<" "<<u;cout<<endl;}
   }
   return;
 }
 for(int u:c)for(int v:c)if(v>u&&strong[u][v]){
    vector<int>z;
    if(k+1<targetK)for(int w:c)if(w>u&&blue[u][w]&&blue[v][w])z.push_back(w);
    current.push_back(u);current.push_back(v);
    go(z,bag.intersect(weak[u]).intersect(weak[v]),k+1);
    current.pop_back();current.pop_back();
 }
}
int main(int ac,char**av){
 if(ac>1)targetK=stoi(av[1]);if(ac>2)extension=stoi(av[2]);
 assert(targetK>=2&&targetK<=7&&extension>0);
 for(int u:{2,1})for(int t:{3,4,2,5})for(int b=0;b<2401;b++){P x{t,u,{}};int v=b;for(int &w:x.v){w=v%7;v/=7;}if((dp(x,x)+2*u*t)%7==0)X.push_back(x);}
 assert(X.size()==2800);
 Bits all;
 for(int i=0;i<2800;i++){
   all.set(i);assert((i<700)==(X[i].u==2&&norm(X[i].t*4)==2));
   for(int j=0;j<i;j++){
     int q=norm(dp(X[i],X[j])+X[i].t*X[j].u+X[i].u*X[j].t);
     if(q==1||q==2)weak[i].set(j),weak[j].set(i);
     if(i<700)blue[i][j]=blue[j][i]=q==2,strong[i][j]=strong[j][i]=q==3;
   }
 }
 set<int>T;
 for(int i=0;i<700;i++)if(T.insert(X[i].t).second){
    map<array<int,3>,int>R;
    for(int j=0;j<700;j++)if(strong[i][j]){
       int mul=0;for(int s=1;s<7;s++){bool ok=true;for(int l=0;l<4;l++)if(X[i].v[l]*s%7!=X[j].v[l])ok=false;if(ok)mul=s;}
       R[{X[j].t,dp(X[i],X[j]),mul}]=j;
    }
    for(auto p:R){
       int j=p.second;vector<int>c;
       for(int v=0;v<700;v++)if(blue[i][v]&&blue[j][v])c.push_back(v);
       current={i,j};
       go(c,all.intersect(weak[i]).intersect(weak[j]),2);starts++;
       cerr<<starts<<" "<<census[targetK]<<" "<<nodes<<" "<<survive<<endl;
    }
 }
 cout<<"census "<<targetK<<" "<<extension<<" "<<starts;
 for(int i=2;i<=targetK;i++)cout<<" "<<census[i];
 cout<<" nodes "<<nodes<<" survivors "<<survive<<endl;
}

