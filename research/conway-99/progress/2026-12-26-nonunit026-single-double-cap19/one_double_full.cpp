#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std; using U=unsigned;
int pa[10][2]={{0,1},{0,2},{0,2},{0,3},{0,3},{1,2},{1,2},{1,3},{1,3},{2,3}};
array<U,29> gr;int ar[8], ord[8],dummy;U cloud[8];vector<U> opts[8];bool verbose;
unsigned long long nodes=0,tot=0,leaf=0,lim=0;int BA,BB;
void edge(array<U,29>&g,int i,int j){g[i]|=1u<<j;g[j]|=1u<<i;}
bool ok(const array<U,29>&g){
 for(int i=1;i<29;i++)for(int j=0;j<i;j++)if(popcount(g[i]&g[j])>2-((g[i]>>j)&1))return false;
 return true;}
struct Perm {array<int,8> tp;array<int,10> sp;};
vector<Perm> perms;
void initperms(int a,int b){perms.clear();int f[]={0,1,2,3,4,5};
 do {
  if(f[0]/2!=f[1]/2||f[2]/2!=f[3]/2||f[0]>=4||f[2]>=4||f[4]<4||f[5]<4)continue;
  if(f[a]!=(f[4]==4?a:b)||f[b]!=(f[5]==5?b:a))continue;
  int pf[]={f[0]/2,f[2]/2,2+(f[4]-4),2+(f[5]-4)};
  for(int sw=0;sw<2;sw++){Perm g;for(int j=0;j<6;j++)g.tp[j]=f[j];g.tp[6]=6+sw;g.tp[7]=7-sw;
   bool used[10]={};for(int j=0;j<10;j++){int p=pf[pa[j][0]],q=pf[pa[j][1]];if(p>q)swap(p,q);
    for(int k=0;k<10;k++)if(!used[k]&&pa[k][0]==p&&pa[k][1]==q){g.sp[j]=k;used[k]=true;break;}}
   perms.push_back(g);
  }
 }while(next_permutation(f,f+6));
}
array<int,10> evalperm(array<int,10> ms,const Perm&g){
 array<int,10> res={};for(int i=0;i<10;i++){int a=ms[i];while(a){int k=__builtin_ctz(a);a&=a-1;res[g.sp[i]]|=1<<g.tp[k];}}
 for(int i:{1,3,5,7})if(res[i]>res[i+1])swap(res[i],res[i+1]);return res;
}
bool canon(){
 array<int,10> v={};for(int i=0;i<8;i++){U vv=cloud[i];while(vv){int k=countr_zero(vv);vv&=vv-1;v[k]|=1<<i;}}
 for(int i:{1,3,5,7})if(v[i]>v[i+1])swap(v[i],v[i+1]);
 for(const Perm&g:perms) if(evalperm(v,g)<v)return false; return true;
}

