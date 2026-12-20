#include <cstdio>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdint>
#include <cassert>
using namespace std;
int n,Q[24][24],quota[30],ty[1250],forced[1250],act[1250],per[1250][4];unsigned maskW[1250];
vector<array<unsigned char,30>> banks[24];vector<int> incident[24];
long long nodes=0,sats=0;int changed=0,why=0;static const int MAXP=240;
struct Star{
 int m=0;int ids[MAXP],T[MAXP];unsigned V[MAXP];int veto[MAXP][15],bad[MAXP][MAXP];
 int target[24],countType[30],co[MAXP],path[10],did=0;bool support[MAXP]{};int forcedHere[10],nf=0,orig;
 bool take(int i){if(co[i]||countType[T[i]]==0)return false;unsigned x=V[i];while(x){int k=__builtin_ctz(x);x&=x-1;if(!target[k])return false;}return true;}
 void update(int i,int dir){unsigned x=V[i];while(x){int k=__builtin_ctz(x);x&=x-1;target[k]-=dir;}countType[T[i]]-=dir;for(int j=0;j<m;j++)if(bad[i][j])co[j]+=dir;
 if(dir>0)path[did++]=i;else did--;}
 bool dfs(){
  nodes++;if(did==10){for(int j=0;j<10;j++)support[path[j]]=true;sats++;return true;}
  int bestCost=1000000,best=-1;int op[54][MAXP],nopt[54]{};int demand[54];
  for(int j=0;j<24;j++)demand[j]=target[j];for(int j=0;j<30;j++)demand[24+j]=countType[j];
  for(int j=0;j<m;j++)if(take(j)){unsigned x=V[j];while(x){int k=__builtin_ctz(x);x&=x-1;op[k][nopt[k]++]=j;}int t=24+T[j];op[t][nopt[t]++]=j;}
  for(int k=0;k<54;k++)if(demand[k]){if(nopt[k]<demand[k])return false;int cost=nopt[k]-demand[k];if(cost<bestCost||(cost==bestCost&&demand[k]==1)){best=k;bestCost=cost;}}
  assert(best>=0);int cnt=nopt[best],need=demand[best];
  for(int j=0;j<cnt;j++){
   // At least one candidate with the chosen pivot must occur. Exclude prior tried
   // alternatives from this pivot call to prevent permuting the same chosen set.
   if(cnt-j<need)break;int i=op[best][j];update(i,1);bool r=dfs();update(i,-1);
   if(r){for(int a=0;a<j;a++)co[op[best][a]]--;return true;}co[i]++;
  }
  for(int j=0;j<=cnt-need;j++)co[op[best][j]]--;return false;
 }
 bool run(int site){
  for(int i:incident[site])if(act[i]){ids[m]=i;T[m]=ty[i];V[m]=maskW[i]^(1u<<site);if(forced[i]){if(nf==10)return false;forcedHere[nf++]=m;}m++;assert(m<MAXP);}
  if(m<10)return false;
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)bad[i][j]=__builtin_popcount(V[i]&V[j])>=2;
  for(auto &prof:banks[site]){
   memcpy(target,Q[site],sizeof target);target[site]=0;for(int i=0;i<30;i++)countType[i]=prof[i];
   memset(co,0,sizeof co);did=0;bool ok=true;
   for(int j=0;j<nf;j++){int i=forcedHere[j];if(!take(i)){ok=false;break;}update(i,1);}
   if(!ok)continue;
   if(nf==10){dfs();continue;}
   for(int i=0;i<m;i++)if(!support[i]&&take(i)){update(i,1);dfs();update(i,-1);}
  }
  bool some=false;for(int i=0;i<m;i++){if(support[i])some=true;else{if(forced[ids[i]])return false;act[ids[i]]=0;changed++;}}
  return some;
 }
};
bool capgroup(const vector<int>&vs,int q){
 int a=0,b=0;for(int i:vs){a+=act[i];b+=forced[i];}
 if(a<q||b>q)return false;
 if(a==q)for(int i:vs)if(act[i]&&!forced[i]){forced[i]=1;changed++;}
 if(b==q)for(int i:vs)if(act[i]&&!forced[i]){act[i]=0;changed++;}
 return true;
}

