#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <set>
#include <tuple>
#include <unordered_map>
#include <vector>
using namespace std; using U=uint64_t;
#define rep(i,n) for(int i=0;i<(int)(n);i++)
#define pc(x) __builtin_popcountll(x)
int md(int x){x%=7;return x<0?x+7:x;}
struct Star{array<U,4>mask;array<unsigned,4>ed;};
bool valid(const vector<U>&G){
 rep(i,G.size())for(int j=0;j<i;j++)
 if(pc(G[i]&G[j])+((G[i]>>j)&1)>2)return false;
 return true;
}
vector<Star> stars(const vector<U>&G,int i){
 int n=G.size();U N=G[i];int need[56];
 rep(j,n)if(i!=j){need[j]=2-((N>>j)&1)-pc(N&G[j]);if(need[j]<0)return {};}
 vector<vector<array<int,4>>> ds;
 auto add=[&](vector<int>p){if(p.size()!=4)abort();sort(p.begin(),p.end());vector<array<int,4>>s;do{
 array<int,4>x;copy(p.begin(),p.end(),x.begin());s.push_back(x);
 }while(next_permutation(p.begin(),p.end()));ds.push_back(s);};
 rep(k,3){vector<int>v;int off=4+10*k+5*(i<2);rep(h,5)rep(a,need[off+h])v.push_back(off+h);add(v);}
 for(int j=34;j<n;j++)if(need[j]){vector<int>v(need[j],j);v.resize(4,-1);add(v);}
 ds[0].resize(1);set<array<U,4>>seen;vector<Star>out;
 function<void(int,array<U,4>)> rec=[&](int k,array<U,4>ms){
  if(k<ds.size()){for(const auto&x:ds[k]){auto q=ms;rep(i,4)if(x[i]!=-1)q[i]|=1ull<<x[i];rec(k+1,q);}return;}
  sort(ms.begin(),ms.end());if(!seen.insert(ms).second)return;
  vector<int>L;rep(i,4){int d=pc(N&ms[i]);if(d>1)return;if(!d)L.push_back(i);}
  if(L.size()%2)return;
  vector<U> X=G;rep(a,4){X.push_back(ms[a]);rep(j,n)if((ms[a]>>j)&1)X[j]|=1ull<<(n+a);}
  if(!valid(X))return;
  function<void(vector<int>,vector<U>&)>mat=[&](vector<int>L,vector<U>&Y){if(L.empty()){
   if(valid(Y)){Star s;s.mask=ms;rep(i,4){s.ed[i]=Y[n+i]>>n;}out.push_back(s);}return;
   }int u=L.back();L.pop_back();rep(j,L.size()){int v=L[j];auto B=L;B.erase(B.begin()+j);Y[n+u]^=1ull<<(n+v);Y[n+v]^=1ull<<(n+u);
    mat(B,Y);Y[n+u]^=1ull<<(n+v);Y[n+v]^=1ull<<(n+u);}};
  mat(L,X);
 };
 U u=1ull<<i;rec(0,{u,u,u,u});return out;
}
struct Edge4{unsigned a[4],b[4];};
unordered_map<int,vector<Edge4>> E;
int marge(const unsigned d[4],const unsigned e[4]){int n=0;rep(i,4){if(d[i]>4||e[i]>4)return -1;n=5*n+d[i];}rep(i,4)n=5*n+e[i];return n;}
void init(){for(int m=0;m<65536;m++){Edge4 f{};unsigned a[4]{},b[4]{};rep(i,4){f.a[i]=(m>>(4*i))&15;a[i]=pc(f.a[i]);rep(j,4)if(f.a[i]>>j&1)f.b[j]|=1<<i;}rep(i,4)b[i]=pc(f.b[i]);E[marge(a,b)].push_back(f);}}
long long countpairs=0,survpairs=0;
long long det_samples=0;
struct Sq{
 int p,det,n,inv[160],M[40][80],label[40];bool usable,qr[160];std::unordered_map<U, std::vector<int>> cache;
 int mod(int x) const{x%=p;return x<0?x+p:x;}
 Sq(const vector<U>&G,int i,int j,int prime):p(prime),det(1),n(0),usable(true),qr{}{
  for(int x=0;x<p;x++){qr[x*x%p]=true;for(int y=1;y<p;y++)if(x*y%p==1)inv[x]=y;}
  rep(k,G.size())if(k!=i&&k!=j)label[n++]=k;
  rep(a,n)rep(b,n){M[a][b]=mod(27*(a==b)+1-9*int((G[label[a]]>>label[b])&1));M[a][n+b]=(a==b);}
  rep(a,n){int b=a;while(b<n&&!M[b][a])b++;if(b==n){usable=false;return;}
   if(a!=b){swap(M[a],M[b]);det=p-det;}int v=M[a][a];det=det*v%p;
   for(int h=a;h<n*2;h++)M[a][h]=M[a][h]*inv[v]%p;
   rep(k,n)if(k!=a&&M[k][a]){int x=M[k][a];for(int h=a;h<2*n;h++)M[k][h]=mod(M[k][h]-x*M[a][h]);}}
 }
 const vector<int>& val(U mask){auto a=cache.find(mask);if(a!=cache.end())return a->second;
  vector<int>v(n+1);rep(i,n){int z=0;rep(j,n)z+=M[i][n+j]*(1-9*int((mask>>label[j])&1));v[i]=mod(z);v[n]+=v[i];}return cache.emplace(mask,v).first->second;}
 int proj(const vector<int>&x,U b)const{int z=x[n];rep(j,n)if(b>>label[j]&1)z-=9*x[j];return mod(z);}
 bool check(const vector<U>&X){if(!usable)return true;
  int a[8][8],m=X.size()-8;rep(i,8){const auto&v=val(X[m+i]&((1ull<<m)-1));for(int j=0;j<=i;j++)a[i][j]=a[j][i]=mod(27*(i==j)+1-9*int((X[m+i]>>(m+j))&1)-proj(v,X[m+j]));}
  int d=det;rep(i,8){int j=i;while(j<8&&!a[j][i])j++;if(j==8)return true;
   if(i!=j){swap(a[i],a[j]);d=p-d;}int g=a[i][i];d=d*g%p;
   for(int z=i+1;z<8;z++)if(a[z][i]){int v=a[z][i]*inv[g]%p;for(int h=i+1;h<8;h++)a[z][h]=mod(a[z][h]-v*a[i][h]);}}
  if(++det_samples%65537==1){int m0=0,ids[44];rep(i0,n)ids[m0++]=label[i0];rep(i0,8)ids[m0++]=m+i0;if(m0!=44)abort();int aa[44][44];
   rep(ii,44)rep(jj,44)aa[ii][jj]=mod(27*(ii==jj)+1-9*int(X[ids[ii]]>>ids[jj]&1));int exact=1;
   rep(ii,44){int jj=ii;while(jj<44&&!aa[jj][ii])jj++;if(jj==44){exact=0;break;}if(jj!=ii){swap(aa[jj],aa[ii]);exact=p-exact;}
   int pivot=aa[ii][ii];exact=exact*pivot%p; for(jj=ii+1;jj<44;jj++){int v=aa[jj][ii]*inv[pivot]%p;
   for(int h=ii+1;h<44;h++)aa[jj][h]=mod(aa[jj][h]-v*aa[ii][h]);}}
   if(d!=exact)abort();}return qr[d];
 }
};

