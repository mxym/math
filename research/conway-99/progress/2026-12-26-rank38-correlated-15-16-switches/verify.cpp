#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <map>
#include <tuple>
using namespace std;using V=array<int,6>;int w(V a,V b){int z=0;for(int i=0;i<6;i++)z+=a[i]*b[i];return 4*z%7;}
struct Opt{V x;int r,dt;};int m,k,W,cap,upper;vector<V> u;vector<vector<Opt>>o;vector<int> row,position;vector<Opt> moved;long long nodes,leaf,pass;map<int,int>spec;
void go(int ix,int start,int n,int sum,vector<int>&corners){
 nodes++;if(n==k){leaf++;int v=0;for(int x:corners)v+=x;int rs=0;for(auto &b:moved)rs+=b.r;
 assert(4*v%corners.size()==0);v=4*v/corners.size()+rs;spec[v]++;if(v<=cap)pass++;return;}
 if(ix>=m||n+m-ix<k)return;
 vector<int> mns;for(int j=ix;j<m;j++){int mn=999;for(int a=(j==ix?start:0);a<o[j].size();a++)mn=min(mn,o[j][a].r+o[j][a].dt);mns.push_back(mn);}sort(mns.begin(),mns.end());
 int low=4*W+sum;for(int i=0;i<k-n;i++)low+=mns[i];if(low>cap)return;
 bool same= ix+1<m&&u[ix+1]==u[ix];for(int a=start;a<o[ix].size();a++){
  auto z=o[ix][a];if(4*W+sum+z.r+z.dt+7*(k-n-1)>cap)continue;
  vector<int> delta(1,z.dt);bool bad=false;
  for(int j=0;j<n;j++){int y=position[j];auto s=moved[j];int d=w(z.x,s.x)+w(u[ix],u[y])-w(z.x,u[y])-w(u[ix],s.x);
   
   
   int len=delta.size();for(int b=0;b<len;b++)delta.push_back(delta[b]+d);}
  if(bad)continue;
  vector<int>C=corners;for(int j=0;j<delta.size();j++){int f=corners[j]+delta[j];if(f<W||f>upper){bad=true;break;}C.push_back(f);}
  if(bad)continue;position.push_back(ix);moved.push_back(z);go(ix+1,same?a:0,n+1,sum+z.r+z.dt,C);moved.pop_back();position.pop_back();}
 // All moving entries in each repeated original label occupy a prefix, in sorted order.
 int j=ix+1;while(j<m&&u[j]==u[ix])j++;go(j,0,n,sum,corners);
}
int main(int argc,char**av){assert(argc==2);int smallest=999,kept=0;int bmax;cin>>bmax>>m;k=atoi(av[1]);cap=(m==16?212:226);upper=(m==16?46:51);vector<V>all;
 for(int j=0;j<117649;j++){V a;int z=j;for(int &s:a){s=z%7;z/=7;}if(w(a,a)==2)all.push_back(a);}
 for(int b=0;b<bmax;b++){u.assign(m,{});for(auto &x:u)for(int&i:x)cin>>i;sort(u.begin(),u.end());row.assign(m,0);W=0;for(int i=0;i<m;i++)for(int j=0;j<i;j++){int a=w(u[i],u[j]);row[i]+=a;row[j]+=a;W+=a;}
 o.assign(m,{});for(auto x:all){vector<int>h;int s=0;for(auto y:u){h.push_back(w(x,y));s+=h.back();}
 for(int i=0;i<m;i++){int dt=s-h[i]-row[i];if(dt<0||dt+W>upper)continue;for(int r=7;r<19;r++)if((r+2)%7==h[i]&&!(r==7&&x==u[i]))o[i].push_back({x,r,dt});}}
 vector<int> mins;for(auto &v:o){int a=999;for(auto &x:v)a=min(a,x.r+x.dt);mins.push_back(a);}sort(mins.begin(),mins.end());int low=4*W;for(int i=0;i<k;i++)low+=mins[i];smallest=min(smallest,low);if(low>cap)continue;kept++;
 for(int j=0;j<m;j++){int lo=4*W;vector<int>vv;for(int i=0;i<m;i++)if(i!=j){int a=999;for(auto &x:o[i])a=min(a,x.r+x.dt);vv.push_back(a);}sort(vv.begin(),vv.end());for(int i=0;i<k-1;i++)lo+=vv[i]; // Earlier option pruning retains true minima at every eligible position; dead positions have no effect in a live k-choice.
 auto&v=o[j];v.erase(remove_if(v.begin(),v.end(),[&](Opt x){return lo+x.r+x.dt>cap;}),v.end());}
 nodes=leaf=pass=0;spec.clear();vector<int> C={W};go(0,0,0,0,C);cout<<b<<" "<<W<<" low "<<low<<" nodes "<<nodes<<" leaf "<<leaf<<" pass "<<pass<<" minv "<<(spec.empty()?999:spec.begin()->first)<<endl;
 }cout<<"ALL "<<m<<" "<<k<<" "<<bmax<<" "<<smallest<<" "<<kept<<endl;}
