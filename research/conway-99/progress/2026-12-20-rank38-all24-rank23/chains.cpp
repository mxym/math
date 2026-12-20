#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <map>
#include <set>
#include <vector>
using namespace std;
typedef array<int,8> P;typedef unsigned U;
P compose(P p,P q){P a;for(int i=0;i<8;i++)a[i]=p[q[i]];return a;}
P inverse(P p){P a;for(int i=0;i<8;i++)a[p[i]]=i;return a;}
int code(P a){int z=0;for(int i:a)z=8*z+i;return z;}
struct R{U a,b,c;};
R times(R q,int k){if(k==3||k==5||k==6){q={~q.a,~q.b,~q.c};k=7-k;}
 if(k==2)return {q.c,q.a,q.b};if(k==4)return {q.b,q.c,q.a};assert(k==1);return q;}
R plus7(R x,R y){U a=x.a^y.a,t=x.a&y.a;U bb=x.b^y.b,b=bb^t;t=(x.b&y.b)|(bb&t);U cc=x.c^y.c,c=cc^t;t=(x.c&y.c)|(cc&t);
 U t1=a&t;a^=t;t=b&t1;b^=t1;c^=t;return {a,b,c};}
int get(const R&x,int i){int z=((x.a>>i)&1)+2*((x.b>>i)&1)+4*((x.c>>i)&1);return z==7?0:z;}
int nu(U* A){
 R t[23];for(int i=0;i<23;i++){U b=1u<<i;t[i]={b,A[i]|b,A[i]};} // diag 3, adjacent 6, last row/col omitted
 int k=0,iv[7]={0,1,4,5,2,3,6};
 for(int j=0;j<23&&k<23;j++){int z=k,v=0;for(;z<23;z++)if((v=get(t[z],j)))break;if(z==23)continue;
  swap(t[z],t[k]);R h=times(t[k],iv[v]),mul[7];for(int b=1;b<7;b++)mul[b]=times(h,7-b);
  for(int i=k+1;i<23;i++){int b=get(t[i],j);if(b)t[i]=plus7(t[i],mul[b]);}k++;}
 return 23-k;
}
int nref(U*A){int b[23][23]{};for(int i=0;i<23;i++)for(int j=0;j<23;j++)b[i][j]=(3*(i==j)+6*((A[i]>>j)&1))%7;
 int k=0,iv[7]={0,1,4,5,2,3,6};for(int j=0;j<23;j++){int z=k;while(z<23&&!b[z][j])z++;if(z==23)continue;
 for(int t=j;t<23;t++)swap(b[z][t],b[k][t]);for(int i=k+1;i<23;i++)if(b[i][j]){int f=(7-b[i][j])*iv[b[k][j]]%7;for(int a=j;a<23;a++)b[i][a]=(b[i][a]+f*b[k][a])%7;}k++;}return 23-k;}
bool connected(const U *A,int rem1=-1,int rem2=-1){
 U s=1,last=0;while(last!=s){U x=s^last;last=s;while(x){int i=__builtin_ctz(x);x&=x-1;U y=A[i];
 for(int e:{rem1,rem2})if(e>=0){int a=e>>5,b=e&31;if(i==a)y&=~(1u<<b);if(i==b)y&=~(1u<<a);}s|=y;}}
 return s==0xffffff;}
bool three(const U*A){vector<int>e;for(int i=0;i<24;i++)for(int j=i+1;j<24;j++)if(A[i]>>j&1)e.push_back(32*i+j);assert(e.size()==36);
 for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(!connected(A,e[i],e[j]))return false;return true;}
