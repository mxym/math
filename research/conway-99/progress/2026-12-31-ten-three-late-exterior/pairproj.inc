// For eigenprojector g the completed core has exact Schur diagonal
// x' B x, x=(1, adj(x,K), four mother bits). For different x,y
// and true edge flag a its cross entry is x' B y - C*(diag-off(a)).
namespace PairP{
using M=uint64_t;
struct Poly2{ll lo[NP][NP],sl[2];};Poly2 ps[2];
struct X{M m;int cnt;ll dl[2],du[2],lin[2][NP];};unordered_map<M,X> cache;
long long tested=0,cut0=0,cut1=0;
M origin(M m,int b){return 1|((m&((M(1)<<nVS)-1))<<1)|(M(b)<<(nVS+1));}
void init(){
 cache.clear();for(int g=0;g<2;g++){auto&p=polys[g];auto& z=XS[g];auto&k=ps[g];
 // Use the symmetrized twice-Schur throughout: diag *2, offdiag as stored.
 BI sc=long(iv[g].d); if(!z.steps.empty())sc*=z.steps.back().pivot;
 BI ma=504*sc,dv,t,w;for(int i=0;i<p.n;i++)for(int j=0;j<=i;j++){t=p.e[i][j];if(j==i)t*=2;mpz_abs(t.get_mpz_t(),t.get_mpz_t());if(t>ma)ma=t;}
 mpz_fdiv_q_2exp(dv.get_mpz_t(),ma.get_mpz_t(),38);dv+=1;
 for(int i=0;i<p.n;i++)for(int j=0;j<=i;j++){t=p.e[i][j];if(i==j)t*=2;mpz_fdiv_q(w.get_mpz_t(),t.get_mpz_t(),dv.get_mpz_t());assert(w.fits_slong_p());k.lo[i][j]=k.lo[j][i]=w.get_si();}
 for(int a=0;a<2;a++){t=sc*(2*(g?(44-11*a):(189+63*a)));mpz_fdiv_q(w.get_mpz_t(),t.get_mpz_t(),dv.get_mpz_t());assert(w.fits_slong_p());k.sl[a]=w.get_si();}
 }}
X& entry(M m){auto f=cache.try_emplace(m);auto&x=f.first->second;if(!f.second)return x;x.m=m;x.cnt=pc64(m);
 for(int g=0;g<2;g++){auto&k=ps[g];auto&l=x.lin[g];for(int j=0;j<polys[g].n;j++){l[j]=0;for(M v=m;v;v&=v-1)l[j]+=k.lo[ctz64(v)][j];}
 ll d=0;for(M v=m;v;v&=v-1)d+=l[ctz64(v)];x.dl[g]=d;x.du[g]=d+x.cnt*x.cnt;assert(x.du[g]>=0);}return x;}
int allow(M mx,M my){auto&x=entry(mx);auto&y=entry(my);int ok=3;tested++;
 for(int g=0;g<2&&ok;g++){ll h=0;for(M v=my;v;v&=v-1)h+=x.lin[g][ctz64(v)];
 for(int a=0;a<2;a++)if(ok>>a&1){ll lo=h-ps[g].sl[a]-1,hi=h+x.cnt*y.cnt-ps[g].sl[a];
 ll d=max({ll(0),lo,-hi});if((__int128)d*d>(__int128)x.du[g]*y.du[g])ok^=1<<a;}}
 cut0+=!(ok&1);cut1+=!(ok&2);return ok;}
}
void resetPair(){PairP::init();}
int allowPair(uint64_t x,int bx,uint64_t y,int by){return PairP::allow(PairP::origin(x,bx),PairP::origin(y,by));}
