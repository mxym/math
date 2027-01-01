#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}U bit(int i){return U(1)<<i;}
const U BM=2047ULL<<28,DM=127ULL<<21,nearM=30|(30ULL<<7)|(30ULL<<14),cm=1|(1ULL<<7)|(1ULL<<14);
int n,ext,sz,lz,Z[60],M[60][60],freq[128],id,par;U g[60],bad[60],dn[60];
int bal(int t,int k){if(k<0)return 99999;if(!k)return t?99999:0;if(t<0)return bal(-t,k);int a=t/k,b=t%k;return a*a*(k-b)+(a+1)*(a+1)*b;}
// Necessary integer Schur inequalities. A double inverse approximation only selects an integer matrix B.
struct Bord{
 long long D,N[60][60],r[60],sum,base;int j,l;
 void prep(bool h){
  int A[60][60],perm[60];double Q[60][60]={},C[60][60]={};j=h?-2:1;l=h?11:-9;int diag=h?44:27;
  for(int i=0;i<n;i++){perm[i]=i;for(int k=0;k<n;k++)Q[i][k]=A[i][k]=diag*(i==k)+j+l*int(g[i]>>k&1);}
  int b=0;for(;b<n;b++){int p=b;for(int i=b+1;i<n;i++)if(Q[i][i]>Q[p][p])p=i;if(Q[p][p]<1e-7)break;if(p!=b){swap(perm[b],perm[p]);for(int i=0;i<n;i++)swap(Q[i][b],Q[i][p]);for(int i=0;i<n;i++)swap(Q[b][i],Q[p][i]);}
  double iv=1/Q[b][b];for(int i=b+1;i<n;i++){double d=iv*Q[b][i];for(int k=i;k<n;k++)Q[k][i]=Q[i][k]-=d*Q[b][k];}
  }
  double mx=.00000001;
  for(int z=0;z<b;z++){double t[60]={};t[z]=1;
  for(int i=0;i<b;i++)for(int k=i+1;k<b;k++)t[k]-=t[i]*Q[i][k]/Q[i][i];
  for(int i=b-1;i>=0;i--){for(int k=i+1;k<b;k++)t[i]-=Q[i][k]*t[k];t[i]/=Q[i][i];}
  for(int i=0;i<b;i++){C[perm[i]][perm[z]]=t[i];mx=max(mx,abs(t[i]));}}
  D=max(1,min(8192,int(min(8192.,1999./mx))));long long B[60][60],H[60][60]={};
  for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i][k]=llround(max(-2000.,min(2000.,C[i][k]*D)));
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){long long a=A[i][k];for(int v=0;v<n;v++)H[i][v]+=a*B[k][v];}
  sum=0;for(int i=0;i<n;i++){r[i]=0;for(int k=0;k<n;k++){long long v=(B[i][k]+B[k][i])*D;for(int u=0;u<n;u++)v-=B[u][i]*H[u][k];N[i][k]=v;r[i]+=v;}sum+=r[i];}
  base=(diag+j)*D*D-j*j*sum;
 }
 bool good(U v) const{
  long long t=base;for(U o=v;o;o&=o-1){int i=at(o);t-=2*j*l*r[i];t-=l*l*N[i][i];for(U s=o&(o-1);s;s&=s-1)t-=2*l*l*N[i][at(s)];}
  return t>=0;
 }
};Bord borq[2];

void init(const vector<int>&p){
 memset(freq,0,sizeof freq);int nv=60;for(int m:p){freq[m]++;nv--;}for(int i=0;i<7;i++){int d=6-2*pc(g[i+21]&DM);for(int m:p)d-=(m>>i)&1;freq[1<<i]=d;nv-=d;}freq[0]=nv;for(int i=39;i<n;i++){int m=(g[i]>>21)&127;assert(freq[m]>0);--freq[m];}
 sz=-11;lz=65;for(int j=21;j<28;j++)lz-=7*pc(g[j]&DM);for(int i=0;i<n;i++){
  Z[i]=i<21?(i%7>=5?-1:0):i<28?3+pc(g[i]&DM)-pc(g[i]&nearM):i<39?pc(g[i]&DM)-2:2+pc(g[i]&DM)-pc(g[i]&nearM)-2*pc(g[i]&cm);sz-=Z[i];lz-=Z[i]*Z[i];bad[i]=0;dn[i]=0;
  for(int j=0;j<n;j++){M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);if(M[i][j]<0){dn[i]=~0ULL;continue;}if(i!=j&&!M[i][j])bad[i]|=bit(j);}
 }
}
#include "solotags.h"
bool setup(){if(!unarycheck())return false;if(lz<bal(sz,ext))return false;for(int i=0;i<n;i++){if(dn[i])return false;int b=M[i][i],d=-4*Z[i]-2;for(U o=g[i];o;o&=o-1)d-=Z[at(o)];if(bal(d,b)+bal(sz-d,ext-b)>lz)return false;}return true;}
bool local(U v){for(U w=v;w;w&=w-1)if(bad[at(w)]&v)return false;int twice=0;for(int i=0;i<n;i++){int d=pc(g[i]&v);if(v>>i&1){if(d>1)return false;twice+=d;}else if(d>2)return false;}return 2*pc(v)-twice<=14;}
bool vbound(U v,int z){int sum=0;for(U w=v;w;w&=w-1)sum+=Z[at(w)];int d=-4*z-2-sum,b=14-pc(v);return z*z+bal(d,b)+bal(sz-z-d,ext-1-b)<=lz;}

