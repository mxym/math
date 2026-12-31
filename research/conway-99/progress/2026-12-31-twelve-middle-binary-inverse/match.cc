#include <cstdio>
#include <vector>
#include <map>
#include <array>
#include <algorithm>
#include <cassert>
using namespace std;int pc(int a){return __builtin_popcount((unsigned)a);}
int t,k,a[6],q[6][6],mask[12],J[12],dep[12],N,qq[6][6];struct T{int p,r;};vector<int> C;vector<T> E;
bool put(int x,int m,int w){ // w=1 insert, -1 undo
 if(w==1){
 for(int i=0;i<t;i++)if(m>>i&1)for(int j=0;j<i;j++)if((m>>j&1)&&!qq[i][j])return false;
 for(int b=0;b<x;b++)if(pc(mask[b]&m)+pc(J[b]&J[x])>2-(J[x]>>b&1))return false;
 for(int b=0;b<=x;b++){int bmask=b==x?m:mask[b];for(int r=0;r<t;r++){
 int m0=pc(a[r]&bmask);for(int v=0;v<=x;v++)if(J[b]>>v&1)m0+=((v==x?m:mask[v])>>r)&1;
 if(m0>2-((bmask>>r)&1))return false;
 }}
 }
 for(int i=0;i<t;i++)if(m>>i&1)for(int j=0;j<i;j++)if(m>>j&1)qq[i][j]-=w;mask[x]=w==1?m:0;return true;
}
bool run(int n,int lb){
 if(n==N)return true;
 for(int e=lb;e<(int)E.size();e++){
  auto [u,v]=E[e];if(!put(n,u,1))continue;
  if(put(n+1,v,1)){if(run(n+2,e)){put(n+1,v,-1);put(n,u,-1);return true;}put(n+1,v,-1);}
  put(n,u,-1);
 }return false;
}
bool solve(int typ){
 for(int i=0;i<t;i++)for(int j=0;j<i;j++)qq[i][j]=q[i][j];
 fill(J,J+12,0);N=2*k-(typ==1);int st=typ?3:0;
 if(typ){J[0]=6;J[1]=J[2]=1;}
 for(int n=st;n<N;n+=2){J[n]=1<<(n+1);J[n+1]=1<<n;}
 if(!typ)return run(0,0);
 for(int s=0;s<t;s++){
  int m=((1<<t)-1)^(1<<s);if(!put(0,m,1))continue;
  for(int p=0;p<t;p++)if(s!=p&&put(1,(1<<s)|(1<<p),1)){
   for(int r=0;r<p;r++)if(r!=s&&put(2,(1<<s)|(1<<r),1)){
    if(run(3,0)){put(2,(1<<s)|(1<<r),-1);put(1,(1<<s)|(1<<p),-1);put(0,m,-1);return true;}
    put(2,(1<<s)|(1<<r),-1);
   }put(1,(1<<s)|(1<<p),-1);
  }put(0,m,-1);
 }return false;
}
int main(){
 map<vector<int>,int> memo;int d,L,ik;
 while(scanf("%d%d%d",&d,&t,&ik)==3){k=ik;for(int i=0;i<t;i++)assert(scanf("%d",&a[i])==1);for(int i=0;i<t;i++)for(int j=0;j<i;j++)assert(scanf("%d",&q[i][j])==1);
 vector<int> s{t,k};for(int i=0;i<t;i++){s.push_back(a[i]);for(int j=0;j<i;j++)s.push_back(q[i][j]);}
 auto it=memo.find(s);if(it==memo.end()){
 C.clear();for(int u=0;u<1<<t;u++)if(pc(u)==2)C.push_back(u);
 E.clear();for(int u:C)for(int v:C)if(u<v&&pc(u&v)<=1)E.push_back({u,v});
 int f=solve(0);if(t==5&&k>=2)f+=2*solve(1);
 it=memo.emplace(s,f).first;
 }printf("%d %d\n",d,it->second);
 }
 fprintf(stderr,"distinct keys %zu\n",memo.size());
}
