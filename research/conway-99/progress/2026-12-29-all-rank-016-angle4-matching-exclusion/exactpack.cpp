#include <cstdio>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <climits>
#include <deque>
using namespace std;using LL=long long;using Edge=pair<int,int>;
int n,m,ne;vector<vector<Edge>>rows,col;vector<int>rhs,L,U,mn,mx,inq;vector<pair<int,Edge>>undo;deque<int>que;LL nodes,cap=200000;int maxdep;
void sched(int r){if(!inq[r]){inq[r]=1;que.push_back(r);}}
bool setd(int j,int l,int u){l=max(l,L[j]);u=min(u,U[j]);if(l>u)return false;if(l==L[j]&&u==U[j])return true;undo.push_back({j,{L[j],U[j]}});for(auto [r,v]:col[j]){mn[r]+=(l-L[j])*v;mx[r]+=(u-U[j])*v;sched(r);}L[j]=l;U[j]=u;return true;}
void restore(unsigned sz){while(undo.size()>sz){auto [j,old]=undo.back();undo.pop_back();for(auto [r,c]:col[j]){mn[r]+=(old.first-L[j])*c;mx[r]+=(old.second-U[j])*c;}L[j]=old.first;U[j]=old.second;}while(!que.empty()){inq[que.front()]=0;que.pop_front();}}
bool prop(){while(!que.empty()){int r=que.front();que.pop_front();inq[r]=0;int sl=rhs[r]-mn[r],su=mx[r]-rhs[r];if(sl<0||(r<ne&&su<0))return false;
 for(auto [j,v]:rows[r])if(L[j]<U[j]){int l=(r<ne?U[j]-su/v:L[j]),u=L[j]+sl/v;if(!setd(j,l,u))return false;}
 }return true;}
int dfs(int dep){if(++nodes>cap)return 2;maxdep=max(maxdep,dep);if(!prop())return 0;int best=INT_MAX,brow=-1;
 for(int r=0;r<ne;r++)if(rhs[r]>mn[r]){int cnt=0;for(auto [j,v]:rows[r])cnt+=U[j]>L[j];int rr=rhs[r]-mn[r],score=cnt*16+(rr==1?0:1);if(score<best)best=score,brow=r;}
 if(brow<0)return 1;
 int x=-1,bx=INT_MIN;for(auto [j,v]:rows[brow])if(L[j]<U[j]){int s=int(col[j].size())*8-(U[j]-L[j]);if(s>bx)bx=s,x=j;}
 if(x<0)return 0;unsigned k=undo.size();int z=L[x]+1;
 if(setd(x,z,U[x])){int q=dfs(dep+1);if(q){restore(k);return q;}}restore(k);
 if(setd(x,0,z-1)){int q=dfs(dep+1);if(q){restore(k);return q;}}restore(k);return 0;}
int main(int ac,char**av){if(ac>1)cap=atoll(av[1]);while(scanf("%d%d%d",&m,&n,&ne)==3){rhs.resize(m);for(int&b:rhs)scanf("%d",&b);U.resize(n);for(int&b:U)scanf("%d",&b);L.assign(n,0);mn.assign(m,0);mx.assign(m,0);inq.assign(m,0);rows.assign(m,{});col.assign(n,{});undo.clear();que.clear();
 for(int i=0;i<m;i++){int k;scanf("%d",&k);for(int j=0;j<k;j++){int v,w;scanf("%d%d",&v,&w);if(w<=0)return 8;rows[i].push_back({v,w});col[v].push_back({i,w});mx[i]+=w*U[v];}sched(i);}
 nodes=0;maxdep=0;int res=dfs(0);printf("%d %lld %d\n",res,nodes,maxdep);fflush(stdout);}}
