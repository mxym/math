#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;using U=uint64_t;using R=array<U,33>;using P=vector<int>;using Z=long long;
void edge(R &r,int i,int j){r[i]|=U(1)<<j;r[j]|=U(1)<<i;}
bool valid(const R&r){for(int i=0;i<33;i++)for(int j=0;j<i;j++)if(popcount(r[i]&r[j])+int(r[i]>>j&1)>2)return false;return true;}
int main(){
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
 Z ans=-(1LL<<60),num=0;
 for(int a=0;a<720;a++)for(int d=0;d<6;d++)if(ok[0][3][a][d])for(int b=0;b<90;b++)if(ok[0][1][a][b]&&ok[1][3][b][d])for(int c=0;c<90;c++)if(ok[0][2][a][c]&&ok[1][2][b][c]&&ok[2][3][c][d]){num++;ans=max(ans,co[0][a]+co[1][b]+co[2][c]+co[3][d]);}
 assert(num);cout<<num<<" "<<ans<<"\n";
}
