// Residual lift check.  GCC C++17, with optional AVX512F/BW/VL and AVX2.
#ifdef NDEBUG
#error "Enable assertions for verification"
#endif
#include <bits/stdc++.h>
#if defined(__AVX512F__) && defined(__AVX512BW__) && defined(__AVX512VL__) && defined(__AVX2__) && !defined(PORTABLE)
#include <immintrin.h>
#define FAST512 1
#endif
using namespace std;
using U=uint64_t;
using V=vector<int>;
using A3=array<int,3>;
using Mat=vector<U>;
int top(U x){return 63-__builtin_clzll(x);}
int par(U x){return __builtin_parityll(x);}
int wt(U x){return __builtin_popcountll(x);}
int mul(int x,int y){
 int r=0;
 while(y){if(y&1)r^=x; y>>=1; x<<=1; if(x&32)x^=37;}
 return r;
}
int power(int x,int n){int r=1;while(n--)r=mul(r,x);return r;}
V graph(int d){V a;for(int x=0;x<32;x++)a.push_back(x+32*power(x,d));return a;}
void had(V& x){
 for(int h=1;h<1024;h*=2) for(int s=0;s<1024;s+=2*h)
  for(int i=s;i<s+h;i++){int a=x[i],b=x[i+h];x[i]=a+b;x[i+h]=a-b;}
}
int put(Mat& H,U a){
 while(a){int k=top(a);if(H[k]==0){H[k]=a;return 1;}a^=H[k];}return 0;
}
Mat kernel(Mat& H){
 Mat B;
 for(int i=0;i<H.size();i++)if(!H[i]){
  U a=1ULL<<i;
  for(int j=i+1;j<H.size();j++)if(par(a&H[j]))a^=1ULL<<j;
  B.push_back(a);
 }
 return B;
}
int image(int x,int d,int u,int t){
 int a=x&31,b=x>>5;
 while(t--){a=mul(a,a);b=mul(b,b);}
 return mul(a,u)+32*mul(b,power(u,d));
}
vector<A3> bases(int d,int e){
 vector<V> G;
 for(int t=0;t<5;t++)for(int u=1;u<=(e?1:31);u++){
  V f(1024);for(int x=0;x<1024;x++)f[x]=image(x,d,u,t); G.push_back(f);
 }
 V D(1024);for(int x:graph(d))D[x]=1;
 vector<A3> bases; set<A3> covered;
 for(int a=1;a<1024;a++){
  if(e?a!=33:D[a])continue;
  for(int b=e?1:a+1;b<1024;b++){
   int c=a^b;if(b>=c||D[b]||D[c])continue;
   A3 w={a,b,c};sort(w.begin(),w.end());
   if(!covered.insert(w).second)continue;
   bases.push_back(w);
   for(auto &f:G){A3 z={f[a],f[b],f[c]};sort(z.begin(),z.end());covered.insert(z);}
  }
 }
 assert(covered.size()==(e?481:158875));assert(bases.size()==(e?97:1025));
 return bases;
}
V mon;
U eval2[1024];
void init(){
 for(int d=0;d<=3;d++)for(int x=0;x<1024;x++)if(wt(x)==d)mon.push_back(x);
 assert(mon.size()==176);
 for(int i=0;i<1024;i++)for(int j=0;j<56;j++)if((i&mon[j])==mon[j])eval2[i]|=1ULL<<j;
}
int polar(U x){
 Mat B(10); int rank=0;
 for(int i=0;i<10;i++){
  U row=0;
  for(int j=0;j<10;j++)if(i!=j && par(x&eval2[(1<<i)|(1<<j)])!=par(x&(eval2[1<<i]^eval2[1<<j]^1)))row|=1<<j;
  rank+=put(B,row);
 }
 return rank;
}
int d,e,wi,li;
map<int,long long> stat;
int raw,valid,odd,small; U workload;
using Z=bitset<256>;
struct Grid{
 V U10; U mapQ[1024]{};int n;
 explicit Grid(const V& spec){
  for(int i=0;i<1024;i++)if(abs(spec[i])==10)U10.push_back(i);
  n=0;
  assert(U10.size()==(e?246:214));
  Z piv[176],co[176];
  for(int i=0;i<U10.size();i++){
   int x=U10[i];
   Z row;for(int j=0;j<176;j++)if((x&mon[j])==mon[j])row[j]=1;
   Z w;w[i]=1;
   for(int j=0;j<176;j++)if(row[j]){
    if(!piv[j][j]){piv[j]=row;co[j]=w;break;}
    row^=piv[j];w^=co[j];
   }
   if(row.none()){
    for(int j=0;j<=i;j++)if(w[j])mapQ[U10[j]]|=1ULL<<n;
    if(++n==64)break;
   }
  }
  assert(n>=38);
  for(int m:mon){
   U a=0;for(int x:U10)if((x&m)==m)a^=mapQ[x];
   assert(!a);
  }
 }
};
Grid* G;
U Q[56][56];
void prep(const Mat&B){
 int k=B.size();memset(Q,0,sizeof(Q));
 for(int x:G->U10){
  U y=G->mapQ[x];if(!y)continue;
  U z=0;
  for(int i=0;i<k;i++){
   int c=wt(B[i]&eval2[x]);
   if(c&2)Q[i][i]^=y;
   if(c&1){
    for(U t=z;t;t&=t-1)Q[i][__builtin_ctzll(t)]^=y;
    z|=1ULL<<i;
   }
  }
 }
 for(int i=0;i<k;i++)for(int j=0;j<i;j++)Q[j][i]=Q[i][j];
}
U evalQ(U h){
 U out=0;
 for(U a=h;a;a&=a-1){
  int i=__builtin_ctzll(a);
  for(U b=a;b;b&=b-1)out^=Q[i][__builtin_ctzll(b)];
 }
 return out;
}
U combine(U h,const Mat&B){U r=0;for(;h;h&=h-1)r^=B[__builtin_ctzll(h)];return r;}
alignas(64) U aff[1024][8];
void affine(){for(int i=0;i<1024;i++)for(int j=0;j<512;j++)if(par(i&(j+512)))aff[i][j>>6]|=1ULL<<(j&63);}
struct Indices{unsigned short a[16];};
alignas(64) U low[16][8];
U profile[6]{},visits,passes16;
bool mini=false;
U checked;
void direct(const Mat& B,U h,U q){
 U b=combine(h,B),s=0;
 for(int x:G->U10)if(wt(b & eval2[x])&2)s^=G->mapQ[x];
 assert(s==q);
}
void solve(const Mat& B);
void solve(const Mat& B){
 int k=B.size();assert(k>=9&&k<=38);
 prep(B);visits++;
 memset(low,0,sizeof(low));
 for(int h=0;h<512;h++){
  U x=evalQ(h);for(int j=0;j<16;j++)if(x>>j&1)low[j][h>>6]|=1ULL<<(h&63);
 }
 Indices cross[56]{};
 for(int i=9;i<k;i++){
  Indices v{};
  for(int j=0;j<16;j++)for(int h=0;h<9;h++)v.a[j]|=((Q[i][h]>>j)&1)<<h;
  cross[i]=v;
 }
 U del[56]{};for(int i=9;i<k;i++)del[i]=Q[i][i]^(i>9?Q[i][i-1]:0);
 U current=0;
 Indices a{};
 // Only in mini mode: a genuine 16-variable coordinate subspace.
 int usek=mini?16:k;assert(usek<=k);
 for(unsigned n=0;n<(1u<<(usek-9));n++){
  if(n){
   int i=9+__builtin_ctz(n); unsigned t=n>>(i-8);
   if(t)del[i]^=Q[i][i+1+__builtin_ctz(t)];
   current^=del[i]; for(int j=0;j<16;j++)a.a[j]^=cross[i].a[j];
  }
  U hi=U(n^(n>>1))<<9;
  if(mini||n<4||(n&(n-1))==0)assert(evalQ(hi)==current);
  Indices v;
  for(int j=0;j<16;j++)v.a[j]=a.a[j]|(((current>>j)&1)<<9);
  alignas(64) U bits[8];
  unsigned active=0;
#ifdef FAST512
  __m512i q=_mm512_setzero_si512();
  for(int j=0;j<16;j++){
   q=_mm512_ternarylogic_epi64(q,_mm512_load_si512(low[j]),_mm512_load_si512(aff[v.a[j]]),0xf6);
  }
  active=_mm512_cmpneq_epi64_mask(q,_mm512_set1_epi64(-1));
  _mm512_store_si512(bits,q);
#else
  for(int l=0;l<8;l++){
   U q=0;
   for(int j=0;j<16;j++)q|=low[j][l]^aff[v.a[j]][l];
   bits[l]=q; if(q!=~U(0))active|=1u<<l;
  }
#endif
  if(mini){
   for(int l=0;l<8;l++)assert((bits[l]!=~U(0))==bool((active>>l)&1));
   for(int t=0;t<512;t++){
    U h=hi+t,b=combine(h,B),syndrome=0;
    // Direct carry of the individual selected quadratic monomials.
    for(int x:G->U10)if(wt(b & eval2[x])&2)syndrome^=G->mapQ[x];
    assert(syndrome==evalQ(h));
    assert(bool(syndrome&65535)==bool((bits[t>>6]>>(t&63))&1));
    checked++;
   }
  }
  for(;active;active&=active-1){
   int segment=__builtin_ctz(active);
   for(U r=~bits[segment];r;r&=r-1){
    U h=hi+segment*64+__builtin_ctzll(r);
    U t=evalQ(h); passes16++;
    assert((t&65535)==0);
    if(t)continue;
    U b=combine(h,B);
    direct(B,h,0);
    int rank=polar(b);
    assert(rank%2==0);profile[rank/2]++;
    if(rank>=8)cout<<"hit "<<d<<' '<<e<<' '<<wi<<' '<<li<<' '<<k<<' '<<rank<<' '<<b<<endl;
   }
  }
 }
}
void test(const V& spec,const V& L,const A3& W,const V& R){
 Mat H(56);int n14=0;
 for(int i=0;i<1024;i++)if(abs(L[i])==14){put(H,eval2[i]);n14++;}
 auto B=kernel(H);int k=B.size();
 stat[k]++;solve(B); workload+=1ULL<<(mini?16:k);
}
void anchor(A3 W){
 V R;for(int x:graph(d))if(x && find(W.begin(),W.end(),x)==W.end())R.push_back(x);
 V E=R;for(int w:W)E.push_back(w);if(e)E.push_back(33);assert(E.size()==34);
 Mat S(10),H(R.size()+1); V seen(1024);
 U mask=(1ULL<<(R.size()+1))-2;
 for(int i=0;i<34;i++)for(int j=i+1;j<34;j++){
  int r=E[i]^E[j];if(seen[r]<0)return;
  if(!seen[r]){seen[r]=i*64+j;continue;}
  int a=seen[r]/64,b=seen[r]%64;
  U eq=1;for(int l:{a,b,i,j})if(l<R.size())eq^=2ULL<<l;else if(e&&l==33)eq^=1;
  put(H,eq);seen[r]=-1;
 }
 put(H,mask+e);
 for(int w:W)put(S,w);
 for(int i=0;i<R.size();i++)if(put(S,R[i]))put(H,2ULL<<i);
 if(H[0])return;
 auto K=kernel(H);
 assert((K[0]&1)&&K.size()==(e?12:8));
 valid++;
 V spec(1024);for(int x:E)spec[x]++;had(spec);
 assert(spec[0]==34);Grid grid(spec);G=&grid;
 for(li=0;li<(1<<(K.size()-1));li++){
  raw++;U h=K[0];for(int i=1;i<K.size();i++)if(li>>(i-1)&1)h^=K[i];
  V L(1024);int ell=0;
  for(int i=0;i<34;i++){
   bool neg=i<R.size()?((h>>(i+1))&1):(e&&i==33);
   L[E[i]]+=neg?-1:1;
   if(neg)ell^=E[i];
  }
  bitset<2048> pairs;
  int total=0;
  for(int i=0;i<34;i++){
   int xi=E[i]+1024*(i<R.size()?int(h>>(i+1)&1):int(e&&i==33));
   total^=xi;
   for(int j=0;j<i;j++){
    int xj=E[j]+1024*(j<R.size()?int(h>>(j+1)&1):int(e&&j==33));
    assert(xi!=xj&&!pairs[xi^xj]);pairs.set(xi^xj);
   }
  }
  assert(!total&&pairs.count()==561);
  if(!ell)continue; odd++;
  had(L);
  if(any_of(L.begin(),L.end(),[](int q){return abs(q)>14;}))continue;
  small++;
  test(spec,L,W,R);
  if(mini)return;
 }
}
void check_graph(){
 V r=graph(d),w(1024);bitset<1024> p;
 for(int x:r){
  assert(w[x]==0);w[x]=1;
  for(int y:r)if(x<y){assert(!p[x^y]); p.set(x^y);}
 }
 had(w); assert(w[0]==32 && p.count()==496);
 for(int i=1;i<1024;i++)assert(w[i]==0||abs(w[i])==8);
}
int main(int argc,char** argv){
 if(argc!=4){cerr<<"usage: lift 3|5 0|1 all|mini|0..7\n";return 2;}
 init();affine();
 d=stoi(argv[1]);e=stoi(argv[2]);assert((d==3||d==5)&&(e==0||e==1));
 string mode=argv[3];mini=mode=="mini";
 check_graph();
 auto bs=bases(d,e);
 int lo=0,hi=bs.size();
 if(!mini&&mode!="all"){
  int i=stoi(mode);assert(0<=i&&i<8);lo=i*bs.size()/8;hi=(i+1)*bs.size()/8;
 }
 cout<<"graph "<<d<<" duplicate "<<e<<" mode "<<mode<<" anchors ["<<lo<<','<<hi<<")"<<endl;
 for(wi=lo;wi<hi;wi++){
  anchor(bs[wi]);
  if(mini&&visits)break;
 }
 if(mini){assert(checked==65536);
  cout<<"cross-check anchor "<<wi<<" phase "<<li<<" direct "<<checked<<'\n';}
 cout<<"valid "<<valid<<" normalized "<<raw<<" nonconstant "<<odd<<" width "<<small<<" visited "<<visits<<" assignments "<<workload<<'\n';
 cout<<"nullities";for(auto [k,n]:stat)cout<<" "<<k<<':'<<n;
 cout<<"\nfirst16 "<<passes16<<" ranks";
 for(U n:profile)cout<<' '<<n;cout<<endl;
 assert(profile[4]==0&&profile[5]==0);
}
