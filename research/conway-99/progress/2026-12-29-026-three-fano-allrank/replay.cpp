#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <set>
using namespace std; using U=uint64_t;
using G=array<U,50>;int bit(U x){return __builtin_popcountll(x);} U tag(int i){return 1ULL<<i;}
using Mat=array<unsigned char,7>;
vector<Mat> all; int pts[9][2][7];U shore[9][2],ban[50];int ss[50][9],owned[50];G mandatory; long long nodes,leaves;
vector<Mat> opts[9];
bool valid(const G&g){
 int total=0;for(U row:g)total+=bit(row);if(9*total>3850)return false;
 for(int i=0;i<50;i++){
   if(bit(g[i])>14|| (g[i]&ban[i]))return false;
   for(int k=0;k<9;k++)if(!ss[i][k]&&(bit(g[i]&shore[k][0])>1||bit(g[i]&shore[k][1])>1))return false;
   for(int j=i+1;j<50;j++){U z=g[i]&g[j]; if(bit(z)>2-!!(g[i]&tag(j)))return false;}
 }
 return true;
}
void add(G&g,const Mat&m,int k){
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(m[i]>>j&1){int a=pts[k][0][i],b=pts[k][1][j];g[a]|=tag(b);g[b]|=tag(a);}
}
bool close(G&g, int used) {
 G nope{};for(int a=0;a<50;a++){nope[a]=ban[a]|tag(a);for(int k=0;k<9;k++)if(used>>k&1&&ss[a][k])nope[a]|=shore[k][ss[a][k]>0?1:0]&~g[a];}
 bool change=true;
 while(change){change=false;
   for(int a=0;a<50;a++)for(int b=a+1;b<50;b++){
    U st=g[a]&g[b];int c=bit(st),adj=(g[a]>>b)&1;
    if(c>2-adj)return false;
    if(c==2&&!adj){nope[a]|=tag(b);nope[b]|=tag(a);}
    if(c==2-adj){nope[a]|=g[b]&~st;nope[b]|=g[a]&~st;}
   }
   for(int a=0;a<50;a++){
     for(int k=0;k<9;k++)if(!ss[a][k]){
      int ca[2]={bit(g[a]&shore[k][0]),bit(g[a]&shore[k][1])};if(ca[0]>1||ca[1]>1)return false;
      for(int t=0;t<2;t++)if(ca[t])nope[a]|=shore[k][t]&~g[a];
     }
   }
   for(int a=0;a<50;a++){U z=nope[a];while(z){int b=__builtin_ctzll(z);z&=z-1;nope[b]|=tag(a);}}
   for(int a=0;a<50;a++){
    if(g[a]&nope[a])return false;
    for(int k=0;k<9;k++)for(int t=0;t<2;t++){
     int curr=bit(g[a]&shore[k][t]),need=ss[a][k]?(ss[a][k]==(t?-1:1)?0:4):(g[a]&shore[k][1-t]?1:0);
     if(curr>=need)continue;
     U good=shore[k][t]&~(g[a]|nope[a]);
     if(bit(good)<need-curr)return false;
     if(bit(good)==need-curr)while(good){int b=__builtin_ctzll(good);good&=good-1;g[a]|=tag(b);g[b]|=tag(a);change=true;}
    }
   }
 }
 return valid(g);
}
vector<Mat> allm(){
 array<int,7> p={1,2,3,4,5,6,7},q;
 set<array<unsigned char,7>> orbit;vector<Mat> ans;
 do{
  array<unsigned char,7> cols;for(int j=0;j<7;j++){int x=0;for(int i=0;i<7;i++)if(bit(p[i]&(j+1))&1)x|=1<<i;cols[j]=x;}sort(cols.begin(),cols.end());if(!orbit.insert(cols).second)continue;
  do{Mat m={};for(int i=0;i<7;i++)for(int j=0;j<7;j++)m[i]|=(cols[j]>>i&1)<<j;ans.push_back(m);}while(next_permutation(cols.begin(),cols.end()));
 }while(next_permutation(p.begin(),p.end()));
 assert(orbit.size()==30&&ans.size()==151200);return ans;
}
// The sole physical assumptions on a candidate are justified in README.md.
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);all=allm();int id;
 while(cin>>id){
  for(auto& row:ss)fill(begin(row),end(row),0);fill(begin(owned),end(owned),0);fill(begin(ban),end(ban),0);mandatory={};
  for(int k=0;k<9;k++)for(int t=0;t<2;t++){shore[k][t]=0;opts[k].clear();for(int i=0;i<7;i++){int a;if(!(cin>>a))return 2;assert(a>=0&&a<50);pts[k][t][i]=a;ss[a][k]=t?-1:1;owned[a]|=1<<k;shore[k][t]|=tag(a);}}
  for(int i=0;i<50;i++)for(int j=i+1;j<50;j++){bool same=false;for(int k=0;k<9;k++)if(ss[i][k]*ss[j][k]==1)same=true;bool edge=!same&&bit(owned[i]&owned[j])>=2;
    if(same){ban[i]|=tag(j);ban[j]|=tag(i);}if(edge){mandatory[i]|=tag(j);mandatory[j]|=tag(i);}
  }
  if(!close(mandatory,0)){cout<<id<<" base-zero\n";continue;}
  for(int k=0;k<9;k++){Mat demand{},block{};for(int i=0;i<7;i++)for(int j=0;j<7;j++){
    int a=pts[k][0][i],b=pts[k][1][j];
    if(mandatory[a]&tag(b))demand[i]|=1<<j; if(ban[a]&tag(b))block[i]|=1<<j;
  }
  for(const auto&m:all){bool ok=true;for(int i=0;i<7;i++)if((m[i]&demand[i])!=demand[i]||(m[i]&block[i])){ok=false;break;} if(!ok)continue;auto v=mandatory;add(v,m,k);if(close(v,1<<k))opts[k].push_back(m);}
  }
  int usedPrefix[10]={};vector<int> order={0,1,2,3,4,5,6,7,8};sort(order.begin(),order.end(),[&](int a,int b){return opts[a].size()<opts[b].size();});
  for(int v=0;v<9;v++)usedPrefix[v+1]=usedPrefix[v]|(1<<order[v]);nodes=leaves=0;
  auto dfs=[&](auto&& self,int d,const G&g)->void{
   nodes++;if(d==9){leaves++;return;}
   const int k=order[d];for(const auto&m:opts[k]){
    bool compat=true;for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(!(m[a]>>b&1)&&(g[pts[k][0][a]]&tag(pts[k][1][b])))compat=false;if(!compat)continue;auto h=g;add(h,m,k);if(close(h,usedPrefix[d+1])) self(self,d+1,h);if(leaves)break;
   }
  };
  dfs(dfs,0,mandatory);cout<<id<<" daughters";for(int k:order)cout<<" "<<opts[k].size();cout<<" dfs "<<nodes<<" "<<leaves<<endl;
 }
}