// Mandatory singleton rows whose known D signature has at least two elements.
struct Rare{U v;int z,m;long long r[2];};
long long qbil(Bord &B,U u,U w){
 long long v=B.sum*B.j*B.j;for(U s=u;s;s&=s-1)v+=B.j*B.l*B.r[at(s)];for(U s=w;s;s&=s-1)v+=B.j*B.l*B.r[at(s)];for(U s=u;s;s&=s-1)for(U t=w;t;t&=t-1)v+=B.l*B.l*B.N[at(s)][at(t)];return v;
}
bool rrpair(const Rare &u,const Rare &v){
 if(u.v==v.v)return false;
 int sh=pc(u.v&v.v);if(sh>2)return false;
 // M must pay the outer products of two distinct remaining vertices.
 for(U s=u.v&v.v;s;s&=s-1)for(U w=s;w;w&=w-1)if(M[at(s)][at(w)]<2)return false;
 for(int adj=0;adj<=1;adj++){if(sh+adj>2)continue;bool ok=true;if(adj){
  for(U s=u.v;s;s&=s-1){int k=at(s);if(pc(v.v&g[k])+int(v.v>>k&1)>1){ok=false;break;}}
  for(U s=v.v;s;s&=s-1){int k=at(s);if(pc(u.v&g[k])+int(u.v>>k&1)>1){ok=false;break;}}}
 if(!ok)continue;for(int h=0;h<2;h++){auto&B=borq[h];long long xy=B.D*B.D*(B.j+B.l*adj)-qbil(B,u.v,v.v);if((__int128)xy*xy>(__int128)u.r[h]*v.r[h]){ok=false;break;}}if(ok)return true;
 }return false;
}
vector<Rare> raregen(int m){
 U rm=bit(n)-1;for(int i=0;i<7;i++)if(m>>i&1){U ok=0;for(int k=0;k<n;k++)if(M[21+i][k]>0)ok|=bit(k);rm&=ok;}
 vector<U> bs[12];int av=(rm>>28)&2047;for(int q=av;;q=(q-1)&av){bs[pc(q)].push_back(U(q)<<28);if(!q)break;}
 vector<Rare> out;U al=rm&~(bit(39)-1)&(bit(n)-1);
 for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){U w=bit(a)|bit(b)|bit(c);int ce=pc(w&cm);if(ce>1||(w&~rm))continue;U q=w|(U(m)<<21);if(q&~rm)continue;int zz=2+pc(m)-pc(w&nearM)-2*ce;
 for(U b0:bs[1+pc(m)+ce])for(U o=al;;o=(o-1)&al){U v=q|b0|o;if(local(v)&&vbound(v,zz)&&borq[0].good(v)&&borq[1].good(v)){Rare t{v,zz,m,{0,0}};for(int h=0;h<2;h++){auto &B=borq[h];t.r[h]=(h?42:28)*B.D*B.D-qbil(B,v,v);assert(t.r[h]>=0);}out.push_back(t);}if(!o)break;}
 }return out;
}

#include "cellenergy.h"
#include "solocover.h"

int main(int argc,char**argv){int nall=0;string line;while(getline(cin,line)){istringstream in(line);string head;in>>head>>id>>par;n=39;ext=60;assert(head=="K");for(int i=0;i<n;i++)in>>g[i];int l;in>>l;assert(l==1);int mark;in>>mark;vector<int> tags={mark};init(tags);if(!setup())continue;borq[0].prep(false);borq[1].prep(true);auto cand=raregen(mark);U old[39];copy(g,g+39,old);int bno=0;bool base_checked=false;
 for(auto z:cand){n=40;ext=59;copy(old,old+39,g);for(U v=z.v;v;v&=v-1)g[at(v)]|=bit(39);g[39]=z.v;init(tags);if(!setup()||!celle(2))continue;
 borq[0].prep(false);borq[1].prep(true);if(!support())continue;if(!base_checked){U v40[40];copy(g,g+40,v40);n=39;ext=60;copy(old,old+39,g);init(tags);borq[0].prep(false);borq[1].prep(true);bool ok=support();if(!ok)break;base_checked=true;n=40;ext=59;copy(v40,v40+40,g);init(tags);}cout<<"BOARD "<<nall<<" "<<bno<<" "<<n;for(int i=0;i<n;i++)cout<<" "<<g[i];cout<<"\n";bno++;
 borq[0].prep(false);borq[1].prep(true);
 for(int m=0;m<128;m++)if(freq[m]){
  cout<<"G "<<m<<" "<<freq[m];for(auto &r:raregen(m))cout<<" "<<r.v;cout<<"\n";}
 }cerr<<nall<<" "<<bno<<" / "<<cand.size()<<"\n";nall++;}}