// Global postpass; every branch chooses the earliest still-possible selected
// footprint in an unsatisfied equality/cell, so its children exhaust completions.
std::vector<int> gp[325],cell[24][30],pairsTC[1250];int bq[325],ng=0;
std::vector<int> kill3[1250];long long gNodes=0,foundCount=0,gmax=0;int gcut=0,gfind=1;
struct DG{signed char st[1250];};  // 0 excluded, 1 possible, 2 required
long long examined=0,stepC[3]{},single[3]{};
std::vector<std::vector<int>> erows;std::vector<int> erhs;int pchoice=-1;long long prows=0,pbad=0,pforced=0;
void pprep(){
 for(int i=0;i<ng;i++){erows.push_back(gp[i]);erhs.push_back(bq[i]&1);}
 for(int i=0;i<24;i++){
 unsigned base=0,vec[30]{},allowed=0;
 for(int t=0;t<30;t++){if(banks[i][0][t]&1)base|=1u<<t;if(!cell[i][t].empty())allowed|=1u<<t;}
 for(auto&p:banks[i]){unsigned x=base;for(int t=0;t<30;t++)if(p[t]&1)x^=1u<<t;
  while(x){int j=__builtin_ctz(x);if(!vec[j]){vec[j]=x;break;}x^=vec[j];}}
 for(int f=0;f<30;f++)if(!vec[f]&&(allowed>>f&1)){
  unsigned x=1u<<f;for(int j=29;j>=0;j--)if(vec[j]&&__builtin_parity(vec[j]&x))x^=1u<<j;
  vector<int> row;for(int t=0;t<30;t++)if(x>>t&1)row.insert(row.end(),cell[i][t].begin(),cell[i][t].end());
  if(!row.empty()){erows.push_back(row);erhs.push_back(__builtin_parity(x&base));}
 }
 }
}
int gauss(DG& d){
 pchoice=-1;int m=0,ons=0,l2[1250],act2[1250];for(int i=0;i<n;i++)if(d.st[i]==1){l2[i]=m;act2[m++]=i;}else if(d.st[i]==2)ons++;
 if(m==0||m>490)return 0;prows++;
 const int MAX=490,LW=8;using U=unsigned long long;int nw=(m+63)/64;U a[MAX][LW]{};signed char aa[MAX];memset(aa,-1,sizeof aa);
 for(int z=0;z<(int)erows.size();z++){U v[LW]{};int rhs=erhs[z];for(int x:erows[z]){if(d.st[x]==1){int j=l2[x];v[j>>6]^=1ULL<<(j&63);}else rhs^=d.st[x]>>1;}
 bool done=false;for(int s=0;s<nw;s++){while(v[s]){int j=(s<<6)+__builtin_ctzll(v[s]);if(aa[j]<0){memcpy(a[j]+s,v+s,(nw-s)*8);aa[j]=rhs;done=true;break;}
  for(int t=s;t<nw;t++)v[t]^=a[j][t];rhs^=aa[j];}if(done)break;}
 if(!done&&rhs){pbad++;return -1;}}
 // Back substitution, retaining only genuine free columns, then fix all constants.
 int weights[MAX]{},dof=0,force=0;
 for(int j=m-1;j>=0;j--){if(aa[j]<0){dof++;continue;}int sj=j>>6;a[j][sj]^=1ULL<<(j&63);
  for(int s=sj;s<nw;s++){U vv=a[j][s];while(vv){int k=(s<<6)+__builtin_ctzll(vv);vv&=vv-1;if(aa[k]>=0){
     // A solved pivot k has only free coordinates after substitution. Its row has no k term.
     a[j][s]^=1ULL<<(k&63);for(int h=s;h<nw;h++)a[j][h]^=a[k][h];aa[j]^=aa[k];}
   }}
  bool any=false;for(int s=sj;s<nw;s++){U v=a[j][s];any|=bool(v);while(v){int k=(s<<6)+__builtin_ctzll(v);v&=v-1;assert(aa[k]<0);weights[k]++;}}
  if(!any){d.st[act2[j]]=aa[j]?2:0;force++;}
 }
 if(force){pforced+=force;return 1;}
 if(dof>0&&dof<=40){int b=-1;for(int i=0;i<m;i++)if(aa[i]<0&&(b<0||weights[i]>weights[b]))b=i;pchoice=act2[b];}
 return 0;
}

