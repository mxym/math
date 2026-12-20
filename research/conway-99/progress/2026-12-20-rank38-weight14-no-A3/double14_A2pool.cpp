#include<bits/stdc++.h>
using namespace std; int pc(int x){return __builtin_popcount((unsigned)x);}
int main(){ifstream f("double14-A2forms.tsv");assert(f);int id,C[21],g[21];while(f>>id){for(auto&x:C)f>>x;for(auto&x:g)f>>x;array<int,3>P{},M{},D0{};array<int,3>e{};
 for(int j=0;j<21;j++){int k=C[j]/2;(C[j]%2?P:M)[k]|=1<<j;}
 for(int h=0;h<3;h++){int supp=(1<<21)-1-(P[h]|M[h]);for(int z=0;z<21;z++)if((P[h]|M[h])>>z&1&&pc(g[z]&supp)==4)D0[h]|=1<<z;
 int ne=0;for(int z=0;z<21;z++)if(D0[h]>>z&1)ne+=pc(g[z]&D0[h]);e[h]=ne/2;}
 int caps[21][21]{};for(int j=0;j<21;j++)for(int k=0;k<21;k++)caps[j][k]=(j==k)?14-pc(g[j]):2-((g[j]>>k)&1)-pc(g[j]&g[k]);
 vector<array<int,5>> w;
 for(int m=0;m<(1<<21);m++){int nn=pc(m);if(nn>6)continue;int t[3],d[3];bool ok=true;for(int j=0;j<3;j++){int a=pc(P[j]&m),b=pc(M[j]&m);t[j]=a-b;d[j]=a+b;}if(t[0]!=t[1]||t[1]!=t[2]||nn-min({d[0],d[1],d[2]})>4)continue;
 int ub=nn<3?78:1;for(int j=0;j<21&&ok;j++){
 if(pc(g[j]&m)+((m>>j)&1)>2){ok=false;break;}
 if(!(m>>j&1))continue;for(int k=j;k<21;k++)if(m>>k&1)ub=min(ub,caps[j][k]);}
 if(!ok||!ub)continue;array<int,5>z={m,ub,0,0,0};for(int h=0;h<3;h++){z[2+h]=int(nn-d[h]==4)*pc(D0[h]&m);if(z[2+h]+e[h]>3)ok=false;}if(ok)w.push_back(z);
 }cout<<id<<" "<<w.size()<<" "<<e[0]<<" "<<e[1]<<" "<<e[2];for(auto g0:D0)cout<<" "<<pc(g0);cout<<endl;ofstream o("double14-A2words-"+to_string(id)+".tsv");for(auto v:w){for(auto x:v)o<<x<<" ";o<<"\n";}
 }}
