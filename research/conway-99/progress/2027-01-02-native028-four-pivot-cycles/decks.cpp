#include <algorithm>
#include <array>
#include <tuple>
#include <iostream>
#include <vector>
#include <utility>
#include <cstdio>
#include <cstdlib>
using namespace std; int pc(unsigned x){return __builtin_popcount(x);} 
int main(int argc,char**argv){int twist=argc>1?atoi(argv[1]):0;
int b[8]={};for(int i=0;i<8;i++){int group=i/2,v=i%2;int j=2*group+v,k=2*((group+1)%4)+(v^(twist&&group==3));b[i]=1<<j|1<<k;}
vector<int>c;for(unsigned v=0;v<256;v++)if(pc(v)==4)c.push_back((int)v);
int sel[6]={},deg[8]={},cnt[8][8]={},cap[8][8]={};
for(int i=0;i<8;i++)for(int j=0;j<i;j++)cap[i][j]=2-((i^1)==j)-pc(b[i]&b[j]);
long long pops[5]={};
auto gen=[&](auto&& self,int k,int lo)->void{
 if(k==6){int g=0;for(int i=0;i<8;i+=2)g+=cnt[i+1][i];pops[g]++;if(argc>2){printf("%d",g);for(int j=0;j<6;j++)printf(" %d",sel[j]);puts("");}return;}
 for(int a=lo;a<(int)c.size();a++){int x=c[a];bool ok=1;for(int h=0;h<k;h++)if(pc(x&sel[h])>2)ok=0;
 for(int i=0;ok&&i<8;i++){int t=(x>>i)&1; if(deg[i]+t>3||deg[i]+t+5-k<3)ok=0;for(int j=0;t&&j<i;j++)if((x>>j&1)&&cnt[i][j]>=cap[i][j])ok=0;}
 if(!ok)continue;for(int i=0;i<8;i++)if(x>>i&1){deg[i]++;for(int j=0;j<i;j++)cnt[i][j]+=(x>>j)&1;}sel[k]=x;self(self,k+1,a+1);for(int i=0;i<8;i++)if(x>>i&1){deg[i]--;for(int j=0;j<i;j++)cnt[i][j]-=(x>>j)&1;}}
 };gen(gen,0,0);for(auto n:pops)fprintf(stderr,"%lld ",n);fprintf(stderr,"\n");}