long long charts[5]{},lifts[5]{},chWithLifts[5]{},low[5]{},surv[5]{},schart[5]{},sd2[5]{};
struct Chain{
 U N[24]; int d=0, H[4][24]{},K[4][24]{},cond[4][4]{},ncon=0,pairID[24][24]{},quota[276]{},np=0;
 struct word{U bits;std::array<int,4> h{},k{};std::array<int,6>pairs{};};vector<word> ws;
 void prep(U*A,int D){
 copy(A,A+24,N); int M[25][28]{},iv[7]={0,1,4,5,2,3,6};auto fill=[&](){for(int i=0;i<24;i++)for(int j=0;j<24;j++)M[i][j]=3*(i==j)+6*((A[i]>>j)&1);for(int j=0;j<24;j++)M[24][j]=1;};
 int piv[24],k=0;bool used[24]{};auto gauss=[&](int en){k=0;for(int j=0;j<24;j++){int z=k;while(z<25&&!M[z][j])z++;if(z==25)continue;
  for(int t=0;t<en;t++)swap(M[z][t],M[k][t]);int f=iv[M[k][j]];for(int t=0;t<en;t++)M[k][t]=(M[k][t]*f)%7;
  for(int i=0;i<25;i++)if(i!=k&&M[i][j]){int a=7-M[i][j];for(int v=0;v<en;v++)M[i][v]=(M[i][v]+a*M[k][v])%7;}piv[k++]=j;used[j]=true;}};
 fill();gauss(24);for(int j=0;j<24;j++)if(!used[j]){assert(d<4);H[d][j]=1;for(int v=0;v<k;v++)H[d][piv[v]]=(7-M[v][j])%7;d++;}assert(d==D);
 bool can=false;int dot[4][4]{};for(int i=0;i<d;i++)for(int j=0;j<d;j++)for(int v=0;v<24;v++)dot[i][j]=(dot[i][j]+H[i][v]*H[j][v])%7;
 int r=0;for(int i=0;i<d;i++){int j=r;while(j<d&&!dot[j][i])j++;if(j==d)continue;for(int l=0;l<d;l++)swap(dot[j][l],dot[r][l]);int inv=iv[dot[r][i]];
 for(int q=r+1;q<d;q++){int scale=(7-dot[q][i])*inv;for(int l=i;l<d;l++)dot[q][l]=(dot[q][l]+scale*dot[r][l])%7;}r++;}
 if(r==d)return;fill();for(int i=0;i<24;i++)for(int j=0;j<d;j++)M[i][24+j]=H[j][i];for(int j=0;j<d;j++)M[24][24+j]=0;gauss(24+d);
 for(int i=0;i<k;i++)for(int j=0;j<d;j++)K[j][piv[i]]=M[i][24+j];
 for(int i=k;i<25;i++){bool nz=false;for(int j=0;j<d;j++)nz|=bool(M[i][24+j]);if(nz){assert(ncon<4);for(int j=0;j<d;j++)cond[ncon][j]=M[i][24+j];ncon++;}}
 int Q[24][24];for(int i=0;i<24;i++)for(int j=0;j<i;j++){int q=2-((N[i]>>j)&1)-__builtin_popcount(N[i]&N[j])-(i/8==j/8);assert(q>=0);Q[i][j]=Q[j][i]=q;
 if(q){pairID[i][j]=pairID[j][i]=np;quota[np++]=q;}}
 for(int a=0;a<24;a++)for(int b=a+1;b<24;b++)if(Q[a][b])for(int c=b+1;c<24;c++)if(Q[a][c]&&Q[b][c])for(int z=c+1;z<24;z++)if(Q[a][z]&&Q[b][z]&&Q[c][z]){
 int w[4]={a,b,c,z};if(a/8==c/8||b/8==z/8)continue;U m=(1u<<a)|(1u<<b)|(1u<<c)|(1u<<z);bool ok=true;for(int v=0;v<24;v++)if(__builtin_popcount(N[v]&m)+int(m>>v&1)>2){ok=false;break;}if(!ok)continue;
 word cc{};cc.bits=m;int s=0;for(int i=0;i<4;i++)for(int j=0;j<i;j++)cc.pairs[s++]=pairID[w[i]][w[j]];for(int j=0;j<d;j++)for(int v:w){cc.h[j]=(cc.h[j]+H[j][v])%7;cc.k[j]=(cc.k[j]+K[j][v])%7;}ws.push_back(cc);
 }
 }
 bool extend(const vector<U>&w){
 int n=w.size();vector<vector<int>> pp(np);for(int k=0;k<n;k++){auto u=w[k];assert(__builtin_popcount(u)==4);
  while(u){int i=__builtin_ctz(u);u&=u-1;auto v=u;while(v){int j=__builtin_ctz(v);v&=v-1;pp[pairID[i][j]].push_back(k);}}}
 vector<int> state(n,-1);bool change=true;
 while(change){change=false;
 for(int j=0;j<np;j++){int yes=0,free=0;for(auto x:pp[j]){yes+=(state[x]==1);free+=(state[x]==-1);}
 if(yes>quota[j]||yes+free<quota[j])return false;if(free&&(yes==quota[j]||yes+free==quota[j])){int f=(yes<quota[j]);for(auto x:pp[j])if(state[x]==-1){state[x]=f;change=true;}}}
 for(int k=0;k<n;k++)if(state[k]==1)for(int l=0;l<n;l++)if(l!=k&&state[l]!=0&&__builtin_popcount(w[k]&w[l])>=3){if(state[l]==1)return false;state[l]=0;change=true;}
 }
 // Independently re-evaluate the six-pair parity certificate on every remaining real bank.
 int z=1,vs[6]={6,7,13,15,19,23},need=0;U m=0;for(int u:vs){need+=2-int(N[u]>>z&1)-__builtin_popcount(N[u]&N[z])-(u/8==z/8);m|=1u<<u;}
 if(need%2){bool even=true;for(int i=0;i<n;i++)if(state[i]&&(w[i]>>z&1)&&__builtin_parity(w[i]&m))even=false;
 if(even){assert(n==375&&need==9);printf("SIXPAIRS d=%d n=%d quota=%d\n",d,n,need);return false;}}
 return true;
}
 int run(){
 if(ws.empty())return 0;int lim=1,res=0;for(int i=0;i<d;i++)lim*=7;vector<array<int,4>> coef(lim);for(int k=0;k<lim;k++){int a=k;for(int j=0;j<d;j++){coef[k][j]=a%7;a/=7;}}
 auto dot=[&](const int*a,const int*b){int v=0;for(int i=0;i<d;i++)v+=a[i]*b[i];return v%7;};
 for(int b=1;b<lim;b++){auto h=coef[b];int i=0;while(!h[i])i++;if(h[i]!=1)continue;bool ok=true;for(int c=0;c<ncon;c++)if(dot(cond[c],h.data()))ok=false;
 if(!ok)continue;int hh[24],kk[24];for(int u=0;u<24;u++){hh[u]=kk[u]=0;for(int k=0;k<d;k++){hh[u]+=H[k][u]*h[k];kk[u]+=K[k][u]*h[k];}hh[u]%=7;kk[u]%=7;}
 for(int u=0;u<24;u++){int rhs=hh[u]-3*kk[u];U x=N[u];while(x){int z=__builtin_ctz(x);x&=x-1;rhs+=kk[z];}assert(rhs%7==0);}
 vector<int> ids,val;for(int j=0;j<(int)ws.size();j++)if(dot(ws[j].h.data(),h.data())==0){ids.push_back(j);val.push_back(dot(ws[j].k.data(),h.data()));}
 for(int t=0;t<lim;t++)if(coef[t][i]==0){lifts[d]++;int cap[276]{};vector<U> w;
 for(int z=0;z<(int)ids.size();z++){auto &v=ws[ids[z]];if((val[z]+dot(v.h.data(),coef[t].data()))%7)continue;for(int q:v.pairs)cap[q]++;w.push_back(v.bits);}
 ok=true;for(int x=0;x<np;x++)if(cap[x]<quota[x]){ok=false;break;}if(!ok)continue;
 low[d]++;if(extend(w)){res++;surv[d]++;printf("VECTOR %d %d %d %lu\n",d,b,t,w.size());}
 }
 }
 return res;
}
};
int main(int argc,char**argv){int first=argc>1?atoi(argv[1]):0,last=argc>2?atoi(argv[2]):86;P id={0,1,2,3,4,5,6,7},m0,t=id;for(int i=0;i<8;i++)m0[i]=i^1;
 vector<P>perm,match,G;do{perm.push_back(t);if(compose(t,m0)==compose(m0,t))G.push_back(t);if(compose(t,t)==id){bool ok=true;for(int i=0;i<8;i++)if(t[i]==i)ok=false;if(ok)match.push_back(t);}}while(next_permutation(t.begin(),t.end()));
 assert(G.size()==384&&match.size()==105);set<pair<P,P>> cubes;for(auto a:match)for(auto b:match)cubes.insert({a,b});int h=0;long long total[25]{},lab=0;
 while(cubes.size()){auto c=*cubes.begin();P a=c.first,b=c.second;vector<pair<P,P>>stab;
 for(auto g:G){P inv=inverse(g),u=compose(compose(g,a),inv),v=compose(compose(g,b),inv);cubes.erase({u,v});if(u==a&&v==b)stab.push_back({g,inv});}int w=384/stab.size(),hi=h++;if(hi<first||hi>=last)continue;
 U base[24]{};auto edge=[&](int i,int j){base[i]|=1u<<j;base[j]|=1u<<i;};
 for(int i=0;i<8;i++){edge(i,m0[i]);edge(8+i,8+a[i]);edge(16+i,16+b[i]);edge(i,8+i);edge(8+i,16+i);}
 long long cnt[25]{},local=0,disc=0;int counter=0,his=0;map<P,int> gh;int ei3=0;
 for(const P&pi:perm){bool ok=true;for(int i=0;i<8;i++){if((m0[i]==a[i]&&pi[a[i]]==i)||(a[i]==b[i]&&pi[b[i]]==i)||(pi[b[i]]==i&&pi[i]==m0[i])){ok=false;break;}}if(!ok)continue;
  U A[24];copy(base,base+24,A);for(int i=0;i<8;i++){A[16+i]|=1u<<pi[i];A[pi[i]]|=1u<<(16+i);}if(!connected(A)){disc++;continue;}local++;
  int d=nu(A);if(d>=3||counter++%1009==0){assert(d==nref(A));for(int i=0;i<24;i++)for(int j=0;j<i;j++)assert(__builtin_popcount(A[i]&A[j])+int(A[i]>>j&1)+(i/8==j/8)<=2);}
  cnt[d]++;if(d>=1){P can=pi;for(auto gr:stab)can=min(can,compose(compose(gr.first,pi),gr.second));if(!gh.count(can)){gh[can]=d;Chain v;v.prep(A,d);long long was=lifts[d];int s=v.run();charts[d]++;if(was!=lifts[d])chWithLifts[d]++;if(s){schart[d]++;bool thin=!three(A);if(thin)sd2[d]++;printf("OPCHAIN %d %d %07x %07x %07x %d %d\n",hi,d,code(a),code(b),code(can),s,(int)thin);}}}}

 for(int i=0;i<25;i++)total[i]+=w*cnt[i];lab+=w*local;
 printf("BASE %d %d %lld %lld %d %d",hi,w,local,disc,(int)gh.size(),ei3);for(int d=0;d<=8;d++)printf(" %lld",cnt[d]);puts("");fflush(stdout);
 }printf("TOTALBASE %d %d %d %lld",first,last,h,lab);for(int d=0;d<=12;d++)printf(" %lld",total[d]);puts(""); for(int d=1;d<=4;d++) printf("SUMMARYCHAIN %d %lld %lld %lld %lld %lld %lld %lld\n",d,charts[d],chWithLifts[d],lifts[d],low[d],surv[d],schart[d],sd2[d]);}
