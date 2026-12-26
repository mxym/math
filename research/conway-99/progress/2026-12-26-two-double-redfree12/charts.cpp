#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <numeric>
#include <vector>
using namespace std;using U=uint64_t;using R=array<U,33>;using P=vector<int>;using Z=long long;
void edge(R &r,int i,int j){r[i]|=U(1)<<j;r[j]|=U(1)<<i;}
bool valid(const R&r){for(int i=0;i<33;i++)for(int j=0;j<i;j++)if(popcount(r[i]&r[j])+int(r[i]>>j&1)>2)return false;return true;}
int main(int argc,char**argv){
 int sN,sF,sI;
 if(!(cin>>sN>>sF>>sI))return 2;
 array<int,6>part;for(auto&x:part)cin>>x;
 int L[18][18];for(auto&rr:L)for(int &v:rr)cin>>v;
 int t[18];for(int i=0;i<18;i++)t[i]=i<6?sF:sN;
 R base={};edge(base,0,1);edge(base,1,2);edge(base,0,2);
 for(int i=0;i<6;i++){
  edge(base,0,21+i);edge(base,1,27+i);edge(base,21+i,27+i);
  edge(base,3+i/2,21+i);edge(base,6+part[i],27+i);edge(base,0,9+i);edge(base,9+i,21+i);edge(base,1,15+i);edge(base,15+i,27+i);
 }
 assert(valid(base));
 vector<R> gr[4];vector<Z>co[4];
 for(int g=0;g<4;g++){P v=g==0?P{0,1,2,3,4,5}:g==3?P{0,1,2}:P{0,0,1,1,2,2};
  do{R r={};Z price=0;
   auto add=[&](int i,int j){edge(r,i+3,j+3);price+=2LL*t[i]*t[j]*(256-32*L[i][j]);};
   if(g==3){for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(j!=v[i])add(i,3+j);}
   else for(int i=0;i<6;i++){if(g==0)add(6+i,12+v[i]);else if(g==1)add(6+i,3+v[i]);else add(12+i,v[i]);}
   gr[g].push_back(r);co[g].push_back(price);
  }while(next_permutation(v.begin(),v.end()));
 }
 assert(gr[0].size()==720&&gr[1].size()==90&&gr[2].size()==90&&gr[3].size()==6);
 vector<vector<char>> ok[4][4];
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){auto&v=ok[i][j];v.resize(gr[i].size(),vector<char>(gr[j].size()));for(int a=0;a<int(gr[i].size());a++)for(int b=0;b<int(gr[j].size());b++){
  R m=base;for(int k=0;k<33;k++)m[k]|=gr[i][a][k]|gr[j][b][k];v[a][b]=valid(m);
 }}
 vector<array<vector<int>,4>> action;
 array<int,6> h={0,1,2,3,4,5};map<R,int>loc[4];for(int i=0;i<4;i++)for(int j=0;j<int(gr[i].size());j++)loc[i][gr[i][j]]=j;
 do{
  int u[3]={-1,-1,-1},v[3]={-1,-1,-1};bool y=true;
  for(int i=0;i<6;i++){
   if((u[i/2]>=0&&u[i/2]!=h[i]/2)||(v[part[i]]>=0&&v[part[i]]!=part[h[i]]))y=false;
   u[i/2]=h[i]/2;v[part[i]]=part[h[i]];}if(!y)continue;
  int phi[33]={0,1,2};for(int i=0;i<3;i++){phi[3+i]=3+u[i];phi[6+i]=6+v[i];}
  for(int i=0;i<6;i++)for(int g:{9,15,21,27})phi[g+i]=g+h[i];
  array<vector<int>,4> perms;
  for(int i=0;i<4;i++)for(R z:gr[i]){R t={};for(int j=0;j<33;j++)for(U w=z[j];w;w&=w-1)t[phi[j]]|=U(1)<<phi[countr_zero(w)];perms[i].push_back(loc[i].at(t));}action.push_back(move(perms));
 }while(next_permutation(h.begin(),h.end()));
 long long representatives=0,mass=0;
 Z ans=-(1LL<<60),num=0;
 
 for(int a=0;a<720;a++){
  vector<int>stab;bool good=true;
  for(int i=0;i<int(action.size());i++){
   if(action[i][0][a]<a){good=false;break;}
   if(action[i][0][a]==a)stab.push_back(i);}
  if(!good)continue;
  for(int b=0;b<90;b++)if(ok[0][1][a][b]){
   vector<int>st2;bool good=true;for(int i:stab){if(action[i][1][b]<b){good=false;break;}if(action[i][1][b]==b)st2.push_back(i);}if(!good)continue;
   for(int c=0;c<90;c++)if(ok[0][2][a][c]&&ok[1][2][b][c]){
    vector<int>st3;bool good=true;for(int i:st2){if(action[i][2][c]<c){good=false;break;}if(action[i][2][c]==c)st3.push_back(i);}if(!good)continue;
    for(int d=0;d<6;d++)if(ok[0][3][a][d]&&ok[1][3][b][d]&&ok[2][3][c][d]){
     int aut=0;bool ok=true;for(int i:st3){if(action[i][3][d]<d){ok=false;break;}aut+=action[i][3][d]==d;}if(!ok)continue;
     assert(aut&&action.size()%aut==0);auto mult=action.size()/aut;num+=mult;
     R m=base;for(int i=0;i<33;i++)m[i]|=gr[0][a][i]|gr[1][b][i]|gr[2][c][i]|gr[3][d][i];
     if(!valid(m))continue;
     mass+=mult;representatives++;if(argc>1){cout<<a<<" "<<b<<" "<<c<<" "<<d;for(U w:m)cout<<" "<<w;cout<<"\n";}
   }}
  }
 }
 cerr<<"action "<<action.size()<<" pairwise raw "<<num<<" full raw "<<mass<<" actual-core candidates "<<representatives<<endl;
}
