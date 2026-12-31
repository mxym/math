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
using Mat=vector<vector<int>>;
struct Gram{
 int n,r,j0;vector<int>p,z;Mat inv,K;
 Gram(const vector<U>&G){
  n=G.size();K=Mat(n,vector<int>(n));rep(i,n)rep(j,n)K[i][j]=md((i==j?27:0)+1-9*int((G[i]>>j)&1));auto A=K;r=0;
  rep(j,n){int k=r;while(k<n&&!A[k][j])k++;if(k==n)continue;swap(A[r],A[k]);int s=A[r][j];
   for(int i=r+1;i<n;i++)if(A[i][j]){int l=A[i][j];for(int h=j;h<n;h++)A[i][h]=md(s*A[i][h]-l*A[r][h]);}
   r++;p.push_back(j);
  }
  rep(i,n)if(find(p.begin(),p.end(),i)==p.end())z.push_back(i);
  A=Mat(r,vector<int>(2*r));
  rep(i,r){rep(j,r)A[i][j]=K[p[i]][p[j]];A[i][i+r]=1;}
  static int modinv[]={0,1,4,5,2,3,6};
  rep(j,r){int k=j;while(k<r&&!A[k][j])k++;if(k==r)abort();swap(A[j],A[k]);
   int f=modinv[A[j][j]];for(int h=j;h<2*r;h++)A[j][h]=A[j][h]*f%7;
   rep(i,r)if(i!=j&&A[i][j]){int t=A[i][j];for(int h=j;h<2*r;h++)A[i][h]=md(A[i][h]-t*A[j][h]);}
  }
  inv=Mat(r,vector<int>(r));rep(i,r)rep(j,r)inv[i][j]=A[i][j+r];
 }
 struct V{int a[60],b[60],c[10];};
 V lift(U m){V v{};rep(j,r)v.b[j]=md(1-9*int((m>>p[j])&1));
  rep(i,r){int t=0;rep(j,r)t+=v.b[j]*inv[j][i];v.a[i]=md(t);}
  rep(i,z.size()){int t=1-9*int((m>>z[i])&1);rep(j,r)t-=v.a[j]*K[p[j]][z[i]];v.c[i]=md(t);}
  return v;}
 int pred(const V&a,const V&b){int t=0;rep(i,r)t+=a.a[i]*b.b[i];return md(t);}
};
struct Star{array<U,4>mask;array<unsigned,4>ed;array<Gram::V,4>v;};
bool valid(const vector<U>&G){
 rep(i,G.size())for(int j=0;j<i;j++)
 if(pc(G[i]&G[j])+((G[i]>>j)&1)>2)return false;
 return true;
}
vector<Star> stars(const vector<U>&G,int i,Gram& gram){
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
   if(valid(Y)){Star s;s.mask=ms;rep(i,4){s.ed[i]=Y[n+i]>>n;s.v[i]=gram.lift(ms[i]);}out.push_back(s);}return;
   }int u=L.back();L.pop_back();rep(j,L.size()){int v=L[j];auto B=L;B.erase(B.begin()+j);Y[n+u]^=1ull<<(n+v);Y[n+v]^=1ull<<(n+u);
    mat(B,Y);Y[n+u]^=1ull<<(n+v);Y[n+v]^=1ull<<(n+u);}};
  mat(L,X);
 };
 U u=1ull<<i;rec(0,{u,u,u,u});return out;
}
inline bool rr(int n,int A[20][20],int lim){int r=0;
 for(int j=0;j<n;j++){int k=r;while(k<n&&!A[k][j])k++;if(k==n)continue;if(++r>lim)return false;k==r-1?void():swap(A[k],A[r-1]);int s=A[r-1][j];for(int i=r;i<n;i++)if(A[i][j]){int f=A[i][j];for(int h=j+1;h<n;h++)A[i][h]=md(s*A[i][h]-f*A[r-1][h]);}}return true;}