int stay[24][24],Sneeded[1250][24],fcCalls=0;unsigned SUM0[1250],SUM2[1250];static unsigned long long eligibleF[1250][20],fby[24][20];long long farbad=0,farnodes=0,faruk=0;
void fprep(){
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)assert(scanf("%d",&stay[i][j])==1);
 for(int y=0;y<n;y++){unsigned w=maskW[y];for(int u=0;u<24;u++){int need=2-int(w>>u&1);for(int t=0;t<24;t++)if((w>>t&1)&&stay[u][t])need--;
  assert(need>=0&&need<=2);Sneeded[y][u]=need;if(need)SUM0[y]|=1u<<u;if(need==2)SUM2[y]|=1u<<u;if(w>>u&1)fby[u][y>>6]|=1ULL<<(y&63);}}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(__builtin_popcount(maskW[i]&maskW[j])<=1&&!(maskW[i]&~SUM0[j])&&!(maskW[j]&~SUM0[i]))eligibleF[i][j>>6]|=1ULL<<(j&63);
}
struct FR8{
 using U=unsigned long long;
 int m=0,budget=0;unsigned x[64]{};U b[24]{},conf[64]{};
 bool go(U aa,unsigned u,unsigned d){
  if(++budget>3500){faruk++;return true;}farnodes++;if(!u)return true;
  U a=aa;while(a){int j=__builtin_ctzll(a);a&=a-1;if(x[j]&~u)aa&=~(1ULL<<j);}
  int rst=999,req=0;U ops=0;unsigned zs=u;
  while(zs){int j=__builtin_ctz(zs);zs&=zs-1;int k=1+((d>>j)&1);U sch=aa&b[j];int v=__builtin_popcountll(sch)-k;if(v<0)return false;if(v<rst){rst=v;req=k;ops=sch;}}
  while(__builtin_popcountll(ops)>=req){int i=__builtin_ctzll(ops);U z=1ULL<<i;ops^=z;aa^=z;if(go(aa&~conf[i],u&~(x[i]&~d),d&~x[i]))return true;}return false;
 }
 bool test(const vector<int>&ids,int y){m=ids.size();if(m>63)return true;if(m<8)return false;
  for(int i=0;i<m;i++){x[i]=maskW[ids[i]];unsigned q=x[i];while(q){int u=__builtin_ctz(q);q&=q-1;b[u]|=1ULL<<i;}}
  for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(__builtin_popcount(x[i]&x[j])>=2)conf[i]|=1ULL<<j;
  return go((1ULL<<m)-1,SUM0[y],SUM2[y]);}
};
int fg(DG &d){
 unsigned long long active[20]{};int m=0,nw=(n+63)/64;vector<int> required;for(int i=0;i<n;i++)if(d.st[i]){active[i>>6]|=1ULL<<(i&63);m++;if(d.st[i]==2)required.push_back(i);}
 if(required.empty()||m>225)return 0;
 int best=99999,bi=-1;vector<int>gsel; // evaluate all forced rows' elementary neighbor incidence bounds
 for(int y:required){unsigned long long avail[20];int tcount=0;for(int k=0;k<nw;k++){avail[k]=active[k]&eligibleF[y][k];tcount+=__builtin_popcountll(avail[k]);}
  if(tcount<8){farbad++;return -1;}int scarcity=tcount;unsigned k0=SUM0[y];
  while(k0){int u=__builtin_ctz(k0);k0&=k0-1;int need=Sneeded[y][u],a=0;int fx=-1,fy=-1;
   for(int k=0;k<nw;k++){auto z=avail[k]&fby[u][k];a+=__builtin_popcountll(z);if(a>need)break;
    while(z){int t=k*64+__builtin_ctzll(z);z&=z-1;if(d.st[t]==1){if(fx<0)fx=t;else fy=t;}}}
   if(a<need){farbad++;return -1;}if(a==need&&fx>=0){d.st[fx]=2;if(fy>=0)d.st[fy]=2;return 1;}}
  if(tcount<=63&&scarcity<best){best=scarcity;bi=y;gsel.clear();for(int k=0;k<nw;k++){auto z=avail[k];while(z){gsel.push_back(64*k+__builtin_ctzll(z));z&=z-1;}}}
 }
 if(bi>=0){FR8 f;if(!f.test(gsel,bi)){farbad++;return -1;}}return 0;}

