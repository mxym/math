// Zhang, Yongxian. Canonical colored graph explicit transporter, 11 axes + 12 tips.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <string>
#include <vector>
#include <map>
using namespace std;
using Cell=vector<int>;using Part=vector<Cell>;using V=array<int,23>;
int edge[23][23];string word;V order;
Part refine(Part p){
 while(1){
  bool split=false;Part out;
  for(auto&cell:p){if(cell.size()==1){out.push_back(cell);continue;}
   map<string,Cell> bins;
   for(int x:cell){string k;for(auto&z:p){
     array<int,6> cnt{};for(int y:z)cnt[edge[x][y]]++;
     for(int a:cnt)k.push_back(char(a+42));
    }bins[k].push_back(x);}
   for(auto&[_,v]:bins)out.push_back(move(v));
   split|=bins.size()>1;
  }
  if(!split)return out;p=move(out);
 }
}
long long calls=0;
void canon(Part p){calls++;p=refine(p);int key=-1;for(int i=0;i<(int)p.size();i++)
 if(p[i].size()>1&&(key<0||p[i].size()<p[key].size()))key=i;
 if(key<0){string s;for(int i=0;i<23;i++)for(int j=0;j<i;j++)s.push_back('0'+edge[p[i][0]][p[j][0]]);
  if(word.empty()||s<word){word=s;for(int i=0;i<23;i++)order[i]=p[i][0];}return;}
 auto cell=p[key];for(int i=0;i<(int)cell.size();i++){bool dup=false;
  for(int j=0;j<i;j++){bool eq=true;for(int z=0;z<23;z++)if(z!=cell[i]&&z!=cell[j]&&edge[cell[i]][z]!=edge[cell[j]][z])eq=false;if(eq){dup=true;break;}}
  if(dup)continue;auto q=p;Cell v=cell;v.erase(v.begin()+i);q[key]={cell[i]};q.insert(q.begin()+key+1,move(v));canon(move(q));}
}
int main(){
 int mask[11];char g[80];int id=0;map<string,pair<int,V>> seen;
 while(scanf("%d",mask)==1){for(int i=1;i<11;i++)assert(scanf("%d",mask+i)==1);assert(scanf("%60s",g)==1);int t=0;
  for(int i=0;i<11;i++){for(int j=0;j<i;j++)edge[i][j]=edge[j][i]=1+g[t++]-'0';for(int z=0;z<12;z++)edge[i][z+11]=edge[z+11][i]=(mask[i]>>z&1)?2:0;}
  Part init(2);for(int i=0;i<23;i++)init[i>=11].push_back(i);word.clear();canon(init);
  auto [it,ins]=seen.emplace(word,make_pair(id,order));int map0[23];for(int i=0;i<23;i++)map0[order[i]]=it->second.second[i];
  printf("%d %d ",id,it->second.first);for(int z:map0)putchar('A'+z);putchar('\n');id++;
 }fprintf(stderr,"records %d representatives %zu calls %lld\n",id,seen.size(),calls);
}