struct Edge4{unsigned a[4],b[4];};
unordered_map<int,vector<Edge4>> E;
int marge(const unsigned d[4],const unsigned e[4]){int n=0;rep(i,4){if(d[i]>4||e[i]>4)return -1;n=5*n+d[i];}rep(i,4)n=5*n+e[i];return n;}
void init(){for(int m=0;m<65536;m++){Edge4 f{};unsigned a[4]{},b[4]{};rep(i,4){f.a[i]=(m>>(4*i))&15;a[i]=pc(f.a[i]);rep(j,4)if(f.a[i]>>j&1)f.b[j]|=1<<i;}rep(i,4)b[i]=pc(f.b[i]);E[marge(a,b)].push_back(f);}}
long long countpairs=0,survpairs=0;
bool test(const vector<U>&G,Gram &g,int i,int j,const vector<Star>&U0,const vector<Star>&V0){
 int n=G.size(),k=g.z.size();for(const auto&u:U0)for(const auto&v:V0){
 unsigned a[4],b[4];rep(h,4){a[h]=2-pc(u.mask[h]&G[j]);b[h]=2-pc(v.mask[h]&G[i]);}
 auto it=E.find(marge(a,b));if(it==E.end())continue;
 int A[20][20]{};array<const Gram::V*,8>s;rep(h,4){s[h]=&u.v[h];s[4+h]=&v.v[h];}
 rep(h,8){rep(l,k)A[l][k+h]=A[k+h][l]=s[h]->c[l];
 rep(l,8){A[k+h][k+l]=md(int(h==l)*27+1-g.pred(*s[h],*s[l])-9*int((h/4==l/4)&&(((h<4?u.ed[h]:v.ed[h-4])>>(l%4))&1)));}}
 vector<U>X=G;rep(h,8){U m=h<4?u.mask[h]:v.mask[h-4];rep(l,n)if((m>>l)&1)X[l]|=1ull<<(n+h);X.push_back(m|(U(h<4?u.ed[h]:v.ed[h-4])<<(n+4*(h>=4))));}
 if(!valid(X))continue;
 for(const auto &f:it->second){int B[20][20];memcpy(B,A,sizeof A);
 rep(h,4){rep(l,4)if((f.a[h]>>l)&1){auto &b0=B[k+h][k+4+l];b0=md(b0-9);B[k+4+l][k+h]=b0;}}
 countpairs++;
 bool rankok=rr(k+8,B,38-g.r);
 if(countpairs%100003==1){
  auto Z=X;rep(h,4){Z[n+h]|=U(f.a[h])<<(n+4);Z[n+h+4]|=U(f.b[h])<<n;}
  const int nn=Z.size();unsigned char H0[64][64];rep(z,nn)rep(y,nn)H0[z][y]=md(27*(z==y)+1-9*int((Z[z]>>y)&1));
  int nr=0;for(int h=0;h<nn;h++){int d=nr;while(d<nn&&!H0[d][h])d++;if(d==nn)continue;
   rep(y,nn)swap(H0[d][y],H0[nr][y]);static const unsigned char fi[]={0,1,4,5,2,3,6};
   int coef=fi[H0[nr][h]];for(int y=h;y<nn;y++)H0[nr][y]=coef*H0[nr][y]%7;
   for(int z=nr+1;z<nn;z++){int q=H0[z][h];if(q)for(int y=h;y<nn;y++)H0[z][y]=md(H0[z][y]-q*H0[nr][y]);}
   nr++;
  }
  if(rankok!=(nr<=38))abort();
 }
 if(!rankok)continue;
 rep(h,4){X[n+h]|=U(f.a[h])<<(n+4);X[n+h+4]|=U(f.b[h])<<n;}
 bool ok=valid(X);
 rep(h,4){X[n+h]^=U(f.a[h])<<(n+4);X[n+h+4]^=U(f.b[h])<<n;}
 if(ok){survpairs++;return true;}
 }
 }return false;}
int main(int argc,char**argv){init();int a,b,c,t,q=0,lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):4208;while(scanf("%d%d%d%d",&a,&b,&c,&t)==4){
 vector<U>G(38);for(auto&k:G){unsigned long long l;scanf("%llu",&l);k=l;}
 int id=q++;if(id<lo)continue;if(id>=hi)break;Gram g(G);vector<Star>ss[4];bool ok=true;rep(i,4){ss[i]=stars(G,i,g);if(!ss[i].size()){ok=false;break;}}
 int complete=0;
 if(ok){vector<tuple<int,int,int>>p;rep(i,4)for(int j=0;j<i;j++)p.emplace_back(ss[i].size()*ss[j].size(),i,j);
 sort(p.begin(),p.end());for(auto [s,i,j]:p){if(!test(G,g,i,j,ss[i],ss[j]))break;complete++;}}
 printf("%d %d %d %d %d pairs %d %d count %lld\n",id,a,b,c,t,ok,complete,countpairs);fflush(stdout);
 }}
