#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <vector>

using namespace std;
using All=array<uint64_t,44>; // 2800 candidates
using Common=array<uint64_t,11>; // 700 common two-neighbours
struct Point{int t,u;array<int,4> v;};
static int a;
static vector<Point>P;
static vector<vector<unsigned char>> color;
static vector<All> nearAll;
static vector<Common> nearCommon;
static vector<int> chosen;
static long long seven,thirteen,room,survive;
static int roots;

static int dot(Point x,Point y){
 return (x.v[0]*y.v[0]+x.v[1]*y.v[1]+x.v[2]*y.v[2]+3*x.v[3]*y.v[3])%7;
}
static bool weak(int j){return j==1||j==2||j==5||j==6;}
static bool two(int j){return j==2||j==5;}
static bool shared(Point x){return x.u==2 && two((x.t*a)%7);}
template<size_t W> static int sizebit(const array<uint64_t,W>&b){
 int r=0;for(auto x:b)r+=__builtin_popcountll(x);return r;
}
template<size_t W> static int take(array<uint64_t,W>&b){
 for(size_t w=0;w<W;w++)if(b[w]){int j=__builtin_ctzll(b[w]);b[w]&=b[w]-1;return 64*w+j;}
 return -1;
}

static void test_extension(){
 ++thirteen;
 All m=nearAll[chosen.front()];
 for(int v:chosen)for(int w=0;w<44;w++)m[w]&=nearAll[v][w];
 if(sizebit(m)<15)return;
 ++room;vector<int> pool;
 for(int v=take(m);v!=-1;v=take(m))pool.push_back(v);
 for(;;){
  vector<int> universe=chosen;universe.insert(universe.end(),pool.begin(),pool.end());
  int da=(a==2),db=(a==2);
  for(int v:universe){da+=(P[v].u==2);db+=two(a*P[v].t%7);}
  if(min(da,db)<18)return;
  auto degree=[&](int v){
   int d=(P[v].u==2)+two(a*P[v].t%7);
   for(int w:universe)d+=(color[v][w]==2);
   return d;
  };
  for(int v:chosen)if(degree(v)<18)return;
  vector<int> keep;for(int v:pool)if(degree(v)>=18)keep.push_back(v);
  if(keep.size()<15)return;
  if(keep.size()==pool.size()){++survive;return;}
  pool.swap(keep);
 }
}

static void extend(Common c,int target,bool first,const Common&whole){
 int d=chosen.size();if(d==target){
  if(first){++seven;extend(whole,13,false,whole);}else test_extension();return;
 }
 if(sizebit(c)<target-d)return;
 Common remaining=c;vector<int> order,labels;int k=0;
 while(sizebit(remaining)){
  ++k;Common free=remaining;
  for(int v=take(free);v!=-1;v=take(free)){
   order.push_back(v);labels.push_back(k);remaining[v/64]&=~(UINT64_C(1)<<(v%64));
   for(int w=0;w<11;w++)free[w]&=~nearCommon[v][w];
  }
 }
 for(int i=(int)order.size()-1;i>=0;i--){
  if(d+labels[i]<target)return; // prefix is covered by this many independent sets
  int v=order[i];c[v/64]&=~(UINT64_C(1)<<(v%64));
  Common next{},nextWhole{};
  for(int w=0;w<11;w++){next[w]=c[w]&nearCommon[v][w];if(first)nextWhole[w]=whole[w]&nearCommon[v][w];}
  chosen.push_back(v);extend(next,target,first,nextWhole);chosen.pop_back();
 }
}

int main(int argc,char**argv){
 if(argc!=2)return 1;
 a=atoi(argv[1]);if(a!=1&&a!=2)return 1;
 for(int u:{1,2})for(int t=0;t<7;t++)if(weak(a*t%7))for(int id=0;id<2401;id++){
  int val=id;Point x;x.t=t;x.u=u;for(int&v:x.v){v=val%7;val/=7;}
  if((2*u*t+dot(x,x))%7==0)P.push_back(x);
 }
 stable_sort(P.begin(),P.end(),[](Point x,Point y){return shared(x)>shared(y);});
 assert(P.size()==2800 && shared(P[699]) && !shared(P[700]));
 color.assign(2800,vector<unsigned char>(2800));nearAll.resize(2800);nearCommon.resize(700);
 for(int i=0;i<2800;i++)for(int j=0;j<i;j++){
  int z=(P[i].u*P[j].t+P[j].u*P[i].t+dot(P[i],P[j]))%7;
  if(!weak(z))continue;
  color[i][j]=color[j][i]=two(z)?2:1;
  nearAll[i][j/64]|=UINT64_C(1)<<(j%64);nearAll[j][i/64]|=UINT64_C(1)<<(i%64);
  if(i<700){nearCommon[i][j/64]|=UINT64_C(1)<<(j%64);nearCommon[j][i/64]|=UINT64_C(1)<<(i%64);}
 }
 set<int> seen;
 for(int i=0;i<700;i++)if(seen.insert(P[i].t).second){
  map<array<int,3>,int> repr;
  for(int j=0;j<700;j++)if(P[i].t==P[j].t && color[i][j]){
   int scalar=0;for(int s=1;s<7;s++){bool eq=true;
    for(int r=0;r<4;r++)if(s*P[i].v[r]%7!=P[j].v[r])eq=false;
    if(eq)scalar=s;
   }
   repr[{P[j].t,dot(P[i],P[j]),scalar}]=j;
  }
  for(auto x:repr){
   int j=x.second;Common all{},same{};
   for(int v=0;v<700;v++)if(color[i][v]&&color[j][v]){
    all[v/64]|=UINT64_C(1)<<(v%64);
    if(P[i].t==P[v].t)same[v/64]|=UINT64_C(1)<<(v%64);
   }
   ++roots;chosen={i,j};extend(same,7,true,all);
  }
 }
 cout<<a<<" "<<roots<<" "<<seven<<" "<<thirteen<<" "<<room<<" "<<survive<<endl;
 return (roots==10 && survive==0 && (a==1?(seven==5097866 && thirteen==55906076 && room==94752):(seven==350184 && thirteen==67592 && room==3264)))?0:1;
}
