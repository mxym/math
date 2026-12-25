#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;using row=array<int,10>;
int main(int ac,char**av){
 int sep=atoi(av[1]);int gn[10],J[4][3]{};vector<int> wings[4];int ord[4]={0,sep?2:1,sep?1:2,3},k=0;
 for(int i=0;i<4;i++)for(int j=0;j<(i<2?3:2);j++){gn[k]=ord[i];wings[ord[i]].push_back(k++);}
 vector<pair<array<int,1024>,row>> tr;
 array<int,4>d={0,1,2,3};do{
  bool ok=true;for(int i=0;i<4;i++)if(wings[i].size()!=wings[d[i]].size()||d[i^2]!=(d[i]^2))ok=false;if(!ok)continue;
  row base{};for(int i=0;i<4;i++)for(int j=0;j<wings[i].size();j++)base[wings[i][j]]=wings[d[i]][j];
  row p{};iota(p.begin(),p.end(),0);
  vector<row> qs(1,p);
  for(auto v:wings){vector<row> ns;for(auto q:qs){auto t=v;do{auto z=q;for(int i=0;i<t.size();i++)z[v[i]]=t[i];ns.push_back(z);}while(next_permutation(t.begin(),t.end()));}qs.swap(ns);}
  for(auto q:qs){array<int,1024> tab{};for(int m=1;m<1024;m++)tab[m]=tab[m&(m-1)]|(1<<base[q[__builtin_ctz(m)]]);tr.push_back({tab,base});}
 }while(next_permutation(d.begin(),d.end()));
 map<row,int> count;int n=0;row p;
 while(cin>>p[0]){for(int i=1;i<10;i++)cin>>p[i];row best{};best.fill(1024);
 for(int flip=0;flip<2;flip++){row a=p,b{};if(flip){a.fill(0);for(int i=0;i<10;i++)for(int j=0;j<10;j++)if(p[i]>>j&1)a[j]|=1<<i;}
 for(auto &[tab,q]:tr){for(int i=0;i<10;i++)b[q[i]]=tab[a[i]];for(auto v:wings)sort(b.begin()+v[0],b.begin()+v.back()+1);if(b<best)best=b;}
 }++count[best];++n;}
 cerr<<n<<" -> "<<count.size()<<" group "<<tr.size()<<"\n";
 for(auto &[m,v]:count){for(int x:m)cout<<x<<" ";cout<<"\n";}
}
