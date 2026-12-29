#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
using namespace std;
constexpr int V=18,FULL=(1<<V)-1; static int wsum[1<<V][V];
int main(){
 for(int ci=0;ci<26;ci++){
  int a[V]={},cap[V][V]={}; for(int i=0;i<9;i++){int r=0;if(!(cin>>r)||r<0||r>511||__builtin_popcount((unsigned)r)!=4)return 1;a[i]=r<<9;}
  for(int i=9;i<18;i++)for(int j=0;j<9;j++)a[i]|=((a[j]>>i)&1)<<j;
  for(int i=0;i<V;i++)for(int j=0;j<V;j++)if(i!=j)cap[i][j]=2-((a[i]>>j)&1)-__builtin_popcount(unsigned(a[i]&a[j]));
  for(int s=1;s<=FULL;s++){int j=__builtin_ctz(unsigned(s));for(int i=0;i<V;i++)wsum[s][i]=wsum[s&(s-1)][i]+cap[i][j];}
  int nt=0;
  for(int s=1;s<(1<<17);s++){
   int def[V],t=0,u=0; for(int i=0;i<V;i++){bool selected=(s>>i)&1;def[i]=max(0,10-wsum[selected?s:(s^FULL)][i]);(selected?t:u)+=def[i];}
   if(max(t,u)>6)continue;
   int left=0;for(int i=0;i<9;i++)if(def[i]>0)left|=1<<i;
   int best=0;for(int p=left;;p=(p-1)&left){
    int val=0,ban=0;for(int i=0;i<9;i++)if((p>>i)&1){val+=def[i]; for(int j=9;j<V;j++)if(cap[i][j]&&((s>>i)^(s>>j))&1)ban|=1<<j;}
    for(int j=9;j<V;j++)if(!(ban>>j&1))val+=def[j];
    best=max(best,val);if(best>6||p==0)break;
   }
   if(best<=6){cout<<ci<<" "<<s<<"\n";nt++;}
  }
 }
 int extra;if(cin>>extra)return 2;
}
