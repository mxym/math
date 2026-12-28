#include "gridextlib.hpp"
bool emit=false;
struct Disc {
 const vector<Col>&a;const vector<Col>&c; Mod M; int nz,r;vector<vector<int>> z,g;
 Disc(const vector<Col>&a0,const vector<Col>&c0):a(a0),c(c0),M(a0),nz(M.nf),r(M.rank),z(c0.size(),vector<int>(nz)),g(c0.size(),vector<int>(c0.size())){
 int n=c.size();for(int i=0;i<n;i++){vector<int> v(r),p(r);for(int j=0;j<r;j++)v[j]=1-9*int(c[i]>>M.ix[j]&1);
  for(int j=0;j<r;j++){int s=0;for(int k=0;k<r;k++)s+=M.f[j][r+k]*v[k];p[j]=M.mod(s);}
  for(int k=0;k<nz;k++){int s=1-9*int(c[i]>>M.free[k]&1);for(int j=0;j<r;j++)s-=p[j]*M.orig[M.ix[j]][M.free[k]];z[i][k]=M.mod(s);}
  for(int h=0;h<=i;h++){int s=1+27*(h==i);for(int j=0;j<r;j++)s-=p[j]*(1-9*int(c[h]>>M.ix[j]&1));g[i][h]=g[h][i]=M.mod(s);}
 }}
 bool ok(int q[],int mate[],int n){int n1=nz+n;if(n1>52)return true;int b[52][52]{};for(int k=0;k<n;k++){for(int h=0;h<nz;h++)b[nz+k][h]=b[h][nz+k]=z[q[k]][h];for(int j=0;j<n;j++)b[nz+k][nz+j]=M.mod(g[q[k]][q[j]]-9*int(mate[k]==j));}
 int h=0;for(int j=0;j<n1;j++){int p=h;while(p<n1&&!b[p][j])p++;if(p==n1)continue;if(h+r>=38)return false;swap(b[p],b[h]);int v=M.inv(b[h][j]);for(int i=h+1;i<n1;i++)if(b[i][j]){int s=b[i][j]*v%7;for(int x=j;x<n1;x++)b[i][x]=M.mod(b[i][x]-s*b[h][x]);}h++;}return true;}
};
vector<Col> make47(A39 const&src, vector<Col> const&ws){vector<Col>a(src.begin(),src.end());a.resize(39+ws.size());for(int j=0;j<(int)ws.size();j++){a[39+j]=ws[j]|1ULL<<(39+(j^1));for(Col x=ws[j];x;x&=x-1)a[ind(x)]|=1ULL<<(39+j);}return a;}
struct Link{vector<Col>a;vector<Col>c;vector<int> u,v;map<int,vector<int>>groups;int budget[52][52]{};long long tree=0,leaf=0,good=0,ext=0,valid=0,sc=0;int picked[4]{},mt[4]{},nn;

