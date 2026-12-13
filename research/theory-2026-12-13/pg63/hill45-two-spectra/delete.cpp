#include <algorithm>
#include <cassert>
#include <iostream>
using namespace std;
using U=unsigned long long;
static U f[308], calls, found;
int wt(U m) {return __builtin_popcountll(m);}
void dfs(U selected,U pool,int left,int row) {
 ++calls;
 if(wt(pool)<left)return;
 U next=pool;
 for(;row<308;++row){
  int missing=2-wt(f[row]&selected);
  if(missing<=0)continue;
  next=pool&f[row];
  if(missing>left||wt(next)<missing)return;
  break;
 }
 if(!left){cout<<"S "<<selected<<"\n";++found;return;}
 while(next){
  U bit=next&-next;
  next^=bit;pool^=bit;
  dfs(selected|bit,pool,left-1,row);
 }
}
int main(){
 U chosen,pool;
 for(U& r:f)cin>>r;
 cin>>chosen>>pool;
 string junk;assert(cin&&!(cin>>junk));
 assert(wt(chosen)==2&&wt(pool)==36&&!(chosen&pool));
 sort(f,f+308,[pool](U x,U y){
  int a=wt(x&pool),b=wt(y&pool);
  return a!=b?a<b:x<y;
 });
 dfs(chosen,pool,9,0);
 cout<<"END "<<calls<<" "<<found<<"\n";
}
