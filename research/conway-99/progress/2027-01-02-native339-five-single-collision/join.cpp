#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <set>
#include <map>
using namespace std;
struct Role{int t,m,clr,y;};
struct Board{int i; vector<int> ks; array<int,18> g,Y;int conflict,forced; vector<Role> flu,free;};
int sg(int t){return (t<6?t:(t-6)/2)%2;}
struct Ink{int g,h,n,sign;array<int,6> anc;int col[18];vector<Role> dom[128][2];};
bool useforced=true;vector<Board> G;vector<Ink> Q;
const int perm[6]={1,0,2,4,3,5};
array<int,3> tri(const Board& g,int a,int b){
 int x=6+2*a,y=x+1;bool nx=g.g[x]&(3<<(6+2*b)),ny=g.g[y]&(3<<(6+2*b));if(nx==ny)abort();return {a,nx?x:y,ny?x:y};
}
Ink mark(int g,int ks,int rev,int mode){
 const Board& b=G[g];int a=2*(ks/3),c=1+2*(ks%3);if(rev)swap(a,c);
 Ink x;x.g=g;x.h=ks;x.n=b.ks.size();x.sign=sg(a);
 auto x0=tri(b,a,c),x1=tri(b,c,a);for(int i=0;i<3;i++)x.anc[i]=x0[i],x.anc[3+i]=x1[i];
 auto roles=mode?b.free:b.flu;
 for(auto r:roles){
  int key=(r.clr^x.sign)<<6;
  for(int i=0;i<6;i++)key|=((r.m>>x.anc[i])&1)<<i;
  if(r.t>=0)x.col[r.t]=key;
  if(find(x.anc.begin(),x.anc.end(),r.t)!=x.anc.end())continue;
  x.dom[key][0].push_back(r);if(r.t<0||r.t>=6)x.dom[key][1].push_back(r);
 }
 return x;
}
bool join(const Ink& x,const Ink& y,bool self=false){
 vector<Role> D[2][18];const Ink* a[2]={&x,&y};
 for(int k=0;k<2;k++){
  auto& f=*a[k];auto&t=*a[1-k];for(int u=0;u<18;u++){
   int h=f.col[u];int c=self?h:((h&100)|((h&9)<<1)|((h&18)>>1)); // 100=64+32+4
   auto s=find(f.anc.begin(),f.anc.end(),u);
   if(s!=f.anc.end()){
    int v=t.anc[self?(s-f.anc.begin()):perm[s-f.anc.begin()]];
    if(t.col[v]!=c)return false;
    D[k][u].push_back({v,G[t.g].g[v],0,G[t.g].Y[v]});
   }else D[k][u]=t.dom[c][u<6 && !self];
   if(useforced && G[f.g].forced && G[t.g].forced){
      auto& rr=D[k][u];int yy=G[f.g].Y[u];rr.erase(remove_if(rr.begin(),rr.end(),[&](Role r){return yy!=r.y;}),rr.end());}
   if(D[k][u].empty())return false;
  }
 }
 while(true){
 bool diff=false;
 for(int k=0;k<2;k++){
  int av[18][18]={};for(int v=0;v<18;v++)for(auto r:D[1-k][v])for(int u=0;u<18;u++)av[u][v]|=1<<(r.t==u?2:(r.m>>u&1));
  for(int u=0;u<18;u++){
   int no=0,yes=0,eq=0;for(int v=0;v<18;v++){if(!(av[u][v]&1))yes|=1<<v;if(!(av[u][v]&2))no|=1<<v;if(av[u][v]&4)eq|=1<<v;}
   auto& row=D[k][u];int was=row.size();row.erase(remove_if(row.begin(),row.end(),[&](Role r){int s=r.t<0?0:1<<r.t;return(s&~eq)||(r.m&no)||(yes&~(r.m|s));}),row.end());
   if(row.empty())return false;diff|=(int)row.size()!=was;
  }
 }
 if(!diff)break;
 }
 return true;
}
int main(int argc,char**argv){
 int mode=0,all=argc==2?atoi(argv[1]):0,start=0,stride=1;int i;
 useforced=all;while(cin>>i){Board b;b.i=i;int n;cin>>n;b.ks.resize(n);for(int&k:b.ks)cin>>k;for(int j=0;j<18;j++)cin>>b.g[j];cin>>b.conflict>>b.forced;for(int j=0;j<18;j++)cin>>b.Y[j];for(int j=0;j<18;j++){b.flu.push_back({j,b.g[j],sg(j),b.Y[j]});b.free.push_back(b.flu.back());}cin>>n;while(n--){int m,p,z;cin>>m>>z>>p;b.flu.push_back({-1,m,1^(__builtin_ctz(m&63)&1),z});if(p)b.free.push_back(b.flu.back());}G.push_back(b);}
 if(G.size()!=313)abort();
 for(int j=0;j<(int)G.size();j++)for(int k:G[j].ks)for(int r=0;r<2;r++)Q.push_back(mark(j,k,r,mode));
 for(const auto& z:Q)if(!join(z,z,true))abort();cout<<"self "<<Q.size()<<endl;map<pair<int,int>,pair<long long,long long>> tot;
 for(int j=2*start;j<(int)Q.size();j+=2*stride){auto&x=Q[j];if(x.n!=1 || (!all && G[x.g].forced))continue;
   int n=0;for(auto&y:Q){if(all && y.n!=1)continue;auto&v=tot[{x.n,y.n}];v.first++;if((!all || (!G[x.g].conflict && !G[y.g].conflict)) && join(x,y)){v.second++;n++;}}
   cout<<"row "<<G[x.g].i<<" "<<x.h<<" "<<n<<endl;
 }
 for(auto c:tot)cout<<"total "<<c.first.first<<" "<<c.first.second<<" "<<c.second.first<<" "<<c.second.second<<endl;
}

