#include <array>
#include <iostream>
#include <vector>
#include <map>
#include <sstream>
#include <algorithm>
using namespace std;using P=pair<int,int>;using M=array<array<int,11>,11>;int N;int rk(M a){int r=0;int inv[]={0,1,4,5,2,3,6};for(int j=0;j<N;j++){int k=r;while(k<N&&!a[k][j])++k;if(k==N)continue;swap(a[k],a[r]);for(int i=r+1;i<N;i++)if(a[i][j]){int c=a[i][j]*inv[a[r][j]]%7;for(int t=j;t<N;t++)a[i][t]=(a[i][t]+42-c*a[r][t])%7;}if(++r>6)return r;}return r;}
vector<P>n,s;M a{};vector<int>h,blk;int sr,w;long long seen;map<vector<int>,long long>ct;
void dfs(int k,int bad){if(k==(int)n.size()){int r=rk(a);++seen;if(r<=6){++ct[{sr,bad}];cout<<sr<<" "<<bad;for(int v:h)cout<<" "<<v;cout<<"\n";}return;}auto[i,j]=n[k];for(int y:{0,1,2,5}){if(y==5&&w!=2)continue;a[i][j]=a[j][i]=y;h[k]=y;dfs(k+1,bad+(y==5));}}
int main(int c,char**v){w=c>1?stoi(v[1]):0;cin>>N;blk.resize(N);for(auto&i:blk)cin>>i;for(int i=0;i<N;i++){a[i][i]=2;for(int j=0;j<i;j++)if(blk[i]&blk[j])s.push_back({j,i});else n.push_back({j,i});}sort(n.begin(),n.end());sort(s.begin(),s.end());h.assign(n.size(),0);for(auto[i,j]:s)a[i][j]=a[j][i]=4;if(w!=1){sr=-1;dfs(0,0);}else for(int k=0;k<(int)s.size();k++){sr=k;auto[i,j]=s[k];a[i][j]=a[j][i]=2;dfs(0,0);a[i][j]=a[j][i]=4;}cerr<<N<<" nonshared "<<n.size()<<" tested "<<seen;for(auto [k,vv]:ct)cerr<<" "<<k[0]<<"/"<<k[1]<<":"<<vv;cerr<<"\n";}
