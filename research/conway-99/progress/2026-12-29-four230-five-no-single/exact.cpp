// Standard C++17. No search cutoff and no LP.  P bits encode which of TEN
// private vertices are necessarily adjacent to the odd site. Independent of
// the caller's choice of labels for the 36 odd vertices.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using U=std::uint64_t;using std::vector;
constexpr int n=36;
int pop(U a){return __builtin_popcountll(a);}
struct Star{U odd=0,priv=0;};
using D=std::array<vector<Star>,n>;
D generate(const std::string& counts){
 if(counts.size()!=32)throw std::runtime_error("length");
 std::array<int,n>s{}; int size=0;
 for(int v=0;v<32;v++){
  int k=counts[v]-'0';if(k<0||k>3||size+k>n)throw std::runtime_error("population");
  while(k--)s[size++]=v;
 }if(size!=n)throw std::runtime_error("sum");
 D d;
 for(int x=0;x<n;x++){
  std::array<U,6>pool{};
  for(int y=0;y<n;y++){int agreement=31^s[x]^s[y];
   if(agreement==0)pool[5]|=U(1)<<y;
   else if(pop(agreement)==1)pool[__builtin_ctz(agreement)]|=U(1)<<y;
  }
  // Each class has <=3 points, thus at most eight masks per cell.
  std::array<std::array<vector<U>,4>,6>choices;
  for(int i=0;i<6;i++)for(U a=pool[i];;a=(a-1)&pool[i]){choices[i][pop(a)].push_back(a);if(!a)break;}
  for(int t: {2,4,6})for(int L=0;L<32;L++){
   std::array<int,6>deg{};int left=t;bool ok=true;U priv=0;
   for(int i=0;i<5;i++){int l=(L>>i)&1;
    deg[i]=(t-4)/2+l;left-=deg[i];
    if(l)priv|=U(1)<<(2*i+((s[x]>>i)&1));
    if(deg[i]<0||deg[i]>pop(pool[i]))ok=false;
   }if(!ok||left<0||left>pop(pool[5]))continue;deg[5]=left;
   vector<U>masks{0};
   for(int i=0;i<6;i++){vector<U>out;for(U a:masks)for(U b:choices[i][deg[i]])out.push_back(a|b);masks.swap(out);}
   for(U m:masks)d[x].push_back({m,priv});
  }
 }
 return d;
}
bool agree(const Star&a,const Star&b,int x,int y){
 int adj=int((a.odd>>y)&1);
 return adj==int((b.odd>>x)&1) && pop(a.odd&b.odd)+pop(a.priv&b.priv)<=2-adj;
}
int reject(D d){
 if(std::any_of(d.begin(),d.end(),[](auto&v){return v.empty();}))return 0;
 for(int pass=1;;pass++){
  bool changed=false;
  for(int x=0;x<n;x++){
   auto&v=d[x];auto end=std::remove_if(v.begin(),v.end(),[&](const Star&a){
    for(int y=0;y<n;y++)if(x!=y && std::none_of(d[y].begin(),d[y].end(),[&](const Star&b){return agree(a,b,x,y);}))return true;
    return false;
   });
   if(end!=v.end()){v.erase(end,v.end());changed=true;if(v.empty())return pass;}
  }
  if(!changed)return -1; // retain this population; do NOT silently call it a contradiction
 }
}
int main(){
 std::string w;int n0=0,nn=0,surv=0,maxpass=0;
 while(std::getline(std::cin,w)){int r=reject(generate(w));if(!r)n0++;if(r<0){surv++;std::cerr<<"survives "<<w<<"\n";}maxpass=std::max(maxpass,r);nn++;}
 std::cout<<nn<<" inputs; "<<n0<<" empty on generation; "<<nn-n0-surv<<" forced empty by pair supports; max pass "<<maxpass<<"; "<<surv<<" retained\n";
 return nn!=56030||surv?1:0;
}
