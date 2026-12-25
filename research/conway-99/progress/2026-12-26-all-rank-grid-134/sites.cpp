#include <bits/stdc++.h>
using namespace std;using Z=array<int,3>;using G=array<Z,3>;using Quad=array<Z,4>;using Board=array<Quad,21>;using Y=array<int,6>;
Z W[21];int t1[21],t2[21];int nF;Z F[22];int dot(Z a,Z b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
int deg(int t,Z x,int p){if(t>=21)return 2*(t1[p]==t-21||t2[p]==t-21);int base=t==p?2:(t1[t]!=t1[p]&&t1[t]!=t2[p]&&t2[t]!=t1[p]&&t2[t]!=t2[p]);return base-dot(W[p],x);}
using State=array<signed char,8>; // actual eigen sum and optional individual signed-shore pair = five coordinates
bool check(int t,Z x,const Board&B,int f){
 int k=(f<0)?3:5;State target{};for(int i=0;i<3;i++)target[i]=-4*x[i];
 int h=f<0?0:dot(x,F[f]);if(f>=0){target[3]=h<0?4:h>0?0:1;target[4]=h>0?4:h<0?0:1;}
 vector<vector<State>> v;for(int p=0;p<21;p++){
  int d=deg(t,x,p);if(d==0)continue;vector<State>m;int avoid=-1;if(t==p){avoid=find(B[p].begin(),B[p].end(),x)-B[p].begin();}
  for(int set=0;set<16;set++){if(__builtin_popcount((unsigned)set)!=d||(avoid>=0&&(set>>avoid&1)))continue;State y{};bool ok=1;
   for(int j=0;j<4;j++)if(set>>j&1){Z z=B[p][j];if(t<21&&!deg(p,z,t)){ok=0;break;}for(int a=0;a<3;a++)y[a]+=z[a];if(f>=0){int a=dot(z,F[f]);y[3]+=a==1;y[4]+=a==-1;}}if(ok)m.push_back(y);}
  sort(m.begin(),m.end());m.erase(unique(m.begin(),m.end()),m.end());if(m.empty())return false;v.push_back(m);
 }
 sort(v.begin(),v.end(),[](const auto&a,const auto&b){return a.size()<b.size();});int N=v.size();vector<State>hi(N+1),lo(N+1);
 for(int j=N-1;j>=0;j--)for(int a=0;a<k;a++){int zz=99,hh=-99;for(State b:v[j])zz=min<int>(zz,b[a]),hh=max<int>(hh,b[a]);lo[j][a]=zz+lo[j+1][a];hi[j][a]=hh+hi[j+1][a];}
 bool allowzero=(f>=0&&h==0&&t<21);
 auto bare=[&](State w,int j){for(int a=0;a<k;a++)if(w[a]<lo[j][a]||w[a]>hi[j][a])return false;return true;};
 auto can=[&](State w,int j){if(bare(w,j))return true;if(allowzero){w[3]--;w[4]--;return bare(w,j);}return false;};
 vector<State>q{target};for(int j=0;j<N;j++){vector<State>n;for(auto a:q)for(auto z:v[j]){for(int c=0;c<k;c++)z[c]=a[c]-z[c];if(can(z,j+1))n.push_back(z);}
  if(n.empty())return false;sort(n.begin(),n.end());n.erase(unique(n.begin(),n.end()),n.end());q.swap(n);}
 return true;
}
int main(int argc,char**argv){ifstream in(argv[1]);int nb;in>>nb>>nF;if(nF<0||nF>22)return 7;for(auto&w:W)for(auto&x:w)in>>x;for(int i=0;i<nF;i++)for(auto&x:F[i])in>>x;int p=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)t1[p]=i,t2[p++]=j;int ct=0;ofstream out(string(argv[1])+".pass");
 for(int b=0;b<nb;b++){Board B;for(auto&a:B)for(auto&z:a)for(auto&x:z)in>>x;if(!in)return 5;bool ok=1;
  for(int t=0;t<28&&ok;t++){vector<Z>v;if(t<21)v=vector<Z>(B[t].begin(),B[t].end());else v.push_back(Z{});sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());for(Z z:v)for(int f=-1;f<nF&&ok;f++)ok=check(t,z,B,f);}
  if(ok)out<<b<<'\n',ct++;
 }cout<<argv[1]<<" "<<nb<<" -> "<<ct<<"\n";}