bool post(DG d){
 if(gcut||foundCount>=gfind)return true;
 if(++gNodes>gmax){gcut=1;return true;}
 bool ch=true;int bestv[1250],bc=1400,bd=0;int lo[24][30],hi[24][30];
 while(ch){
  ch=false;bc=1400;bd=0;
  for(int a=0;a<n;a++)if(d.st[a]==2)for(int b:kill3[a]){if(d.st[b]==2)return false;if(d.st[b]){d.st[b]=0;ch=true;}}
  auto proc=[&](const vector<int>&vs,int l,int h)->bool{
   int a=0,m=0;int free[1250];for(int i:vs){if(d.st[i]==2)m++;else if(d.st[i]==1)free[a++]=i;}
   if(a+m<l||m>h)return false;
   if(a&&a+m==l){for(int z=0;z<a;z++)d.st[free[z]]=2;ch=true;}
   else if(a&&m==h){for(int z=0;z<a;z++)d.st[free[z]]=0;ch=true;}
   else if(l>m&&a&&a-(l-m)+1<bc-bd+1){memcpy(bestv,free,a*sizeof(int));bc=a;bd=l-m;}
   return true;
  };
  for(int k=0;k<ng;k++)if(!proc(gp[k],bq[k],bq[k]))return false;
  for(int i=0;i<24;i++){int occ[30]{},have[30]{},sz=0;
   for(int z:incident[i]){if(d.st[z])have[ty[z]]++;if(d.st[z]==2)occ[ty[z]]++;}
   for(int t=0;t<30;t++)lo[i][t]=12,hi[i][t]=-1;
   for(const auto&p:banks[i]){bool ok=true;for(int t=0;t<30;t++)if(occ[t]>p[t]||have[t]<p[t]){ok=false;break;}if(!ok)continue;sz++;for(int t=0;t<30;t++)lo[i][t]=min<int>(lo[i][t],p[t]),hi[i][t]=max<int>(hi[i][t],p[t]);}
   if(!sz)return false;
   for(int t=0;t<30;t++)if(!cell[i][t].empty()&&!proc(cell[i][t],lo[i][t],hi[i][t]))return false;
  }
  if(!ch){int f=fg(d);if(f<0)return false;if(f>0){ch=true;continue;}int g=gauss(d);if(g<0)return false;if(g>0)ch=true;}
 }
 int pv=pchoice; if(pv>=0&&bc!=1400){d.st[pv]=2;if(post(d))return true;d.st[pv]=0;return post(d);}
 if(bc==1400){int sel=0;for(int i=0;i<n;i++)sel+=d.st[i]==2;assert(sel==60);int vs[60],ct0=0;for(int i=0;i<n;i++)if(d.st[i]==2)vs[ct0++]=i;examined++;foundCount++;
  printf("MODEL");for(int i=0;i<n;i++)if(d.st[i]==2)printf(" %d",i);puts("");fflush(stdout);return foundCount>=gfind;
 }
 assert(bd>0&&bc>=bd);
 for(int q=0;q<=bc-bd;q++){int x=bestv[q];assert(d.st[x]==1);d.st[x]=2;if(post(d))return true;d.st[x]=0;}
 return false;
}

