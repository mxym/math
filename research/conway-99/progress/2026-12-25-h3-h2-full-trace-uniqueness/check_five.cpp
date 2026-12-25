// Zhang, Yongxian. Standard C++17; 20-site physical trade feasibility.
// No graphics, external solver, floating point, or external data.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using Perm=std::array<int,5>;
using Half=std::array<unsigned,10>;
using Capacities=std::array<std::array<int,14>,20>;
struct HalfState { Capacities room{}; };
int count(unsigned x){int r=0;for(;x;x&=x-1)++r;return r;}
int main(){
  std::vector<unsigned> tags;
  for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)
    if(j!=(i^1))tags.push_back((1U<<i)|(1U<<j));
  assert(tags.size()==84);
  std::vector<Perm> perms; Perm p={0,1,2,3,4};
  do{perms.push_back(p);}while(std::next_permutation(p.begin(),p.end()));
  // Every labelled K5,5 - C10 is a simultaneous relabelling of this board.
  std::set<Half> shapes;
  for(auto& a:perms)for(auto& b:perms){
    Half h{}; for(int i=0;i<5;i++)for(int j=0;j<5;j++)
      if(j!=i && j!=(i+1)%5){int u=a[i],v=5+b[j];h[u]|=1U<<v;h[v]|=1U<<u;}
    shapes.insert(h);
  }
  assert(shapes.size()==1440);
  int charts=0,internal_both=0,complete=0,tagindex;
  while(std::cin>>tagindex){
    std::array<unsigned,20> tag{};tag[0]=tags.at(tagindex);
    for(int i=1;i<20;i++){if(!(std::cin>>tagindex))return 2;tag[i]=tags.at(tagindex);}
    assert(std::set<unsigned>(tag.begin(),tag.end()).size()==20);
    ++charts;
    // True remaining common-neighbor slots with a near label, before revealing
    // any far-far edges: its mate is the only near vertex that can use a slot.
    Capacities budget{};
    for(int v=0;v<20;v++)for(int l=0;l<14;l++)
      budget[v][l]=2-count(tag[v]&((1U<<l)|(1U<<(l^1))));
    auto states=[&](int offset){
      std::vector<HalfState> valid;
      for(auto& h:shapes){
        bool ok=true;HalfState st{budget};
        for(int i=0;i<10&&ok;i++){
          for(int j=0;j<i;j++)
            if(count(h[i]&h[j])+count(tag[offset+i]&tag[offset+j])>2){ok=false;break;}
          for(int j=0;j<10&&ok;j++)if((h[i]>>j)&1U)
            for(int l=0;l<14;l++)if((tag[offset+j]>>l)&1U)
              if(--st.room[offset+i][l]<0){ok=false;break;}
        }
        if(ok)valid.push_back(st);
      }
      return valid;
    };
    auto f=states(0),g=states(10);
    if(f.empty()||g.empty())continue;
    ++internal_both;
    bool joins=false;
    for(auto& u:f){for(auto& v:g){
      bool ok=true;
      for(int shore=0;shore<2&&ok;shore++){
        std::array<unsigned,5> allowed{};
        for(int i=0;i<5;i++)for(int j=0;j<5;j++){
          int a=5*shore+i,b=10+5*shore+j;bool avail=true;
          for(int l=0;l<14;l++){
            if(((tag[b]>>l)&1U)&&u.room[a][l]==0)avail=false;
            if(((tag[a]>>l)&1U)&&v.room[b][l]==0)avail=false;
          }
          if(avail)allowed[i]|=1U<<j;
        }
        bool matched=false;
        for(auto& m:perms){
          bool works=true;for(int i=0;i<5;i++)if(!((allowed[i]>>m[i])&1U)){works=false;break;}
          if(works){matched=true;break;}
        }
        if(!matched)ok=false;
      }
      if(ok){joins=true;break;}
    }if(joins)break;}
    if(joins)++complete;
  }
  std::cout<<"label-pair representatives: "<<charts<<"; both cubic pieces feasible: "<<internal_both
           <<"; both physical matchings feasible: "<<complete<<"\n";
  if(charts!=7776||internal_both!=4479||complete!=0)return 1;
}
