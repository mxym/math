#include <cassert>
#include <vector>
#include <iostream>
using namespace std;
using U=unsigned long long;
struct Vec{U a,b;};
struct Row{U pos,neg;int rhs;};
Vec plus3(Vec x,Vec y){
 U a=~(x.a|x.b),b=~(y.a|y.b);
 return {(x.a&b)|(a&y.a)|(x.b&y.b),(x.b&b)|(a&y.b)|(x.a&y.a)};
}
vector<Vec> table(int n){
 vector<Vec> v{{0,0}};
 while(n--){
  U u,w;cin>>u>>w;assert(!(u&w));
  vector<Vec> z;
  for(auto x:v){
   z.push_back(x);z.push_back(plus3(x,{u,w}));z.push_back(plus3(x,{w,u}));
  }
  v.swap(z);
 }
 return v;
}
int main(){
 int no,k,r;U req;
 while(cin>>no>>k>>req>>r){
  auto a=table(k/2),b=table(k-k/2);
  vector<Row> tests(r);
  for(auto &t:tests)cin>>t.pos>>t.neg>>t.rhs;
  assert(cin);
  int seen=0,ok=0;
  for(auto x:a)for(auto y:b){
   auto z=plus3(x,y);U m=z.a|z.b;
   if((m&req)!=req)continue;
   ++seen;
   bool good=true;
   for(auto t:tests){
    int c=__builtin_popcountll(m&t.pos)-__builtin_popcountll(m&t.neg)-t.rhs;
    if(c%3){good=false;break;}
   }
   if(good){++ok;cout<<"KEEP "<<z.a<<" "<<z.b<<"\n";}
  }
  cout<<"END "<<no<<" "<<a.size()*b.size()<<" "<<seen<<" "<<ok<<"\n";
 }
 assert(cin.eof());
}
