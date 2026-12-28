#include <bits/stdc++.h>
using namespace std;
using ul=uint64_t; using W=array<ul,6>; using V=array<int,3>; using C39=array<ul,39>;
static int inv7[]={0,1,4,5,2,3,6}; int md(int i){return (i%7+7)%7;} int pop(ul x){return __builtin_popcountll(x);} int ct(ul x){return __builtin_ctzll(x);}
namespace foreign{
#define main allcols_entry
#include "allcols_long.hpp"
#undef main
}
struct Three{int c; V coord[343]; unsigned char dot[343][343]{};W cuts[343][128]{},sector[7]{}; vector<array<unsigned short,343>> group;
Three(int c):c(c){for(int i=0;i<343;i++)coord[i]={i%7,(i/7)%7,i/49};for(int i=0;i<343;i++)for(int j=0;j<343;j++){auto a=coord[i],b=coord[j];dot[i][j]=md(a[0]*b[0]+a[1]*b[1]+c*a[2]*b[2]);}for(int i=0;i<343;i++){sector[dot[i][i]][i/64]|=1ULL<<(i%64);for(int j=0;j<343;j++)cuts[i][1<<dot[i][j]][j/64]|=1ULL<<(j%64);for(int m=1;m<128;m++)if(m&(m-1))for(int w=0;w<6;w++)cuts[i][m][w]=cuts[i][m&(m-1)][w]|cuts[i][m&-m][w];}
for(int a=0;a<343;a++)if(dot[a][a]==1)for(int b=0;b<343;b++)if(dot[b][b]==1&&!dot[a][b])for(int d=0;d<343;d++)if(dot[d][d]==c&&!dot[a][d]&&!dot[b][d]){array<unsigned short,343>per;for(int i=0;i<343;i++){V z;for(int j=0;j<3;j++)z[j]=md(coord[i][0]*coord[a][j]+coord[i][1]*coord[b][j]+coord[i][2]*coord[d][j]);per[i]=z[0]+7*z[1]+49*z[2];}group.push_back(per);}assert(group.size()==672);}
};
struct PSD{
 array<array<long long,39>,39> Q{};array<long long,39>u{};long long c=0;int dg,base,coef,scale=128;
 PSD(C39 a,int f,int g,int v):dg(v+f),base(f),coef(g){
  long double aug[39][78]{};int h[39][39];long long w[39][39],sw[39][39]{};
  for(int i=0;i<39;i++)for(int j=0;j<39;j++){h[i][j]=v*(i==j)+f+g*int(a[i]>>j&1);aug[i][j]=h[i][j]+(i==j?0.015625L:0.L);aug[i][j+39]=(i==j);}
  for(int i=0;i<39;i++){int b=i;for(int j=i+1;j<39;j++)if(abs(aug[j][i])>abs(aug[b][i]))b=j;assert(abs(aug[b][i])>1e-14);for(int k=0;k<78;k++)swap(aug[i][k],aug[b][k]);
   long double z=aug[i][i];for(int k=0;k<78;k++)aug[i][k]/=z;
   for(int j=0;j<39;j++)if(j!=i){z=aug[j][i];for(int k=0;k<78;k++)aug[j][k]-=z*aug[i][k];}}
  for(int i=0;i<39;i++)for(int j=0;j<39;j++){w[i][j]=llrintl(scale*aug[i][39+j]);assert(llabs(w[i][j])<=100000);}
  for(int i=0;i<39;i++)for(int j=0;j<39;j++)for(int k=0;k<39;k++)sw[i][j]+=h[i][k]*w[k][j];
  for(int i=0;i<39;i++)for(int j=0;j<39;j++){long long x=-scale*(w[j][i]+w[i][j]);for(int k=0;k<39;k++)x+=w[k][i]*sw[k][j];assert(llabs(x)<=10000000000LL);Q[i][j]=x;u[i]+=x;c+=x;}
 }
 vector<pair<long long,array<long long,39>>>tags;vector<long long>diag;
 long long val(int i,ul y)const{auto&v=tags[i];long long x=v.first;for(ul h=y;h;h&=h-1)x+=v.second[ct(h)];return x;}
 void add(ul x){array<long long,39>b;for(int i=0;i<39;i++){long long z=u[i]*base;for(ul h=x;h;h&=h-1)z+=coef*Q[i][ct(h)];b[i]=z*coef;}long long v=c*base*base;for(ul h=x;h;h&=h-1)v+=coef*base*u[ct(h)];tags.emplace_back(v,b);diag.push_back(val(tags.size()-1,x)+scale*scale*dg);}
 bool pair_ok(int i,int j,ul m,int a)const {long long u=val(i,m)+scale*scale*(base+a*coef);return (__int128)u*u<=(__int128)diag[i]*diag[j];}
 void select(vector<int>&ix){auto y=move(tags);auto z=move(diag);tags.clear();diag.clear();for(int i:ix)tags.push_back(y[i]),diag.push_back(z[i]);}
};

#include "fastprices.hpp"
int main(int ac,char**av){ios::sync_with_stdio(false);cin.tie(nullptr);foreign::ini();auto t1=make_unique<Three>(1),t3=make_unique<Three>(3);long long lim=ac>1?atoll(av[1]):100000;int q=ac>2?atoi(av[2]):14;string line;while(getline(cin,line)){istringstream is(line);int ky,w,z;long long u,v;is>>ky>>u>>v>>w>>z;if(!is)continue;auto a=foreign::make39(u,v,w,z);C39 aa;copy(a.begin(),a.end(),aa.begin());vector<array<int,39>>null;int rank=foreign::nulls(a,7,null);
cout<<ky<<" "<<u<<" "<<v<<" "<<w<<" "<<z<<" "<<rank;
if(ac>3&&rank>atoi(av[3])){cout<<" SKIP"<<endl;continue;}
foreign::projs.clear();int nz=0;int status=foreign::eval(a,8,&nz);if(status==4){cout<<" Rnot37"<<endl;continue;}if(status<3){cout<<" EMPTY"<<endl;continue;}vector<ul> m(foreign::projs.begin(),foreign::projs.end()); PSD d0(aa,1,-9,27),d1(aa,-2,11,44);vector<ul> e;for(int i=0;i<m.size();i++){d0.add(m[i]);d1.add(m[i]);if(d0.diag[i]>=0 && d1.diag[i]>=0)e.push_back(m[i]);}long long gap=0;int loops=0;bool ok=RealPrice(aa,e).solve(lim,gap,loops);if(!ok&&q==2)ok=RealPrice(aa,e,true).solve(lim,gap,loops);cout<<" "<<m.size()<<" "<<e.size()<<" "<<gap<<" "<<loops<<" "<<int(!ok)<<endl;}}
