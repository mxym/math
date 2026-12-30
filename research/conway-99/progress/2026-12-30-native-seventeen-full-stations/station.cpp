#include <cstdio>
#include <algorithm>
#include <numeric>
#include <vector>
#include <cassert>
#include <cstdlib>
using namespace std;using U=__uint128_t;using I=__int128_t;using L=unsigned long long;const int N=17;
int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;} int pop(int a){return __builtin_popcount(a);}
#include <numeric>
using i64=long long;
struct Z{int b,l,u;};struct Bound{vector<int>ix;int l,h;};
bool tight; int test(U g,L top,int n){
 int H[N][N],M[N][N],ind[N];I T[N][N];iota(ind,ind+N,0);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){H[i][j]=i==j?22:(pos(i,j)<128?(L)(g>>pos(i,j))&1:(top>>(pos(i,j)-128))&1)?-5:4;M[i][j]=i==j?22:H[i][j]==4?8:1;T[i][j]=H[i][j];}
 int r=0;I ds=1;for(int i=0;i<n;i++){int j=i;while(j<n&&!T[j][j])j++;if(j==n)break;assert(T[j][j]>0);if(j!=i){for(int k=0;k<n;k++)swap(T[k][i],T[k][j]);for(int k=0;k<n;k++)swap(T[i][k],T[j][k]);swap(ind[i],ind[j]);}I p=T[i][i];for(int k=i+1;k<n;k++)for(int l=i+1;l<n;l++)T[k][l]=(T[k][l]*p-T[k][i]*T[i][l])/(i==0?9:ds);ds=p;r++;}
 assert(r==14);
 I A[14][28]{};for(int i=0;i<r;i++)for(int j=0;j<r;j++){int ii=ind[i],jj=ind[j],oo=ind[0];A[i][j]=(i==0&&j==0)?22:(i==0 ? (H[oo][jj]-22)/3:(j==0 ?(H[ii][oo]-22)/3:(H[ii][jj]+22-H[ii][oo]-H[oo][jj])/9));A[i][r+j]=i==j;}
 I prev=1;for(int j=0;j<r;j++){I p=A[j][j];assert(p>0);for(int i=0;i<r;i++)if(i!=j){I b=A[i][j];for(int k=0;k<2*r;k++)if(k!=j){I v=A[i][k]*p-b*A[j][k];assert(v%prev==0);A[i][k]=v/prev;}A[i][j]=0;}prev=p;}
 I D=9*prev,V[14][14]{};for(int i=0;i<r;i++)for(int j=0;j<r;j++){I t=A[i][j+r];int a=i?1:3,b=j?1:3;V[i][j]+=t*a*b;if(i)V[0][j]-=t*b;if(j)V[i][0]-=t*a;if(i&&j)V[0][0]+=t;}
 // Certify the chosen rank and the scaled inverse even if the pivot finder were changed.
for(int a=0;a<r;a++)for(int b=0;b<r;b++){I z=0;for(int k=0;k<r;k++)z+=H[ind[a]][ind[k]]*V[k][b];assert(z==D*(a==b));}
for(int a=0;a<n;a++)for(int b=0;b<n;b++){I z=0;for(int i=0;i<r;i++)for(int j=0;j<r;j++)z+=I(H[a][ind[i]])*V[i][j]*H[ind[j]][b];assert(z==D*H[a][b]);}
vector<int>K3;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(M[i][j]==1)for(int k=0;k<j;k++)if(M[i][k]+M[j][k]==2)K3.push_back((1<<i)|(1<<j)|(1<<k));
 vector<Z>Zs;static I y[16384][14];for(int w=0;w<(1<<r);w++){int b=0;for(int j=0;j<r;j++)if(w>>j&1)b|=1<<ind[j];for(int j=0;j<r;j++){if(!w){I t=0;for(int k=0;k<r;k++)t-=2*V[j][k];y[0][j]=t;}else y[w][j]=y[w&(w-1)][j]+9*V[j][__builtin_ctz(w)];}
 bool ok=true;for(int k=r;k<n;k++){I t=2*D;for(int j=0;j<r;j++)t+=H[ind[k]][ind[j]]*y[w][j];if(t==9*D)b|=1<<ind[k];else if(t){ok=false;break;}}if(!ok)continue;
 I e=0;for(int j=0;j<r;j++)e+=y[w][j]*((w>>j&1)?7:-2);if(e>28*D)continue;int h=e<=D?99:min(I(99),27*D/(e-D));if(!h)continue;
 for(int tr:K3)if((b&tr)==tr){if(r==14 && e!=28*D){ok=false;break;}int v[N];bool bad=false;for(int j=0;j<n;j++){v[j]=18+7*((b>>j)&1);for(int t=tr;t;t&=t-1)v[j]-=M[j][__builtin_ctz(t)];bad|=(v[j]!=1&&v[j]!=8);}if(bad || (tight && n==17)){bool same=false;for(int j=0;j<n;j++)same|=equal(v,v+n,M[j]);if(!same){ok=false;break;}}}
 if(ok)Zs.push_back({b,0,h});}
