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
B neighbor[700]; vector<int> sel; array<long long,40> hist; map<int,int> orbit; vector<array<int,4>> shapes;
map<int,int> total;
int encode(const int sg[8][8],array<int,8> p){
 int code=0;
 for(int i=1;i<8;++i)for(int j=1;j<i;++j)
 code=code*2+(sg[p[0]][p[i]]*sg[p[i]][p[j]]*sg[p[j]][p[0]]<0);
 return code;
}
void note(){
 if(sel.size()!=6)return;
 int sg[8][8]={};auto link=[&](int a,int b,int s){sg[a][b]=sg[b][a]=s;};link(0,1,1);
 for(int i=0;i<6;++i){
  auto p=points[sel[i]];link(0,i+2,1);link(1,i+2,p.s);
  for(int j=0;j<i;++j){auto q=points[sel[j]];int v=(14+2*(p.s+q.s)+form(p.w,q.w))%7;
   assert(v==2||v==5);link(i+2,j+2,v==2?1:-1);}
 }
 array<int,8> perm{0,1,2,3,4,5,6,7};int key=encode(sg,perm);
 if(!orbit.count(key)){
  int id=shapes.size(); array<int,4> stats{};
  for(int mask=0;mask<256;++mask){
   int k=__builtin_popcount((unsigned)mask);if(k<3)continue;
   int n=0,p=0;for(int a=0;a<8;++a)if(mask>>a&1)for(int b=0;b<a;++b)if(mask>>b&1)for(int c=0;c<b;++c)if(mask>>c&1)
     (sg[a][b]*sg[b][c]*sg[c][a]<0?n:p)++;
   if(k==3&&n)stats[0]++;
   if(k==4&&!p)stats[1]++;
   if(k==4&&!n)stats[2]++;
   if(k>=5&&(!p||!n))stats[3]++;
  }
  do {int zz=encode(sg,perm);assert(!orbit.count(zz)||orbit[zz]==id);orbit[zz]=id;}while(next_permutation(perm.begin(),perm.end()));
  shapes.push_back(stats);
 }
 total[orbit.at(key)]++;
}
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
  array<long long,40> expect{};long long v[]={1,210,6552,36344,35868,7056};
  copy(v,v+6,expect.begin()+1);assert(hist==expect);cout<<"anchor "<<s<<":";for(int k=1;k<=7;++k)cout<<" "<<hist[k];cout<<"\n";
 }
 assert(shapes.size()==2);set<array<int,4>> summary;
 for(size_t i=0;i<shapes.size();++i){cout<<"size-eight type:";for(int x:shapes[i])cout<<" "<<x;cout<<" total "<<total[i]<<"\n";
  summary.insert(shapes[i]);assert(total[i]==7056);}
 set<array<int,4>> expected{{24,2,12,0},{32,12,2,0}};assert(summary==expected);
}