// Exact integral witness for 2t; floating point is only used to propose an integer test matrix.
#include <cmath>
#include <climits>
using I64=long long; using I128=__int128;
constexpr int NN=29, NS=22, NC=12, NP=10;
constexpr I64 WIT=64,SCALE=8192,Gden=1638,Qden=Gden*WIT*WIT;
static I64 LL[NS][NS], gm[NN][NN],me[NN][NS],mm[NN][NS];
static int qword[NN]={2,0,0,0,0,0,0,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,1,1,1,1,1};
static int stword[NN]={4,1,1,1,1,1,1,1,1,1,1,1,1,1,1};
static vector<array<int,NC>> negv;
static vector<int> posby[11]; static int ncap=11;
static unsigned long long result[23]={},numBad=0;
static int firstCap=0,maxMultiplicity=0,maxCan=0;
static I64 divlo(I128 n,I64 den){return n>=0?I64(n/den):-I64((-n+den-1)/den);}
void buildwords(int a,int b){
 negv.clear();for(auto &x:posby)x.clear();
 for(int v=0;v<4096;v++)if(v&1){
  array<int,NC>s;for(int i=0;i<NC;i++)s[i]=((v>>i)&1)*2-1;
  if(popcount(unsigned(v&255))!=4 || s[6]+s[7]||s[8]+s[9]||s[a]+s[10]||s[b]+s[11])continue;
  negv.push_back(s);
 }
 for(int m=0;m<1024;m++)posby[popcount(unsigned(m))].push_back(m);
 if(negv.size()!=40)abort();
}
void lower(const array<U,29>& board){
 // P=(27 I+J-9 A)/63; project off q by qq^t/26, Gram denominator 1638.
 static double c[NN][2*NN];
 for(int i=0;i<NN;i++)for(int j=0;j<NN;j++){
  gm[i][j]=26*(27*(i==j)+1-9*int((board[i]>>j)&1))-63*qword[i]*qword[j];
  // The two known kernel vectors are orthogonal on the board; add a small ridge for finding a useful test.
  c[i][j]=gm[i][j]/double(Gden)+qword[i]*qword[j]/26.+stword[i]*stword[j]/30.+0.0003*(i==j);c[i][NN+j]=(i==j);
 }
 for(int i=0;i<NN;i++){
  int k=i;for(int j=i+1;j<NN;j++)if(fabs(c[j][i])>fabs(c[k][i]))k=j;
  if(fabs(c[k][i])<1e-14){for(auto& row:me)fill(begin(row),end(row),0);goto prepared;}
  if(k!=i)for(int j=0;j<2*NN;j++)swap(c[i][j],c[k][j]);
  double d=1./c[i][i];for(int j=i;j<2*NN;j++)c[i][j]*=d;
  for(int k2=0;k2<NN;k2++)if(k2!=i){double d2=c[k2][i];for(int j=i;j<2*NN;j++)c[k2][j]-=d2*c[i][j];}
 }
 for(int i=0;i<NN;i++)for(int j=0;j<NS;j++){double z=WIT*c[i][NN+7+j];me[i][j]=isfinite(z)?llround(max(-32768.,min(32768.,z))):0;}
 prepared:
 for(int i=0;i<NN;i++){
  fill(begin(mm[i]),end(mm[i]),0);
  for(int k=0;k<NN;k++){I64 t=gm[i][k];for(int j=0;j<NS;j++)mm[i][j]+=t*me[k][j];}
 }
 for(int i=0;i<NS;i++)for(int j=i;j<NS;j++){
  I64 num=(me[7+i][j]+me[7+j][i])*(WIT*Gden);
  for(int k=0;k<NN;k++)num-=me[k][i]*mm[k][j];
  I64 val=divlo(I128(num)*SCALE,Qden)-(i==j?NS-1:0);
  LL[i][j]=LL[j][i]=val;
 }
}
struct NodeW{int n,mask,wt; I64 val;array<I64,NS>col;};
static unsigned int rankBits;
static unsigned long long epoch=0,skipN=0;
bool weightedClique(vector<vector<uint64_t>>&nb,const vector<NodeW>&ds,int threshold){
 const int n=ds.size(),bl=(n+63)/64;
 vector<uint64_t>P(bl,~0ULL);if(n%64)P.back()=(1ULL<<(n%64))-1;
 // Greedy independent coloring of the current graph. An upper bound on clique weight is the sum of the per-color maximum weights.
 std::function<bool(vector<uint64_t>,int)> rec=[&](vector<uint64_t> cand,int used)->bool {
  if(used>=threshold)return true;
  vector<int> order,bound;int sum=0;auto todo=cand;
  for(;;){
   bool any=false;for(auto w:todo)if(w){any=true;break;}if(!any)break;
   auto next=todo;int wt=0;
   for(int ib=0;ib<bl;ib++)while(next[ib]){
    int v=ib*64+countr_zero(next[ib]);uint64_t m=1ULL<<(v%64);
    next[ib]&=~m;todo[ib]&=~m;order.push_back(v);
    wt=max(wt,ds[v].wt);bound.push_back(sum+wt);
    for(int h=ib;h<bl;h++)next[h]&=~nb[v][h];
   }
   sum+=wt;
  }
  for(int q=int(order.size())-1;q>=0;q--){
   if(used+bound[q]<threshold)return false;
   int v=order[q];if(used+ds[v].wt>=threshold)return true;
   vector<uint64_t> more(bl);bool any=false;
   for(int h=0;h<bl;h++){more[h]=cand[h]&nb[v][h];any|=more[h]!=0;}
   if(any&&rec(std::move(more),used+ds[v].wt))return true;
   cand[v/64]&=~(1ULL<<(v%64));
  }
  return false;
 };
 return rec(P,0);
}
int restrictboard(const array<U,29>& board){
 ++epoch;if(epoch<=skipN)return -1;
 lower(board);static I64 pv[1024][NS],qp[1024],cross[1024];
 for(int j=0;j<NS;j++){pv[0][j]=0;for(int i=0;i<NP;i++)pv[0][j]-=LL[NC+i][j];}
 qp[0]=0;for(int j=NC;j<NS;j++)qp[0]-=pv[0][j];
 for(int m=1;m<1024;m++){int b=countr_zero((U)m),pr=m&(m-1);
  for(int j=0;j<NS;j++)pv[m][j]=pv[pr][j]+2*LL[NC+b][j];
  qp[m]=qp[pr]+4*(pv[pr][NC+b]+LL[NC+b][NC+b]);
 }
 vector<NodeW> ds;
 for(int n=0;n<(int)negv.size();n++){
  const auto& w=negv[n];I64 v[NS]={};
  int np=0;for(int i=0;i<NC;i++){np+=(w[i]==1);for(int j=0;j<NS;j++)v[j]+=w[i]*LL[i][j];}
  I64 qn=0;for(int i=0;i<NC;i++)qn+=w[i]*v[i];
  cross[0]=0;for(int i=NC;i<NS;i++)cross[0]-=v[i];
  for(int m=1;m<1024;m++)cross[m]=cross[m&(m-1)]+2*v[NC+countr_zero((U)m)];
  for(int m:posby[np-1]){I64 q=qn+qp[m]+2*cross[m];if(q>46*SCALE)continue;
   int wt=(q<=14*SCALE?20:min<I64>(20,(32*SCALE)/(q-14*SCALE)));if(wt<1)abort();
   NodeW z{n,m,wt,q,{}};for(int j=0;j<NS;j++)z.col[j]=v[j]+pv[m][j];ds.push_back(z);maxMultiplicity=max(maxMultiplicity,wt);
  }
 }
 maxCan=max(maxCan,int(ds.size()));
 int n=ds.size(),bl=(n+63)/64;vector<vector<uint64_t>>nb(n,vector<uint64_t>(bl));
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){
  auto &x=ds[i],&y=ds[j];I64 ip=0;
  for(int t=0;t<NC;t++)ip+=negv[y.n][t]*x.col[t];
  for(int t=0;t<NP;t++)ip+=((y.mask>>t&1)?1:-1)*x.col[NC+t];
  I64 aa=llabs(ip);I64 d=min({llabs(aa-2*SCALE),llabs(aa-6*SCALE),llabs(aa-14*SCALE)});
  if(I128(d)*d<=I128(46*SCALE-x.val)*(46*SCALE-y.val)){nb[i][j/64]|=1ULL<<(j%64);nb[j][i/64]|=1ULL<<(i%64);}
 }
 if(weightedClique(nb,ds,ncap+1)){numBad++;if(numBad<=4){fprintf(stderr,"Unclosed cap=%d root=%d,%d ord=%llu n=%d masks",ncap,BA,BB,epoch,n);for(auto v:cloud)fprintf(stderr," %u",v);fputc('\n',stderr);}return 1;}
 return 0;
}

