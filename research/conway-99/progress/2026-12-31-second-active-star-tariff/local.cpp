#include <algorithm>
#include <cassert>
#include <cstdio>
#include <tuple>
#include <vector>
using namespace std;
int dp[94][48],nx[94][48];
int c2(int x){return x*(x-1)/2;}
int c3(int x){return x*(x-1)*(x-2)/6;}
bool check(int k,int j,int m){
 if(m>2*k||m>23||k>4*m||4*m>c3(k)-j*(k-2))return false;
 const int h=14-k,bb=168-4*m-2*(c2(h)-(7-k+j)),R=4*m,U=2*m;
 for(int r=0;r<=R;r++)for(int u=0;u<=U;u++)dp[r][u]=10000;
 dp[0][0]=0;
 for(int p=0;p<k;p++){
 int v=p<2*j;
 vector<tuple<int,int,int>> bs;
 for(int r=1;r<=min(18,m);r++)for(int u=0;u<=r;u++)
 for(int d=2;d<=min(12,k-1-v)-u;d++){
 if(d<=3*r-u&&3*r-u<=5*d&&3*r-2*u<=c2(d)-max(0,d-(k-j-1))){bs.push_back({r,u,d});break;}
 }
 for(int r=0;r<=R;r++)for(int u=0;u<=U;u++)nx[r][u]=10000;
 for(int r=0;r<=R;r++)for(int u=0;u<=U;u++)if(dp[r][u]<=bb)
 for(auto [rr,uu,d]:bs)if(r+rr<=R&&u+uu<=U)nx[r+rr][u+uu]=min(nx[r+rr][u+uu],dp[r][u]+d);
 for(int r=0;r<=R;r++)for(int u=0;u<=U;u++)dp[r][u]=nx[r][u];
 }
 return dp[R][U]<=bb;
}
int main(){for(int k=4;k<=14;k++){printf("%d:",k);for(int m=1;m<=min(23,2*k);m++){bool ok=false;for(int j=max(0,k-7);j<=k/2;j++)if(check(k,j,m))ok=true;if(ok)printf(" %d",m);}puts("");fflush(stdout);}}
