#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <tuple>
#include <set>
#include <map>
#include <vector>
using namespace std;using X=array<int,6>;int wt(X a,X b){int g=0;for(int i=0;i<6;i++)g+=a[i]*b[i];return 4*g%7;}
struct O{X x;int r,d,V,L,id;};int k,t,W,limit,capV,capL;vector<X>u,all;vector<int>row;vector<vector<int>>uw;vector<vector<O>>o,c;vector<int>I,F;vector<O>A;
map<array<int,9>,int> receipts; long long nodes,patterns,leaf,live; map<pair<int,int>,long long>tab;vector<vector<int>>groupPerm;
void record(int V,int L){
 vector<X> labels=u;vector<X> short8;int e8=0,e10=0,e12=0,dups=0;for(int j=0;j<k;j++){auto f=A[j];labels.push_back(f.x);e8+=f.r==8;e10+=f.r==10;e12+=f.r==12;
 if(f.r==8){X d{};for(int i=0;i<6;i++)d[i]=(f.x[i]+7-u[I[j]][i])%7;short8.push_back(d);}}
 for(int i=0;i<labels.size();i++)for(int j=0;j<i;j++)if(labels[i]==labels[j] && !(i>=t&&I[i-t]==j))dups++;
 int classes=set<X>(short8.begin(),short8.end()).size(),dotcount=0;
 for(int i=0;i<k;i++)if(A[i].r==8)for(int j=0;j<i;j++)if(A[j].r==8){
 int h=wt(A[i].x,A[j].x)+uw[I[i]][I[j]]-wt(A[i].x,u[I[j]])-wt(A[j].x,u[I[i]]);
 if(h==-2)dotcount++;}
 receipts[{V,L,e8,e10,e12,dups,classes,dotcount,t}]++;
}
void dfs(int j,int V,int L,int M,vector<int>&corn){
 nodes++;
 if(j==k){leaf++;if(V>capV||L>capL)return;int q=0;for(int z:corn)q+=z;int ss=0;for(auto &x:A)ss+=x.r;assert(ss+4*q/corn.size()==V);tab[{V,L}]++;live++;record(V,L);return;}
 int bV=V,bL=L,bM=M;vector<vector<O>>filtered(k-j);
 for(int z=j;z<k;z++){
  int av=100000,al=100000,am=100000;for(auto&f:c[z]){if(z==j&&j&&u[I[j]]==u[I[j-1]]&&f.id<A.back().id)continue;int r=0;for(auto&a:A)r+=wt(f.x,a.x);auto d=f;d.V+=r;d.L+=r;filtered[z-j].push_back(d);av=min(av,d.V);al=min(al,d.L);am=min(am,d.r+d.d);}
  bV+=av;bL+=al;bM+=am;
 }
 if(bV>capV||bL>capL||bM>capV)return;
 for(auto f:filtered[0]){
  vector<int> delta={f.d},nw=corn;bool ok=true;
  for(int y=0;y<j;y++){auto a=A[y];int h=wt(a.x,f.x)+uw[I[y]][I[j]]-wt(a.x,u[I[j]])-wt(f.x,u[I[y]]);
   if(a.r==7&&f.r==7&&abs(h)!=1&&abs(h)!=2&&abs(h)!=4){ok=false;break;}
   if(a.r==8&&f.r==8&&(abs(h)==5||abs(h)>6)){ok=false;break;}
   auto n=delta.size();for(int z=0;z<n;z++)delta.push_back(delta[z]+h);}
  if(!ok)continue;for(int z=0;z<delta.size();z++){int n=corn[z]+delta[z];if(n<W||n>limit){ok=false;break;}nw.push_back(n);}
  if(!ok)continue;A.push_back(f);dfs(j+1,V+f.V,L+f.L,M+f.r+f.d,nw);A.pop_back();
 }
}
void runmask(){vector<int> mask(t);for(int i:I)mask[i]=1;
 for(auto&p:groupPerm){vector<int>a(t);for(int i=0;i<t;i++)a[p[i]]=mask[i];if(a<mask)return;}
 F.clear();for(int i=0;i<t;i++)if(!mask[i])F.push_back(i);
 int baseV=0;for(int i=0;i<t;i++)for(int j=0;j<i;j++)baseV+=(2-mask[i])*(2-mask[j])*uw[i][j];c.clear();
 vector<array<int,3>> mins(k);
 for(int h=0;h<k;h++){int i=I[h];vector<O>one;mins[h]={999,999,999};for(auto d:o[i]){int a=0;for(int b:F)a+=wt(d.x,u[b]);d.V=d.r+d.d+row[i]+a;d.L=d.r-19+d.d+row[i];one.push_back(d);
 mins[h][0]=min(mins[h][0],d.V);mins[h][1]=min(mins[h][1],d.L);mins[h][2]=min(mins[h][2],d.r+d.d);}
 c.push_back(one);}
 array<int,3>b={baseV,W,4*W};for(auto z:mins)for(int j=0;j<3;j++)b[j]+=z[j];if(b[0]>capV||b[1]>capL||b[2]>capV)return;
 for(int i=0;i<k;i++){auto&v=c[i];v.erase(remove_if(v.begin(),v.end(),[&](O x){return b[0]-mins[i][0]+x.V>capV||b[1]-mins[i][1]+x.L>capL||b[2]-mins[i][2]+x.r+x.d>capV;}),v.end());}
 patterns++;vector<int>corn={W};dfs(0,baseV,W,4*W,corn);
}
void choose(int j){if(I.size()==k){runmask();return;}if(t-j<k-I.size())return;int e=j+1;while(e<t&&u[j]==u[e])e++;const int old=I.size(),mx=min(k-old,e-j);for(int n=0;n<=mx;n++){for(int a=e-n;a<e;a++)I.push_back(a);choose(e);I.resize(old);}}
int main(int argc,char**argv){int n;cin>>n>>t;k=atoi(argv[1]);int only=argc>2?atoi(argv[2]):-1;assert((t==14&&k==12)||(t==15&&k==9));limit=t==14?50:51;capV=t==14?225:221;capL=t==14?-11:1;
 for(int i=0;i<117649;i++){X a;int z=i;for(int &x:a)x=z%7,z/=7;if(wt(a,a)==2)all.push_back(a);}
 for(int b=0;b<n;b++){u.resize(t);for(X &a:u)for(int&g:a)cin>>g;if(only>=0&&only!=b)continue;sort(u.begin(),u.end());uw.assign(t,vector<int>(t));W=0;row.assign(t,0);
 for(int i=0;i<t;i++)for(int j=0;j<i;j++){int w=wt(u[i],u[j]);uw[i][j]=uw[j][i]=w;row[i]+=w;row[j]+=w;W+=w;}
 o.assign(t,{});for(X x:all){vector<int>g(t);int a=0;for(int j=0;j<t;j++)a+=(g[j]=wt(x,u[j]));for(int i=0;i<t;i++){int d=a-g[i]-row[i];if(d<0||W+d>limit)continue;for(int r=7;r<=18;r++)if((r+2)%7==g[i]&&!(r==7&&x==u[i]))o[i].push_back({x,r,d,0,0,(int)o[i].size()});}}
 vector<int>ms;for(auto &v:o){int a=999;for(auto x:v)a=min(a,x.r+x.d);ms.push_back(a);}sort(ms.begin(),ms.end());if(4*W+accumulate(ms.begin(),ms.begin()+k,0)>capV)continue;
 groupPerm.clear();X p={0,1,2,3,4,5};do{vector<pair<X,int>>a;for(int i=0;i<t;i++){X v;for(int z=0;z<6;z++)v[z]=u[i][p[z]];a.push_back({v,i});}sort(a.begin(),a.end());vector<int>q(t);bool ok=true;for(int i=0;i<t;i++){if(a[i].first!=u[i])ok=false;q[a[i].second]=i;}if(ok)groupPerm.push_back(q);}while(next_permutation(p.begin(),p.end()));
 nodes=patterns=leaf=live=0;tab.clear();choose(0);cout<<b<<" W "<<W<<" pat "<<patterns<<" nodes "<<nodes<<" leaf "<<leaf<<" valid "<<live;for(auto[e,c]:tab)cout<<" ["<<e.first<<","<<e.second<<"]:"<<c;cout<<endl;
 }for(auto [f,h]:receipts){for(int x:f)cerr<<x<<" ";cerr<<h<<endl;}}