 bool chk51(vector<Col>const&A,vector<pair<Col,array<int,2>>>const&cc){constexpr int n=51;vector<Col> allowed;Col saturated[n]{};int deficit[n][n]{},have[n][n]{};for(int i=0;i<n;i++){deficit[i][i]=14-pop(A[i]);if(deficit[i][i]<0)return 0;for(int j=0;j<i;j++){int z=2-int(A[i]>>j&1)-pop(A[i]&A[j]);if(z<0)return 0;deficit[i][j]=deficit[j][i]=z;if(!z)saturated[i]|=1ULL<<j,saturated[j]|=1ULL<<i;}}
 Mod F(A);if(F.rank>38)return 0;valid++;Col su=0,sv=0;
 for(auto l:cc){Col old=l.first;if(old&4)continue;int k=2-pop(old>>39);if(k<0)continue;for(int m=0;m<16;m++)if(pop(m)==k){Col w=old|(Col(m)<<47);bool ok=1;for(Col t=w;t;t&=t-1){int i=ind(t);if((w&saturated[i])||pop(w&A[i])>1){ok=0;break;}}if(!ok||!F.accept(w))continue;su|=1ULL<<l.second[0];sv|=1ULL<<l.second[1]; sc++;allowed.push_back(w);for(Col t=w;t;t&=t-1){int i=ind(t);have[i][i]++;for(Col y=t&(t-1);y;y&=y-1)have[i][ind(y)]++;}
 }}
 if(pop(su)!=48||pop(sv)!=48)return 0;for(int i=0;i<n;i++)for(int j=i;j<n;j++)if(have[i][j]<deficit[i][j])return 0;if(emit){for(auto x:A)cout<<x<<" ";cout<<"|";for(auto w:allowed)cout<<" "<<w;cout<<"\n";}return true;
 }
 Link(vector<Col> const&A, vector<pair<Col,array<int,2>>>const&cc):a(A){nn=A.size();assert(nn==47);for(auto &pr:cc){if(!(pr.first&4))continue;Col w=pr.first;assert(!(w>>(39))&&pop(w>>3&4095)==1&&pop(w>>15&4095)==1);int p=ind(w>>3&4095),q=ind(w>>15&4095);groups[p].push_back(c.size());u.push_back(p);v.push_back(q);c.push_back(w);}
 for(int i=0;i<nn;i++)for(int j=0;j<nn;j++)budget[i][j]=i==j?14-pop(a[i]):2-int(a[i]>>j&1)-pop(a[i]&a[j]);
 if(groups.size()!=4)return; vector<vector<int>> vals;for(auto &e:groups)vals.push_back(e.second);Disc d(a,c);
 for(int k=1;k<=3;k++){mt[0]=k;mt[k]=0;int b=-1;for(int h=1;h<=3;h++)if(h!=k){if(b<0)b=h;else mt[h]=b,mt[b]=h;}
 function<void(int,Col)>go=[&](int dep,Col vv){if(dep==4){leaf++;vector<Col>A=a;A.resize(51);for(int j=0;j<4;j++){Col old=c[picked[j]];A[47+j]=old|(1ULL<<(47+mt[j]));for(Col x=old;x;x&=x-1)A[ind(x)]|=1ULL<<(47+j);}if(chk51(A,cc)){ext++;}return;}
 for(int h:vals[dep]){
  if(vv>>v[h]&1)continue;
  Col m=c[h];bool ok=1;
  for(Col w=m;w;w&=w-1){int i=ind(w);if(!budget[i][i]){ok=0;break;}for(Col j=w&(w-1);j;j&=j-1)if(budget[i][ind(j)]<=0){ok=0;break;}if(!ok)break;}
  for(int j=0;ok&&j<dep;j++)if(pop(m&c[picked[j]])>2-(mt[j]==dep))ok=0;
  for(int j=0;ok&&j<dep;j++){if(mt[j]!=dep)continue;for(int i=0;i<nn;i++){Col old=c[picked[j]];if(pop(a[i]&old)+int(m>>i&1)>2-int(old>>i&1)||pop(a[i]&m)+int(old>>i&1)>2-int(m>>i&1)){ok=0;break;}}}
  if(!ok)continue;picked[dep]=h;tree++;if(!d.ok(picked,mt,dep+1))continue;good++;
  auto pay=[&](int s){for(Col w=m;w;w&=w-1){int j=ind(w);budget[j][j]+=s;for(Col y=w&(w-1);y;y&=y-1)budget[j][ind(y)]+=s;}};pay(-1);go(dep+1,vv|(1ULL<<v[h]));pay(1);
 }};
 go(0,0);
 }}};
int main(int ac,char**av){emit=ac>1;ini();int k,w,x,m,b;ll u,v;A39 last{};Proj p;XGen*X=nullptr;while(cin>>k>>u>>v>>w>>x>>m>>b){auto a=make39(u,v,w,x);if(!X||last!=a){delete X;p=Proj{};p.init(a);X=new XGen(a,p);last=a;}vector<Col>wv(2*b);for(auto&h:wv)cin>>h;Test z(a,wv,*X);assert(b==4&&z.phase==2);Link L(make47(a,wv),z.CC);if(!emit)cout<<k<<" "<<L.c.size()<<" "<<L.tree<<" "<<L.good<<" "<<L.leaf<<" "<<L.valid<<" "<<L.ext<<" "<<L.sc<<"\n";}delete X;}
