#include <algorithm>
#include <cstdlib>
#include <vector>
#include <iostream>
using namespace std;
int n,k,m,d,gs[32],path[32]; int arr[2048][2048];vector<string>C;long long leaves=0,pivfails=0;
struct Row{int i,z;};long long nodes=0;
bool valid(int z){if(__builtin_popcount((unsigned)z)>d)return false;
 int nn=0;for(int b=z;b;b&=b-1){int j=__builtin_ctz((unsigned)b);if(__builtin_popcount((unsigned)gs[j])>=d || gs[j]&(nn|z))return false;nn|=gs[j];}return true;}
bool PSD(){
 __int128 A[32][32]={};int X[32];for(int i=0;i<n;i++)X[i]=i<k?i:k+path[i];
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=i==j?7:arr[X[i]][X[j]];
 __int128 prev=1;for(int u=0;u<n;u++){int c=-1;
 for(int i=u;i<n;i++){if(A[i][i]<0)return false;if(A[i][i]==0){for(int j=u;j<n;j++)if(A[i][j])return false;}else c=i;}
 if(c<0)return true;
 if(c!=u){for(int j=u;j<n;j++)swap(A[c][j],A[u][j]);for(int i=u;i<n;i++)swap(A[i][c],A[i][u]);}
 __int128 v=A[u][u];for(int i=u+1;i<n;i++)for(int j=u+1;j<n;j++){__int128 t=A[i][j]*v-A[u][i]*A[u][j];if(t%prev)abort();A[i][j]=t/prev;}prev=v;
 }return true;}
bool dfs(vector<Row>const&p,int a){
 nodes++;if(a==n){leaves++;if(!PSD()){pivfails++;return false;}for(int i=0;i<n;i++){int v=i<k?i:k+path[i];for(int j=0;j<i;j++){int w=j<k?j:k+path[j];cout<<char(67+arr[v][w]);}}cout<<char(10);return false;}
 for(int t=0;t<(int)p.size()&&a+(int)p.size()-t>=n;t++){
  auto [i,z]=p[t];if(!valid(z))continue;gs[a]=z;for(int b=z;b;b&=b-1)gs[__builtin_ctz((unsigned)b)]^=1<<a;
  vector<Row> q;for(int l=t+1;l<(int)p.size();l++){auto [j,w]=p[l];int c=C[i][j]-'0';if(c&&valid(w|((c==2)<<a)))q.push_back({j,w|((c==2)<<a)});}
  path[a]=i;if(dfs(q,a+1))return true;
  for(int b=z;b;b&=b-1)gs[__builtin_ctz((unsigned)b)]^=1<<a;gs[a]=0;
 }return false;}
int main(){if(!(cin>>n>>k>>m)||m>1500||n!=13||k!=5)abort();d=22-n;vector<Row>p(m);
 for(int i=0;i<m;i++){cin>>p[i].z;p[i].i=i;}C.resize(m);
 for(int i=0;i<k;i++)for(int j=0;j<k;j++)cin>>arr[i][j];
 for(int i=k;i<k+m;i++){for(int j=0;j<k+m;j++){cin>>arr[i][j];if(j<k)arr[j][i]=arr[i][j];else C[i-k]+=char(48+abs(arr[i][j]));}}
 bool y=dfs(p,k);cout<<nodes<<' '<<y;cout<<' '<<leaves<<' '<<pivfails<<endl;}
