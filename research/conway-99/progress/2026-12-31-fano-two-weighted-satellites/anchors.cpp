#include <array>
#include <bitset>
#include <vector>
#include <set>
#include <map>
#include <cassert>
#include <iostream>
#include <numeric>
#include <algorithm>
using namespace std;
struct Point {int s; array<int,4> w;};
int form(array<int,4> a,array<int,4>b){return (a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+3*a[3]*b[3])%7;}
vector<Point> points;
using B=bitset<700>;
B neighbor[700]; vector<int> sel; array<long long,40> hist;


set<array<int,3>> seen; int seven[]={0,1,4,5,2,3,6};
int dim(int n){int a[8][6]{};a[0][0]=a[1][1]=1;
 for(int i=2;i<n;i++){auto p=points[sel[i-2]];a[i][0]=(7+p.s)%7;a[i][1]=1;copy(p.w.begin(),p.w.end(),a[i]+2);}
 int r=0;for(int j=0;j<6;j++){int i=r;while(i<n&&!a[i][j])i++;if(i==n)continue;swap(a[i],a[r]);for(i=r+1;i<n;i++){int v=seven[a[r][j]]*a[i][j]%7;for(int l=j;l<6;l++)a[i][l]=(49+a[i][l]-v*a[r][l])%7;}r++;}return r;}
int encv(vector<int> w){int a=0;for(int v:w)a=7*a+(7+v)%7;return a;}
int enc(int a[8][8],array<int,8> p,int n){int x=0;for(int i=1;i<n;i++)for(int j=1;j<i;j++)x=2*x+(a[p[0]][p[i]]*a[p[i]][p[j]]*a[p[j]][p[0]]<0);return x;}
void note(){int n=sel.size()+2;if(n<4||n>8)return;
 int sg[8][8]={};auto link=[&](int a,int b,int s){sg[a][b]=sg[b][a]=s;};link(0,1,1);
 for(int i=0;i<n-2;++i){auto p=points[sel[i]];link(0,i+2,1);link(1,i+2,p.s);for(int j=0;j<i;++j){auto q=points[sel[j]];int v=(14+2*(p.s+q.s)+form(p.w,q.w))%7;assert(v==2||v==5);link(i+2,j+2,v==2?1:-1);}}
 array<int,8> P={0,1,2,3,4,5,6,7};int id=enc(sg,P,n);
 int r=dim(n);if(seen.count({n,r,id}))return;
 do{seen.insert({n,r,enc(sg,P,n)});}while(next_permutation(P.begin(),P.begin()+n));
 cout<<n<<" "<<r<<" "<<id<<" "<<encv({1,0,0,0,0,0})<<" "<<encv({0,1,0,0,0,0});
 for(int j:sel){auto p=points[j];cout<<" "<<encv({p.s,1,p.w[0],p.w[1],p.w[2],p.w[3]});}cout<<endl;}
void walk(B candidates){
 hist[sel.size()]++;note();
 while(candidates.any()){
  int i=candidates._Find_first();candidates.reset(i);
  sel.push_back(i);walk(candidates&neighbor[i]);sel.pop_back();
 }
}
int main(){
 for(int s:{1,-1})for(int x=0;x<2401;++x){int u=x;array<int,4>w;
  for(int &v:w){v=u%7;u/=7;}
  if((form(w,w)+4*s+7)%7==0)points.push_back({s,w});
 }
 assert(points.size()==700);for(int i=0;i<700;++i)for(int j=0;j<i;++j){
  int v=(14+2*(points[i].s+points[j].s)+form(points[i].w,points[j].w))%7;
  if(v==2||v==5){neighbor[i].set(j);neighbor[j].set(i);}
 }
 for(int s:{1,-1}){int i=0;while(points[i].s!=s)++i;sel={i};hist.fill(0);walk(neighbor[i]);
  const int counts[]={1,210,6552,36344,35868,7056};
  for(int j=0;j<6;j++)assert(hist[j+1]==counts[j]);assert(hist[7]==0);
 }
}
