#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
using Frame=array<array<int,16>,8>;
int R[8]={53,77,83,106,154,166,169,212},m[8][16],t[8][16][8][16],best,penalty;
long long nodes;
int pc(unsigned x){return __builtin_popcount(x);}
void walk(int row,int score,const Frame& next){
 ++nodes;
 if(row==8){best=max(best,score);return;}
 int ub=score;for(int j=row;j<8;j++)ub+=*max_element(next[j].begin(),next[j].end());
 if(ub<=best)return;
 array<int,16>ord;for(int u=0;u<16;u++)ord[u]=u;
 sort(ord.begin(),ord.end(),[&](int a,int b){return next[row][a]>next[row][b];});
 for(int u:ord){Frame ff=next;for(int j=row+1;j<8;j++)for(int v=0;v<16;v++)ff[j][v]-=penalty*t[row][u][j][v];
 walk(row+1,score+next[row][u],ff);}
}
void go(int mul,int pen,bool pairs,int expected){
 penalty=pen;best=0;nodes=0;Frame a;
 for(int i=0;i<8;i++)for(int u=0;u<16;u++){
  int h=0;m[i][u]=0;for(int j=0;j<8;j++)if(R[i]>>j&1){if(u>>h&1)m[i][u]|=1<<j;++h;}assert(h==4);
  a[i][u]=mul*pc(u);
 }
 for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){
  int s=R[i]&R[j];for(int u=0;u<16;u++)for(int v=0;v<16;v++){
   int n=pc(m[i][u]&s)+pc(m[j][v]&s);
   t[i][u][j][v]=pc(s)!=2?0:pairs?n*(n-1)/2:(n>=2);
  }}
 walk(0,0,a);assert(best==expected);cout<<mul<<"k-"<<pen<<(pairs?"P":"B")<<" <= "<<best<<"; "<<nodes<<" visited\n";
}
int main(){go(20,23,false,180);go(4,3,true,36);}

