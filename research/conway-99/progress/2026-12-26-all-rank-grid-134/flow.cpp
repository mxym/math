#include <bits/stdc++.h>
using namespace std;
using Pi=pair<int,int>; using Z=vector<int>;using C=vector<vector<Pi>>;
struct Sys{
 C col,row; Z rhs,up;int limit=512,vis=0;
 int search(Z L,Z H,Z hot){
  if(++vis>limit)return 2;
  deque<int> q(hot.begin(),hot.end());Z iq(rhs.size());for(int i:hot)iq[i]=1;
  while(!q.empty()){
   int i=q.front();q.pop_front();iq[i]=0;int l=0,h=0,g=0,z=rhs[i];
   for(auto[j,c]:row[i]){
    int x=L[j],y=H[j];if(c<0)swap(x,y);l+=c*x;h+=c*y;if(x!=y)g=gcd(g,c);}
   if(z<l||z>h||(g&&(z-l)%g))return 0;
   for(auto[j,c]:row[i]){int x=L[j],y=H[j];if(x==y)continue;
    int a,b;if(c>0)a=max(x,y-(h-z)/c),b=min(y,x+(z-l)/c);else a=max(x,y-(z-l)/-c),b=min(y,x+(h-z)/-c);
    if(a>b)return 0;if(a!=x||b!=y){L[j]=a;H[j]=b;for(auto[k,v]:col[j])if(!iq[k])q.push_back(k),iq[k]=1;}}
  }
  int j=-1;tuple<int,int,int>best(100000000,0,0);for(int t=0;t<(int)L.size();t++)if(L[t]!=H[t]){
   auto w=make_tuple(H[t]-L[t],-(int)col[t].size(),t);if(w<best)best=w,j=t;}
  if(j<0)return 1;int m=(L[j]+H[j])/2;Z hh=H;hh[j]=m;Z re;
  for(auto[i,v]:col[j])re.push_back(i);
  int a=search(L,hh,re);if(a)return a;L[j]=m+1;return search(L,H,re);
 }
};
int main(int argc,char**argv){ios::sync_with_stdio(false);cin.tie(0);int j,n,m;while(cin>>j>>n>>m){Sys s;s.limit=argc>1?atoi(argv[1]):512;s.col.resize(m);s.row.resize(n);s.rhs.resize(n);s.up.resize(m);for(auto&b:s.rhs)cin>>b;
  for(int k=0;k<m;k++){int v;cin>>s.up[k]>>v;while(v--){int i,w;cin>>i>>w;s.col[k].push_back({i,w});s.row[i].push_back({k,w});}}
  Z hot(n);iota(hot.begin(),hot.end(),0);int bal=s.search(Z(m),s.up,hot);cout<<j<<' '<<bal<<' '<<s.vis<<'\n';}
}
