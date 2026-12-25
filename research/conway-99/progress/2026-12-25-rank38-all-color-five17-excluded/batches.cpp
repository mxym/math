#include <algorithm>
#include <array>
#include <cassert>
#include <functional>
#include <iostream>
#include <vector>
#include <utility>
#ifdef NDEBUG
#error Assertions must be enabled for certificate replay
#endif
using namespace std;using A=array<int,6>;int unique7=0;struct T{int co,r;A v;};int W(A a,A b){int r=0;for(int i=0;i<6;i++)r+=a[i]*b[i];return 4*r%7;}
int s,F,sc=203;vector<A>u;vector<vector<T>>v;vector<vector<vector<vector<int>>>>pairc;vector<int>sel,order;vector<vector<int>>single;vector<int>baseg;long long nodes;
vector<A>original; long long totalsL[400][2]{};long long totals[204][6][6]{};
void scan(int total){
 int native=0,parallel=0;for(int j=0;j<s;j++){A a=u[j],b=v[j][sel[j]].v;bool eq=a==b,op=true;for(int i=0;i<6;i++)if((a[i]+b[i])%7)op=false;native+=eq;parallel+=eq||op;}
 auto all22=original;for(int j=0;j<s;j++)all22.push_back(v[j][sel[j]].v);assert(all22.size()==22);int L=0;
for(int j=0;j<22;j++)for(int i=0;i<j;i++)L+=W(all22[i],all22[j]);
for(int j=0;j<s;j++)L+=(v[j][sel[j]].r-19)-W(u[j],v[j][sel[j]].v);
int n7=0;for(int j=0;j<s;j++)n7+=v[j][sel[j]].r<10;L+=0;totalsL[L+100][min(1,n7)]++;
totals[total][native][parallel]++;
}
void dfs(int k,int val,int r7,vector<vector<int>>&cs){nodes++;if(k==s){scan(val);return;} vector<int>mn(s),id;int low=0;for(int j=k;j<s;j++){mn[j]=*min_element(cs[j].begin(),cs[j].end());low+=mn[j];}for(int j=k;j<s;j++)for(int l=j+1;l<s;l++)low+=baseg[j*s+l];if(val+low>sc)return;
 for(int a=0;a<v[k].size();a++)if(val+low+cs[k][a]-mn[k]<=sc){bool is=v[k][a].r<10;int nx=val+cs[k][a]+0;if(nx>sc)continue;int ml=nx;auto c=cs;for(int j=k+1;j<s;j++){
  for(int b=0;b<v[j].size();b++)c[j][b]+=pairc[k][j][a][b];ml+=*min_element(c[j].begin(),c[j].end());}for(int j=k+1;j<s;j++)for(int l=j+1;l<s;l++)ml+=baseg[j*s+l];if(ml>sc)continue;sel[k]=a;dfs(k+1,nx,r7+is,c);}
}
long long nCells=0,nStates=0,nPatterns=0;
void check(vector<A> U,vector<vector<T>>V,int initial){
 F=initial;u.clear();v.clear();vector<pair<int,int>> z;
 for(int i=0;i<s;i++) z.emplace_back(V[i].size(),i);
 sort(z.begin(),z.end());for(auto [k,i]:z){u.push_back(U[i]);v.push_back(V[i]);}
 pairc.assign(s,vector<vector<vector<int>>>(s));baseg.assign(s*s,0);for(int i=0;i<s;i++)for(int j=i+1;j<s;j++){auto &mat=pairc[i][j];mat.resize(v[i].size());int b=10000;for(int k=0;k<v[i].size();k++){for(auto &e:v[j]){int t=W(u[i],u[j])+W(u[i],e.v)+W(v[i][k].v,u[j])+W(v[i][k].v,e.v);mat[k].push_back(t);b=min(b,t);}}baseg[i*s+j]=b;}vector<vector<int>>co(s);for(int j=0;j<s;j++)for(auto &k:v[j])co[j].push_back(k.co);sel.assign(s,0);nodes=0;dfs(0,F,0,co); nCells++;nStates+=nodes;
}
int main(){int mode,t,lim,num,upper;assert(bool(cin>>mode>>t>>s>>sc>>lim>>upper>>num));assert(mode==16 && t==17 && s==5 && sc==203 && lim==41 && upper==47);unique7=true;
 vector<A> all;for(int a=0;a<117649;a++){int y=a;A z;for(int i=0;i<6;i++){z[i]=y%7;y/=7;}if(W(z,z)==2)all.push_back(z);}
 for(int b0=0;b0<num;b0++){int has;cin>>has;vector<A>X;vector<int>ng;A y;vector<array<int,3>>rec;vector<pair<int,int>> line;
  for(int j=0;j<6;j++){int a,b,d;assert(bool(cin>>a>>b>>d));rec.push_back({a,b,d});y[j]=d;for(auto z:vector<pair<int,int>>{{a,2},{b,5}}){if(!z.first)continue;A e{};e[j]=z.second;X.push_back(e);ng.push_back(z.first);line.push_back({j,z.second});}}
  if(has){X.push_back(y);ng.push_back(1);}int n=ng.size(),G[16][16]{},w0=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){G[i][j]=W(X[i],X[j]);w0+=ng[i]*ng[j]*G[i][j];}w0=(w0-2*t)/2;original.clear();for(int i=0;i<n;i++)for(int j=0;j<ng[i];j++)original.push_back(X[i]);assert(w0<=lim);vector<vector<pair<A,int>>>alt(n);
  for(A z:all){int az[16];for(int j=0;j<n;j++)az[j]=W(z,X[j]);
   for(int i=0;i<n;i++){int dd=2-az[i];for(int j=0;j<n;j++)dd+=(az[j]-G[i][j])*ng[j];if(dd<0 || dd+w0>upper)continue;
    for(int r=(mode==89?8:(unique7?7:mode));r<=25;r++){if((mode==89&&r>9)||(r==7&&z==X[i]) || (r+2)%7!=az[i])continue;alt[i].push_back({z,mode==89?0:r});break;}
   }
  }
  vector<int>ds(n),fix(n);
  function<void(int,int)> next=[&](int i,int left){if(i<n){for(int z=0;z<=min(left,ng[i]);z++){ds[i]=z;next(i+1,left-z);}return;}if(left)return;
   vector<pair<int,int>>seq(6,{-1,-1});for(int k=0;k<(int)line.size();k++){int j=line[k].first;if(line[k].second==2)seq[j].first=ds[k];else seq[j].second=ds[k];}
   for(int j=0;j<6;j++){auto [p,n0,y0]=rec[j];if(p==n0&&y0==0&&seq[j].first>seq[j].second)return;if(j&&rec[j]==rec[j-1]&&seq[j]<seq[j-1])return;}
   nPatterns++;int fixed=0;vector<int>sl;for(int k=0;k<n;k++){fix[k]=ng[k]-ds[k];for(int l=0;l<ds[k];l++)sl.push_back(k);fixed-=4*fix[k];}
   for(int j=0;j<n;j++)for(int k=0;k<n;k++)fixed+=2*fix[j]*fix[k]*G[j][k];
   vector<vector<T>> opts(s);vector<A>U;int lower=fixed;vector<int>sm;
   for(int a=0;a<s;a++){int j=sl[a];U.push_back(X[j]);int mn=100000;for(auto [z,r]:alt[j]){int c=r;for(int k=0;k<n;k++)c+=2*fix[k]*(W(z,X[k])+G[j][k]);opts[a].push_back({c,r,z});mn=min(mn,c);}if(opts[a].empty())return;sm.push_back(mn);lower+=mn;}
   for(int a=0;a<s;a++)for(int b=a+1;b<s;b++){int f=8,g=8;for(auto z:opts[a])f=min(f,W(z.v,X[sl[b]]));for(auto z:opts[b])g=min(g,W(z.v,X[sl[a]]));lower+=G[sl[a]][sl[b]]+f+g;}
   if(lower>sc)return;for(int a=0;a<s;a++){auto &z=opts[a];z.erase(remove_if(z.begin(),z.end(),[&](T x){return lower+x.co-sm[a]>sc;}),z.end());}check(U,opts,fixed);
  };next(0,s);
 }
 for(int l=0;l<400;l++)if(totalsL[l][0]||totalsL[l][1])cout<<"L "<<l-100<<" "<<totalsL[l][0]<<" "<<totalsL[l][1]<<endl;for(int t0=0;t0<=203;t0++)for(int na=0;na<=5;na++)for(int pa=na;pa<=5;pa++)if(totals[t0][na][pa])cout<<"v="<<t0<<" eq="<<na<<" parallel="<<pa<<" n="<<totals[t0][na][pa]<<endl;cout<<"PASS mode "<<mode<<", "<<num<<" native mother frames, "<<nPatterns<<" switching patterns, "<<nCells<<" retained, "<<nStates<<" exact branch nodes."<<endl;
}
