#include "prop.hpp"
M rd(){string s;cin>>s;auto p=s.find(':');return M(stoull(s.substr(0,p),nullptr,16))<<64|stoull(s.substr(p+1),nullptr,16);}
int main(){int id,key,nf;while(cin>>id>>key>>nf){F.clear();while(nf--){W w;cin>>w.q>>w.cost;w.po=rd();w.ne=rd();int j=F.size();w.roots=j==0||j==2?9:j==1||j==3?34:0;
 for(int i=0;i<99;i++)w.f[i]=!!(w.po&bit(i))-!!(w.ne&bit(i));F.push_back(w);}board b;for(int i=0;i<99;i++){b.lo[i]=rd();b.hi[i]=rd();}int re=prop(b);cout<<id<<" "<<key<<" "<<re;if(!re)for(int i=0;i<99;i++){cout<<" ";pr(b.lo[i]);cout<<" ";pr(b.hi[i]);}cout<<endl;}}