#include <array>
#include <vector>
#include <algorithm>
#include <map>
#include <set>
#include <iostream>
#include <cassert>
#include <cstdint>
using namespace std; int n,k,G[9][9],inv7[]={0,1,4,5,2,3,6};vector<pair<int,int>> P,F;map<array<int,3>,int> cnt;set<uint64_t> handled;map<array<int,3>,int> canonical;
int red(vector<int>I,bool det=false){int m=I.size(),A[9][9]={};for(int i=0;i<m;i++)for(int j=0;j<m;j++)A[i][j]=G[I[i]][I[j]]%7;int r=0,d=1;for(int j=0;j<m;j++){int u=r;while(u<m&&!A[u][j])u++;if(u==m)continue;if(r!=u){for(int l=j;l<m;l++)swap(A[r][l],A[u][l]);d=(7-d)%7;}d=d*A[r][j]%7;for(int a=r+1;a<m;a++)if(A[a][j]){int t=(7-A[a][j])*inv7[A[r][j]]%7;for(int l=j;l<m;l++)A[a][l]=(A[a][l]+t*A[r][l])%7;}r++;}return det?(r==m?d:0):r;}
int residue(bool check){vector<int>I(n);for(int i=0;i<n;i++)I[i]=i;int r=red(I);if(r>6)return -2;if(r<6)return 0;for(int mask=0;mask<1<<n;mask++){if(__builtin_popcount((unsigned)mask)!=6)continue;I.clear();for(int i=0;i<n;i++)if(mask>>i&1)I.push_back(i);int d=red(I,true);if(d)return d==1||d==2||d==4?1:-1;}assert(false);return 0;}
uint64_t bits(vector<int> a){uint64_t t=0;int z=0;for(auto [i,j]:P){if(G[a[i]][a[j]]==7)t|=1ull<<z;z++;}return t;}
void orbit(int t,int e){vector<int> a(n),pa(k),end;for(int i=0;i<n;i++){a[i]=i;if(i>=2*k)end.push_back(i);}if(handled.count(bits(a)))return;for(int i=0;i<k;i++)pa[i]=i;do{for(int v=0;v<(1<<k);v++){for(int i=0;i<k;i++){a[2*i]=2*pa[i]+((v>>i)&1);a[2*i+1]=a[2*i]^1;}do{copy(end.begin(),end.end(),a.begin()+2*k);handled.insert(bits(a));}while(next_permutation(end.begin(),end.end()));}}while(next_permutation(pa.begin(),pa.end()));canonical[{k,e,t}]++;}
void step(int e,int j,int maxE){int t=residue(true);cnt[{k,e,t}]++;if(n==8&&t>=-1)orbit(t,e);if(e==maxE)return;for(int a=j;a<(int)F.size();a++){auto [i,l]=F[a];G[i][l]=G[l][i]=7;step(e+1,a+1,maxE);G[i][l]=G[l][i]=8;}}
int main(){for(int m:{8,9}){n=m;cnt.clear();canonical.clear();P.clear();for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)P.push_back({i,j});int bound=-1000;for(int h=2;h<=8;h++)bound=max(bound,(8*h+13)*n-3*n*n-6*h*(h+1)-48);for(k=0;k<=n/2;k++){if(4*k<bound)continue;handled.clear();F.clear();for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=i==j?18:8;for(int i=0;i<k;i++)G[2*i][2*i+1]=G[2*i+1][2*i]=10;for(auto [i,j]:P)if(G[i][j]!=10)F.push_back({i,j});step(0,0,(4*k-bound)/2);}
int all=0,rf=0,ok=0;for(auto [key,v]:cnt){all+=v;if(key[2]!=-2)rf+=v;if(key[2]>=0)ok+=v;} cout<<m<<" candidates "<<all<<" rank<=6 "<<rf<<" determinant-eligible "<<ok<<"\n";
if(n==9){assert(all==248878&&rf==0);continue;}assert(all==205680&&rf==1036); int total=0;for(auto [key,v]:canonical){auto [s,e,t]=key;cout<<"matches "<<s<<" sevens "<<e<<" discrim "<<t<<" classes "<<v<<"\n";if(t>=0)total+=v;}assert(total==5);map<array<int,3>,int> accepted={{{3,4,1},1},{{4,2,1},1},{{4,6,1},3}};for(auto [key,v]:canonical)if(key[2]>=0)assert(accepted[key]==v);
}cout<<"PASS rank 38 arbitrary rooted 018 slot <=8; five residual charts at eight, not constructions\n";}

