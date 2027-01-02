#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <algorithm>
#include <set>
#include <stdexcept>
using namespace std;
// A literal is signed one-based. We check additions by reverse unit propagation only.
struct BCP{
 int n,head=0;vector<signed char> val;vector<vector<int>> watch,cl;vector<int>trail,reason;
 bool conflict=false;int conflict_id=-1;
 explicit BCP(int m):n(m),val(m+1,0),watch(2*m+2),reason(m+1,-1){}
 int key(int v)const{return 2*abs(v)+(v<0);}
 int value(int v)const{return v<0?-val[-v]:val[v];}
 bool put(int v,int why){if(value(v))return value(v)>0;val[abs(v)]=v>0?1:-1;reason[abs(v)]=why;trail.push_back(v);return true;}
 int prop(){
  while(head<(int)trail.size()){int z=-trail[head++];auto&w=watch[key(z)];
   for(size_t j=0;j<w.size();){
    int id=w[j];auto&c=cl[id];if(c[1]==z)swap(c[0],c[1]);
    if(c[0]!=z)throw runtime_error("watch");
    if(value(c[1])>0){j++;continue;}
    size_t i=2;while(i<c.size()&&value(c[i])<0)i++;
    if(i<c.size()){swap(c[0],c[i]);watch[key(c[0])].push_back(id);w[j]=w.back();w.pop_back();continue;}
    if(!put(c[1],id))return id;++j;
   }
  }
  return -1;
 }
 void undo(int len){while((int)trail.size()>len){int a=abs(trail.back());val[a]=0;reason[a]=-1;trail.pop_back();}head=min(head,len);}
 // Reorder under permanently fixed literals only.
 int add(vector<int> c){
  for(int v:c)if(!v||abs(v)>n)throw runtime_error("out of range");
  sort(c.begin(),c.end());c.erase(unique(c.begin(),c.end()),c.end());int id=cl.size();cl.push_back(move(c));auto&v=cl.back();
  if(conflict)return id;
  if(v.empty()){conflict=true;conflict_id=id;return id;}
  stable_partition(v.begin(),v.end(),[&](int x){return value(x)>=0;});
  if(v.size()>=2){watch[key(v[0])].push_back(id);watch[key(v[1])].push_back(id);}
  if(value(v[0])<0){conflict=true;conflict_id=id;}
  else if(v.size()==1||value(v[1])<0){if(!put(v[0],id)){conflict=true;conflict_id=id;}}
  return id;
 }
 void permanent(){if(!conflict){int id=prop();if(id>=0){conflict=true;conflict_id=id;}}}
 bool check(vector<int>const&c){
  if(conflict)return true;int k=trail.size();bool ok=false;
  for(int v:c){if(!v||abs(v)>n)throw runtime_error("bad assumption");if(!put(-v,-1)){ok=true;break;}}
  if(!ok)ok=prop()>=0;undo(k);return ok;
 }
};
int main(int ac,char**av){if(ac!=2)throw runtime_error("cnf path; proof stdin");ifstream f(av[1]);string a,b;int n,m;f>>a>>b>>n>>m;if(a!="p"||b!="cnf"||n<=0||m<=0)throw runtime_error("header");BCP S(n);
 for(int i=0;i<m;i++){vector<int>v;int x;do{if(!(f>>x))throw runtime_error("cnf eof");if(x)v.push_back(x);}while(x);S.add(v);}
 if(f>>a)throw runtime_error("cnf extra");S.permanent();string s;int read=0,take=0;
 while(getline(cin,s)){if(s.empty())continue;read++;if(s[0]=='d'||s[0]=='c')continue;stringstream st(s);vector<int>v;int x;
 do{if(!(st>>x))throw runtime_error("no terminating zero");if(x)v.push_back(x);}while(x);if(st>>a)throw runtime_error("proof extra");
 if(!S.check(v)){cerr<<"failed RUP at proof line "<<read<<endl;return 1;}S.add(v);S.permanent();take++;
 if(v.empty()){cout<<"RUP verified "<<n<<" "<<m<<" "<<take<<" "<<read<<endl;return 0;}
 }throw runtime_error("no empty clause");}