bool test(const vector<U>&G,int i,int j,const vector<Star>&U0,const vector<Star>&V0){
 vector<Sq> op;for(int p:{5,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157})op.emplace_back(G,i,j,p);
 int n=G.size();for(const auto&u:U0)for(const auto&v:V0){
 unsigned a[4],b[4];rep(h,4){a[h]=2-pc(u.mask[h]&G[j]);b[h]=2-pc(v.mask[h]&G[i]);}
 auto it=E.find(marge(a,b));if(it==E.end())continue;
 vector<U>X=G;rep(h,8){U m=h<4?u.mask[h]:v.mask[h-4];rep(l,n)if((m>>l)&1)X[l]|=1ull<<(n+h);X.push_back(m|(U(h<4?u.ed[h]:v.ed[h-4])<<(n+4*(h>=4))));}
 if(!valid(X))continue;
 for(const auto &f:it->second){countpairs++;
 rep(h,4){X[n+h]|=U(f.a[h])<<(n+4);X[n+h+4]|=U(f.b[h])<<n;}
 bool ok=valid(X);if(ok){for(auto &s:op)if(!s.check(X)){ok=false;break;}}
 rep(h,4){X[n+h]^=U(f.a[h])<<(n+4);X[n+h+4]^=U(f.b[h])<<n;}
 if(ok){survpairs++;return true;}
 }
 }return false;}
int main(int argc,char**argv){init();int a,b,c,t,q=0,lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):4208;while(scanf("%d%d%d%d",&a,&b,&c,&t)==4){
 vector<U>G(38);for(auto&k:G){unsigned long long l;scanf("%llu",&l);k=l;}
 int id=q++;if(id<lo)continue;if(id>=hi)break;vector<Star>ss[4];bool ok=true;rep(i,4){ss[i]=stars(G,i);if(!ss[i].size()){ok=false;break;}}
 int complete=0;
 if(ok){vector<tuple<int,int,int>>p;rep(i,4)for(int j=0;j<i;j++)p.emplace_back(ss[i].size()*ss[j].size(),i,j);
 sort(p.begin(),p.end());for(auto [s,i,j]:p){if(!test(G,i,j,ss[i],ss[j]))break;complete++;}}
 printf("%d %d %d %d %d pairs %d %d count %lld\n",id,a,b,c,t,ok,complete,countpairs);fflush(stdout);
 }}

