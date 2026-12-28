#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;using U=unsigned;using A=array<U,26>;using D=array<vector<U>,26>;int pc(U x){return __builtin_popcount(x);}int low(U x){return __builtin_ctz(x);}U bit(int i){return 1u<<i;}int gid;long long total=0;
bool ok(int i,U h,int j,U k){int e=h>>j&1;return e==int(k>>i&1)&&pc(h&k)<=2-e;}
void search(int step,vector<int>&L,const vector<int>&R,D d,A base){
 if(step==L.size()){for(int j:R){assert(d[j].size()==1);base[j]=d[j][0];}for(int i=0;i<26;i++)for(int j=0;j<i;j++)if(!ok(i,base[i],j,base[j]))return;
  ++total;cout<<gid;for(U v:base)cout<<" "<<v;cout<<"\n";return;}
 int k=L[step];for(U row:d[k]){bool active=true;D next=d;
  for(int j:R){auto &v=next[j];v.erase(remove_if(v.begin(),v.end(),[&](U y){return !ok(k,row,j,y);}),v.end());if(v.empty()){active=false;break;}}
  if(!active)continue;for(int u=step+1;u<L.size();u++){int j=L[u];auto &v=next[j];v.erase(remove_if(v.begin(),v.end(),[&](U y){return !ok(k,row,j,y);}),v.end());if(v.empty()){active=false;break;}}
  if(active){base[k]=row;search(step+1,L,R,move(next),base);}}
}
int main(){gid=-1;int mark[12];
 while(cin>>mark[0]){gid++;for(int i=1;i<12;i++)cin>>mark[i];U P[2]{},N[2]{};for(int t=0;t<2;t++)for(int j=0,h;j<16;j++){cin>>h;(j<8?P[t]:N[t])|=bit(h);}A b;for(auto&v:b)cin>>v;
  U both=(P[0]|N[0])&(P[1]|N[1]);vector<int> side[2];for(int k=0;k<2;k++)for(U a=(P[k]|N[k])&~both;a;a&=a-1)side[k].push_back(low(a));
  D d;bool good=true;
  for(int k=0;k<2;k++)for(int i:side[k]){int o=k^1;assert(side[o].size()==10);for(int g=0;g<(1<<side[o].size());g++){U v=b[i];for(int l=0;l<side[o].size();l++)if(g>>l&1)v|=bit(side[o][l]);
    if(pc(v&P[o])!=pc(v&N[o]))continue;bool keep=true;
    // The new outside site cannot be a third common neighbor of any pair in the other known nucleus.
    U own=v&(P[o]|N[o]);for(U a=own;a&&keep;a&=a-1)for(U c=a&(a-1);c;c&=c-1){
      int u=low(a),w=low(c);if(pc(b[u]&b[w]&~bit(i))>=2-int(b[u]>>w&1)){keep=false;break;}}
    if(!keep)continue;for(U a=both;a;a&=a-1){int j=low(a);if(!ok(i,v,j,b[j])){keep=false;break;}}
    if(keep)d[i].push_back(v);}
   if(d[i].empty())good=false;}
  if(!good)continue;stable_sort(side[0].begin(),side[0].end(),[&](int i,int j){return d[i].size()<d[j].size();});search(0,side[0],side[1],d,b);
 }cerr<<"all boards "<<total<<"\n";}