// In the full span, recognizably integral candidate 22-cost points are actual native labels.
// Candidate alpha_i on a native basis, denominator coprime to 7.
struct New {I z[14],d;int q[14];};vector<New> forced;
static I qm[16384][14];for(int w=0;w<(1<<r);w++){I f=0;for(int j=0;j<r;j++){
 if(!w){qm[0][j]=0;for(int k=0;k<r;k++)qm[0][j]-=5*V[j][k];}
 else qm[w][j]=qm[w&(w-1)][j]+9*V[j][__builtin_ctz(w)];
 f+=qm[w][j]*((w>>j&1)?4:-5);}
 if(f!=22*D)continue;
 auto gd=[](I a,I b){while(b){I c=a%b;a=b;b=c;}return a<0?-a:a;};
 I d=D;for(int jj=0;jj<r;jj++)d=gd(d,qm[w][jj]);if(D/d%7==0)continue;
 New a; a.d=D/d;for(int j=0;j<r;j++)a.q[j]=(w>>j&1)?4:-5;for(int j=0;j<r;j++)a.z[j]=qm[w][j]/d;
 forced.push_back(a);
}
auto val=[&](const New&a,int b)->I{I y=2*a.d;for(int j=0;j<r;j++)y+=a.z[j]*((b>>ind[j]&1)?7:-2);return y;};
auto extend=[&]()->int{vector<int> real;int cut=0;
 for(int ix=0;ix<(int)forced.size();ix++){auto&a=forced[ix];bool ok=true;
  for(auto&z:Zs)if(z.u && val(a,z.b)%(9*a.d)){ok=false;break;}
  if(!ok)continue;
  for(int j=0;j<n;j++){I x=0;for(int k=0;k<r;k++)x+=a.z[k]*H[j][ind[k]];
   if(x!=4*a.d&&x!=-5*a.d&&x!=22*a.d)return -1;}
  for(int old:real){auto&b=forced[old];I x=0;for(int j=0;j<r;j++)x+=b.z[j]*a.q[j];
   if(x!=4*b.d&&x!=-5*b.d)return -1;}
  for(auto&z:Zs)if(z.u){I v=val(a,z.b);if(v && v!=9*a.d){if(z.l)return -1;z.u=0;cut++;}}
  real.push_back(ix);int newct=0;for(int a1:real){bool named=false;auto&c=forced[a1];for(int j=0;j<n;j++){I v=0;for(int k=0;k<r;k++)v+=c.z[k]*H[j][ind[k]];if(v==22*c.d){named=true;break;}}newct+=!named;}if(tight && newct>17-n)return -1;
 }
 // Any binary dependence valid for every retained station mark holds on the graph. No 9, 7, or <=5.
 int piv[N]{};for(auto&z:Zs)if(z.u){int x=z.b;while(x){int i=__builtin_ctz(x);if(piv[i])x^=piv[i];else{piv[i]=x;break;}}}
 vector<int> code{0};
 for(int i=n-1;i>=0;i--)if(piv[i]){for(int&u:code)if(__builtin_parity(u&piv[i]))u|=1<<i;}
 else{int n=code.size();for(int j=0;j<n;j++)code.push_back(code[j]|1<<i);}
 for(int w:code)if(w && (pop(w)<6||pop(w)==7||pop(w)==9))return -1;
 return cut;
};
 vector<Bound>rows;
 auto put=[&](int t,int a,int l,int h){vector<int>z;for(int i=0;i<(int)Zs.size();i++)if((Zs[i].b&t)==a)z.push_back(i);rows.push_back({move(z),l,h});};
 if(tight)for(auto&a:forced){bool named=false,impossible=false;for(int j=0;j<n;j++){I v=0;for(int k=0;k<r;k++)v+=a.z[k]*H[j][ind[k]];if(v==22*a.d)named=true;else if(v!=4*a.d && v!=-5*a.d)impossible=true;}if(named || (n!=17 && !impossible))continue;
vector<int>z;for(int j=0;j<(int)Zs.size();j++)if(val(a,Zs[j].b)%(9*a.d))z.push_back(j);rows.push_back({move(z),1,99});}put(0,0,99,99);for(int i=0;i<n;i++){put(1<<i,1<<i,22,22);for(int j=0;j<i;j++){int t=(1<<i)|(1<<j),s=M[i][j];put(t,t,s,s);put(t,1<<i,22-s,22-s);put(t,1<<j,22-s,22-s);put(t,0,55+s,55+s);
 for(int k=0;k<j;k++){int m=t|(1<<k),u=M[i][k],v=M[j][k],b0=(s+u+v==24)?3:0,b1=b0==3?4:1;for(int a=0;a<8;a++){int set=((a&1)>0)*(1<<i)+((a&2)>0)*(1<<j)+((a&4)>0)*(1<<k);int per=pop(set),lo=b0,hi=b1;
 if(per==2){int f=a==3?s:a==5?u:v;lo=f-b1;hi=f-b0;}
 if(per==1){int f=22-(a==1?s+u:a==2?s+v:u+v);lo=f+b0;hi=f+b1;}
 if(!per){int f=33+s+u+v;lo=f-b1;hi=f-b0;}
 put(m,set,lo,hi);}}}}
 for(int round=0;round<40;round++){bool ch=false;for(const auto&q:rows){int lo=0,hi=0;for(int j:q.ix){lo+=Zs[j].l;hi+=Zs[j].u;}if(lo>q.h||hi<q.l)return 1;for(int j:q.ix){auto&v=Zs[j];int a=max(v.l,q.l-hi+v.u),b=min(v.u,q.h-lo+v.l);if(a>b)return 1;ch|=a!=v.l||b!=v.u;v.l=a;v.u=b;}}if(round==0||!ch||round%6==0){int xs=extend();if(xs<0)return 1;ch|=xs>0;}if(!ch)break;}
 for(auto z:Zs)if(z.u)printf("%d:%d:%d ",z.b,z.l,z.u);printf("\n");return 2;}
int main(int ac,char**av){assert(ac==2);int n=17;tight=atoi(av[1]);L a,b,t;long long c[3]={};while(scanf("%llu%llu%llu",&t,&a,&b)==3){U g=(U(a)<<64)|b;int r=test(g,t,n);c[r]++;if(r==2)fprintf(stderr,"PASS %llu %llu %llu\n",t,a,b);}fprintf(stderr,"low-rank %lld interval %lld preserved %lld\n",c[0],c[1],c[2]);}

