#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;using M=uint32_t;int wt(M a){return __builtin_popcount(a);} 
int main(int ac,char**av){
 int sep=atoi(av[1]),g[10],z=0;vector<int>grp={0,sep?2:1,sep?1:2,3};for(int i=0;i<4;i++)for(int j=0;j<(i<2?3:2);j++)g[z++]=grp[i];array<M,24>c;array<int,10>p;
 while(cin>>p[0]){for(int i=1;i<10;i++)cin>>p[i];c.fill(0);
 auto ed=[&](int i,int j){c[i]|=1u<<j;c[j]|=1u<<i;};
 for(int i=0;i<10;i++){ed(i,20+g[i]);ed(i+10,20+g[i]);for(int j=0;j<10;j++)if(p[i]>>j&1)ed(i,10+j);}
 for(int i=0;i<4;i++)ed(20+i,20+(i+1)%4);
 array<M,24>sat{};bool ok=true;for(int i=0;i<24;i++)for(int j=i+1;j<24;j++){int rem=2-((c[i]>>j)&1)-wt(c[i]&c[j]);if(rem==0){sat[i]|=1u<<j;sat[j]|=1u<<i;}if(rem<0)ok=false;}
 if(!ok){cout<<"0\n";continue;}
 vector<M>side[2][5];array<M,1024> F[2];
 for(int s=0;s<2;s++)for(int m=0;m<1024;m++)if(wt(m)<=4){M f=M(m)<<(10*s),v=0;for(M l=f;l;l&=l-1)v|=sat[__builtin_ctz(l)];F[s][m]=v;if(!(f&v))side[s][wt(m)].push_back(f);}
 vector<M>cols;
 M far=0;vector<M>tm={far};for(int i=0;i<4;i++){tm.push_back(1u<<(20+i));tm.push_back((1u<<(20+i))|(1u<<(20+(i+1)%4)));}
 for(int k=0;k<=4;k++)for(M a:side[0][k])for(M b:side[1][k]){
  if(F[0][a]&b)continue;
  M m=a|b,s=F[0][a]|F[1][b>>10];for(auto t:tm){
   if((t&s)||(wt(t)==2&&k)||(wt(t)==1&&k>2))continue;
   M x=m|t;bool pass=true;for(int i=0;i<24;i++)if(wt(c[i]&x)>2-((x>>i)&1)){pass=false;break;}if(pass)cols.push_back(x);
  }
 }
 cout<<cols.size();for(M v:c)cout<<" "<<v;for(M v:cols)cout<<" "<<v;cout<<"\n";
 }}
