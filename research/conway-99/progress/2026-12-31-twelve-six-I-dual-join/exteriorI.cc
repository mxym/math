#include "geometry.hpp"
int main(int argc,char**argv){getroles(argv[1]);baseG();startKcache();for(auto &part:kr)part.erase(remove_if(part.begin(),part.end(),[](int u){return wval(u)!=-2;}),part.end());wish=stoi(argv[2]);K k{};int bn=0;while(cin>>k.a[0]){for(int i=1;i<14;i++)cin>>k.a[i];for(int&x:k.f)cin>>x;for(int&x:A)cin>>x;
 for(int i=0;i<12;i++){val[i]=tv(which[14+i]);k.n[i]=0;for(int j=0;j<14;j++)k.n[i]|=(k.f[j]>>i&1)<<j;}
 for(int j=0;j<12;j++)for(int i=0;i<12;i++)k.fc[i][j]=pc(k.n[i]&k.n[j]);for(int i=0;i<12;i++)for(int j=0;j<14;j++)k.cap[i][j]=2-(k.f[j]>>i&1)-pc(k.a[j]&k.n[i]);
 bn++;if(!shifts(k)||!prepReceipts(k)||!transfers(k)||!admitG(k)){cout<<"SKIP "<<bn<<endl;continue;}Iprep();epoch++;
 vector<tuple<int,int,int>> pts;int M=0;int up[4096]={};
 for(int m=0;m<4096;m++){int s=pc(m);if(s>6||s%2)continue;int limit=73,ok=true;
  for(int i=0;i<12;i++){if(pc(A[i]&m)+(m>>i&1)>2)ok=false;if(m>>i&1){for(int j=0;j<i;j++)if(m>>j&1)limit=min(limit,2-(A[i]>>j&1)-pc(A[i]&A[j])-k.fc[i][j]);}}
  if(!ok||limit<=0)continue;up[m]=limit;
  for(auto &op:candidates(k,m))for(int u:op.roles)pts.emplace_back(u,op.k,m);
 }
 for(int i=0;i<4096;i++)pX[i]=up[i];if(true){pts.erase(remove_if(pts.begin(),pts.end(),[&](auto o){return wval(get<0>(o))!=-2;}),pts.end());cout<<"LIVE "<<bn<<" "<<pts.size()<<endl;
  for(auto [u,km,m]:pts)cout<<u<<' '<<km<<' '<<m<<'\n';
 }else cout<<"CUT "<<bn<<" "<<pts.size()<<endl;
 }}
