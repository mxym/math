#include <algorithm>
#include <array>
#include <vector>
#include <cstdio>
#include <cassert>
#include <cmath>
#include <map>
#include <numeric>
#include <string>
using namespace std;using T=array<int,3>;using C=array<int,15>;
int W[3][18],D[18][18],neg[18],sid[18][18],rowid[630],rhs0[630],ns,nr,BN[343][343],addv[343][343],mul[7][343],sh[612],skey[612],op[612],rx[612],ry[612];vector<T>t;int rhs[630];
vector<C> cols;vector<int>li,ri;
void prep(){
 for(int a=0;a<343;a++)for(int b=0;b<343;b++){
  addv[a][b]=(a%7+b%7)%7+7*((a/7%7+b/7%7)%7)+49*((a/49+b/49)%7);
  BN[a][b]=(a%7*(b%7)+a/7%7*(b/7%7)+a/49*(b/49))%7;}
 for(int j=0;j<343;j++)for(int a=1;a<7;a++)mul[a][j]=addv[mul[a-1][j]][j];
 for(auto& r:W)for(auto& x:r)assert(scanf("%d",&x)==1);for(auto& r:D)for(auto& x:r)assert(scanf("%d",&x)==1);
 int z[18];for(int i=0;i<18;i++){z[i]=W[0][i]+7*W[1][i]+49*W[2][i];}
 for(int i=0;i<18;i++){neg[i]=-1;for(int j=0;j<18;j++)if(z[j]==mul[6][z[i]])neg[i]=j;assert(neg[i]>=0);}
 for(int i=0;i<18;i++)for(int j=0;j<i;j++)if(D[i][j]){sid[i][j]=sid[j][i]=ns;rhs0[ns]=rhs0[144+ns]=D[i][j];ns++;}assert(ns==144);
 int mp[612];for(int i=0;i<18;i++)for(int j=0;j<i;j++)if(D[i][j]){
 int a=sid[i][j],b=sid[neg[i]][neg[j]];mp[a]=b;mp[144+a]=b+144;}
 for(int i=0;i<18;i++)for(int j=0;j<18;j++){rhs0[288+18*i+j]=2-(i/6==j/6);mp[288+18*i+j]=288+18*neg[i]+neg[j];}
 for(int i=0;i<612;i++)if(i<=mp[i]){rowid[i]=rowid[mp[i]]=nr;rhs[nr++]=rhs0[i]*(1+(i!=mp[i]));}
 int n;assert(scanf("%d",&n)==1&&n==612);map<T,int>ids;
 for(int j=0;j<n;j++){T v;for(int& i:v)assert(scanf("%d",&i)==1);t.push_back(v);ids[v]=j;
 for(int i:v){skey[j]=addv[skey[j]][z[i]];sh[j]+=i<6?1:i<12?3:9;}}
 for(int j=0;j<n;j++){auto v=t[j];for(int&i:v)i=neg[i];sort(v.begin(),v.end());op[j]=ids[v];assert(op[j]!=j);}
}
void init(int n,int U,int V){
 int u=n<49?1+49*(n%7):n<56?1+7*(n-49):7, v=n<49?7+49*(n/7):49;
 cols.clear();li.clear();ri.clear();vector<int>r[27][49];
 for(int j=0;j<612;j++){int s=skey[j];r[sh[j]][(7-BN[U][s])%7+7*((7-BN[V][s])%7)].push_back(j);}
 for(int i=0;i<612;i++)if(i<op[i]){int s=skey[i],key=BN[u][s]+7*BN[v][s];for(int j:r[26-sh[i]][key]){
  C c;for(int k=0;k<3;k++){c[k]=rowid[sid[t[i][k]][t[i][(k+1)%3]]];c[k+3]=rowid[144+sid[t[j][k]][t[j][(k+1)%3]]];}
  for(int a=0;a<3;a++)for(int b=0;b<3;b++)c[6+3*a+b]=rowid[288+t[i][a]*18+t[j][b]];
  cols.push_back(c);li.push_back(i);ri.push_back(min(j,op[j]));
 }}
}
int exact(const vector<int>& u,bool show){
 int n=cols.size();long long target=0,ub[3]={};for(int i=0;i<nr;i++)target+=(long long)rhs[i]*u[i];
 vector<int>a(n),h(612,-1000000000),k(612,-1000000000);for(int j=0;j<n;j++){int v=0;for(int i:cols[j])v+=u[i];a[j]=v;h[li[j]]=max(h[li[j]],v);k[ri[j]]=max(k[ri[j]],v);}
 for(int s=0;s<3;s++){auto& d=s==0?a:s==1?h:k;nth_element(d.begin(),d.begin()+30,d.end(),greater<int>());for(int j=0;j<30;j++)ub[s]+=2LL*d[j];}
 long long best=*min_element(ub,ub+3);
 if(target>best){if(show){printf("certificate %lld %lld",target,best);for(int v:u)printf(" %d",v);puts("");}return 1;}return 0;
}
int solve(int iter,bool emit){
 int n=cols.size();const int S=1<<20;vector<int>x(n,60*S/n),y=x,r(nr),deg(nr);vector<long long> raw(nr);for(auto&c:cols)for(auto i:c)deg[i]++;
 for(int k=1;k<=iter;k++){
  for(int i=0;i<nr;i++)raw[i]=rhs[i]*S;for(int j=0;j<n;j++){int v=y[j];for(auto i:cols[j])raw[i]-=v;}
  for(int i=0;i<nr;i++)r[i]=int(raw[i]/max(deg[i],1));
  if((k==2||k%32==0||k==iter)&&exact(r,emit))return k;
  const int fac=(k-1)*4096/(k+2);
  for(int j=0;j<n;j++){int g=0;for(int i:cols[j])g+=r[i];int z=min(2*S,max(0,y[j]+g/15));y[j]=z+int(((long long)(z-x[j])*fac)/4096);x[j]=z;}
 }
 return 0;
}
int main(int argc,char**argv){prep();FILE*f=fopen(argv[1],"r");int cap=atoi(argv[2]),off=atoi(argv[3]),stride=atoi(argv[4]),mx=atoi(argv[5]),n,u,v,qa=0;
 for(int c=0;fscanf(f," rep %d %d %d",&n,&u,&v)==3;c++)if(c>=off&&(c-off)%stride==0&&qa<mx){init(n,u,v);int k=solve(cap,argc>6);printf("%d %d %d %d %zu %d\n",c,n,u,v,cols.size(),k);if(++qa==mx)break;}
}
