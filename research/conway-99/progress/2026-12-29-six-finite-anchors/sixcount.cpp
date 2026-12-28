#include <array>
#include <vector>
#include <string>
#include <cstdio>
#include <algorithm>
#include <cassert>
#include <map>
using namespace std;using A=array<int,6>;using U=unsigned long long;
int dot(A x,A y){int u=0;for(int i=0;i<6;i++)u+=x[i]*y[i];return u%7;}
bool good(int t){return t>=2&&t<=5;}
vector<A> VV[7];
int main(){for(int i=1;i<117649;i++){A x;int y=i;for(int &k:x)k=y%7,y/=7;int t=0;while(!x[t])++t;if(x[t]>3)continue;VV[dot(x,x)].push_back(x);}int id=0;A a[4];while(scanf("%d",&a[0][0])==1){for(int i=0;i<4;i++)for(int j=(i?0:1);j<6;j++)if(scanf("%d",&a[i][j])!=1)return 3;vector<A> ns,fs;
 for(int k:{2,4})for(A x:VV[k]){bool ok=1;for(A y:a){if(!good(dot(x,y)))ok=0;if(k==2){bool same=1,opp=1;for(int i=0;i<6;i++){same&=x[i]==y[i];opp&=(x[i]+y[i])%7==0;}if(same||opp)ok=0;}}if(ok)(k==2?fs:ns).push_back(x);}
 int n=fs.size(),m=ns.size(),l=(m+63)/64;vector<vector<U>> words(n,vector<U>(l));int m5=0;
 for(int i=0;i<n;i++){int cnt=0;for(int j=0;j<m;j++)if(good(dot(fs[i],ns[j])))words[i][j/64]|=1ull<<(j%64),cnt++;m5=max(m5,cnt);}
 int m6=0,m6g=0;vector<vector<int>> cnts(n,vector<int>(1300));long long alls=0,gg=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++){int c=0;for(int k=0;k<l;k++)c+=__builtin_popcountll(words[i][k]&words[j][k]);m6=max(m6,c);++alls;if(good(dot(fs[i],fs[j]))){m6g=max(m6g,c);++gg;cnts[i][c]++;cnts[j][c]++;}}
 vector<int> res(14);array<int,14> deg={0,1,2,3,4,5,6,7,8,9,11,13,19,25}; // bound on minimum common count when 2+deg chosen e5/e6 candidates are all good
 for(int i=0;i<n;i++){int t=0;for(int c=m6g;c>=0;c--){t+=cnts[i][c];for(int j=0;j<int(deg.size());j++)if(t>=deg[j]+1)res[j]=max(res[j],c);}}
 printf("%d %d %d %d %d %d %lld %lld",id++,n,m,m5,m6,m6g,alls,gg);for(int v:res)printf(" %d",v);puts("");fflush(stdout);}
}