void walk(int step,U once,U all){
 if(lim&&tot>=lim)return;nodes++;
 if(step==8){
  if(all!=1023)return;leaf++;array<U,29>g=gr;
  for(int i=0;i<8;i++){U m=cloud[i];while(m){int s=countr_zero(m);m&=m-1;edge(g,7+i,19+s);}}
  if(!ok(g)||!canon())return;
  restrictboard(g);tot++;if(verbose){printf("%d %d",BA,BB);for(auto m:cloud)printf(" %u",m);puts("");}
  return;
 }
 int t=ord[step];const int left=8-step;
 for(U v:opts[t]){
  if(v&all)continue;
  bool good=true;
  for(int j=0;j<step;j++){int z=ord[j];if(popcount(cloud[z]&v)>(t>=6&&z>=6?0:1)){good=false;break;}}
  if(!good)continue;
  U used=once|all|v;
  if(((used>>1)&(~used)&((1<<1)|(1<<3)|(1<<5)|(1<<7))))continue;
  U ff=all|(v&once),oo=(once^v)&~ff;
  if(left==2&&(ff|oo)!=1023)continue;
  if(left==1&&ff!=1023)continue;
  cloud[t]=v;walk(step+1,oo,ff);
 }
}
void gen(int a,int b){
 BA=a;BB=b;initperms(a,b);buildwords(a,b);epoch=numBad=0;maxCan=maxMultiplicity=0;gr.fill(0);fill(begin(cloud),end(cloud),0);
 for(int i=1;i<=14;i++)edge(gr,0,i);
 for(int i=0;i<6;i++)edge(gr,1+i,7+i);edge(gr,13,14);edge(gr,15,16);
 int ls[][2]={{1,2},{3,4},{5,7+a},{6,7+b}};
 for(int z=0;z<4;z++)for(int w:ls[z])edge(gr,15+z,w);
 for(int s=0;s<10;s++)for(int v:pa[s])edge(gr,19+s,15+v);
 if(!ok(gr))return;
 for(int t=0;t<8;t++){auto&v=opts[t];v.clear();
  for(U m=0;m<1024;m++)if(popcount(m)==2+(t==a||t==b||t>=6)){
   if(m&(m>>1)&((1u<<1)|(1u<<3)|(1u<<5)|(1u<<7)))continue;
   auto g=gr;for(int i=0;i<10;i++)if(m>>i&1)edge(g,7+t,19+i);
   if(ok(g))v.push_back(m);
  }
 }
 for(int i=0;i<8;i++)ord[i]=i;
 stable_sort(ord,ord+8,[](auto i,auto j){return opts[i].size()<opts[j].size();});
 auto u=std::chrono::steady_clock::now();tot=nodes=leaf=0;walk(0,0,0);
 fprintf(stderr,"cap=%d, unresolved=%llu, maxSignatures=%d, maxMultiplicity=%d\n",ncap,numBad,maxCan,maxMultiplicity);
 fprintf(stderr,"case %d %d  nodes=%llu leaves=%llu verified=%llu  sec=%.2f\n",a,b,nodes,leaf,tot,chrono::duration<double>(chrono::steady_clock::now()-u).count());
}
int main(int argc,char**argv){
 if(argc!=3){fprintf(stderr,"usage: one_double <a> <b>\n");return 2;}
 int a=atoi(argv[1]), b=atoi(argv[2]);int expected=(a==0&&b==1?71616:a==0&&b==2?140154:a==0&&b==4?122588:a==5&&b==4?7436:-1);
 if(expected<0)return 2;
 lim=0;skipN=0;verbose=false;ncap=19;
 gen(a,b);
 if(tot!=static_cast<unsigned>(expected)||numBad||maxMultiplicity>2)return 1;
 return 0;
}