int main(int argc,char**argv){gmax=argc>1?atoll(argv[1]):50000;gfind=argc>2?atoi(argv[2]):1;assert(scanf("%d",&n)==1&&n<1250);vector<int> bypair[24][24],bt[30];
 for(int i=0;i<24;i++)for(int j=0;j<24;j++)assert(scanf("%d",&Q[i][j])==1);
 for(int i=0;i<30;i++)assert(scanf("%d",&quota[i])==1);
 for(int i=0;i<n;i++){assert(scanf("%d",&ty[i])==1);bt[ty[i]].push_back(i);act[i]=1;for(int j=0;j<4;j++){assert(scanf("%d",&per[i][j])==1);int k=per[i][j];incident[k].push_back(i);maskW[i]|=1u<<k;for(int a=0;a<j;a++)bypair[k][per[i][a]].push_back(i);}}
 for(int k=0;k<24;k++){int b;assert(scanf("%d",&b)==1);while(b--){array<unsigned char,30> row{};for(int i=0;i<10;i++){int t;assert(scanf("%d",&t)==1);row[t]++;}banks[k].push_back(row);}}
 for(int iter=0;;iter++){changed=0;
  for(int i=0;i<n;i++)if(forced[i])for(int j=0;j<n;j++)if(j!=i&&act[j]&&__builtin_popcount(maskW[i]&maskW[j])>=3){if(forced[j]){why=101;goto NO;}act[j]=0;changed++;}
  for(int i=0;i<24;i++)for(int j=0;j<i;j++)if(!capgroup(bypair[i][j],Q[i][j])){why=200+i;goto NO;}
  for(int i=0;i<30;i++)if(!capgroup(bt[i],quota[i])){why=300+i;goto NO;}
  for(int i=0;i<24;i++){Star *s=new Star();bool r=s->run(i);delete s;if(!r){why=400+i;goto NO;}}
  int a=0,b=0;for(int j=0;j<n;j++){a+=act[j];b+=forced[j];}
  if(!changed){printf("AC %d %d %d %lld %lld\n",iter,a,b,nodes,sats);
 for(int i=0;i<24;i++)for(int j=0;j<i;j++)if(Q[i][j]){gp[ng]=bypair[i][j];bq[ng++]=Q[i][j];}
 for(int t=0;t<30;t++)if(quota[t]){gp[ng]=bt[t];bq[ng++]=quota[t];}
 for(int i=0;i<n;i++){for(int j=0;j<4;j++)cell[per[i][j]][ty[i]].push_back(i);for(int z=0;z<n;z++)if(i!=z&&__builtin_popcount(maskW[i]&maskW[z])>=3)kill3[i].push_back(z);}
 pprep();fprep(); DG d{};for(int i=0;i<n;i++)d.st[i]=act[i]+forced[i];post(d);printf("GLOBAL %lld %lld %d FRONT %lld C0 %lld C1 %lld C2 %lld SINGLE %lld %lld %lld\n",gNodes,foundCount,gcut,examined,stepC[0],stepC[1],stepC[2],single[0],single[1],single[2]);printf("GF2 %lld %lld %lld F8 %lld %lld %lld\n",prows,pbad,pforced,farbad,farnodes,faruk);return 0;}
 }
 NO:printf("NO %d %lld %lld\n",why,nodes,sats);return 0;}
