#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;using Z=unsigned;using U=unsigned long long;int n,W[24][24];Z nm[24],ms[1000];int ty[1000],q[1000][24];vector<array<int,6>> ps[2];int bit(Z a){return __builtin_popcount(a);}bool elig(int i,int j){if(bit(ms[i]&ms[j])>1)return false;Z s=ms[i],t=ms[j];while(s){int k=__builtin_ctz(s);s&=s-1;if(!q[j][k])return false;}while(t){int k=__builtin_ctz(t);t&=t-1;if(!q[i][k])return false;}return true;}
struct Inside{array<int,6> w;vector<array<Z,6>> sol;int C[6][6];int EE[6][6]{};void calc(){
 vector<pair<int,int>> ed;for(int i=0;i<6;i++)for(int j=0;j<i;j++){C[i][j]=C[j][i]=bit(ms[w[i]]&ms[w[j]]);if(elig(w[i],w[j]))ed.emplace_back(i,j);}
 for(Z m=0;m<(1u<<ed.size());m++){array<Z,6>r{};for(int i=0;i<(int)ed.size();i++)if(m>>i&1){auto[a,b]=ed[i];r[a]|=1u<<b;r[b]|=1u<<a;}
 bool ok=true;for(int i=0;i<6&&ok;i++){for(int j=0;j<i;j++)if(bit(r[i]&r[j])+C[i][j]+(r[i]>>j&1)>2)ok=false;
 int v[24]{};Z x=r[i];while(x){int j=__builtin_ctz(x);x&=x-1;Z y=ms[w[j]];while(y){int a=__builtin_ctz(y);y&=y-1;if(++v[a]>q[w[i]][a])ok=false;}}}
 if(ok){assert(bit(m)<=4);sol.push_back(r);}}
 }};
vector<Inside>ins[2];long long nraw=0,nreal=0;int orient,id0,id1;long long freq[6],pass[6],calls=0;int selectId[12];Z adj[12],att[6];int capacity[12][24],bc[6][6],need[6],tdeg[6];Z aa[6],bb[6],dom[6][64];int dm[6];bool doextra=false;
bool localtest(){for(int i=0;i<12;i++){for(int j=0;j<i;j++)if(bit(ms[selectId[i]]&ms[selectId[j]])+bit(adj[i]&adj[j])+(adj[i]>>j&1)>2)return false;
 for(int v=0;v<24;v++){int use=0;Z r=adj[i];while(r){int j=__builtin_ctz(r);r&=r-1;use+=(ms[selectId[j]]>>v&1);}if(use>q[selectId[i]][v])return false;}}
 return true;}
bool stop=false;long long cap,valid0=0,valid1=0;int kfail=0;
static Z option[1000];static bool labelok[1000];static int idxneed[12][24],qty[12],rel[12][12],sgn[1000];static int remq[24][24];long long substats[9]{},nfails[9]{},fnode=0,budgetu=0,sm1=0,sm2=0;vector<array<int,6>> zbank[2];int lowcat=3;long long fbudget=20000;
bool xstar(int i,int k,int s,const vector<int>&opts,Z rem1,Z rem2,vector<int>&picked){
 if(k==0)return rem1==0&&s==0;
 if(++budgetu>fbudget)return true;
 fnode++;if(abs(s)>k)return false;
 int jbest=-1,sl=999,want=0;vector<int> block;
 for(Z tr=rem1;tr;tr&=tr-1){int u=__builtin_ctz(tr),req=1+(rem2>>u&1);vector<int> o;for(int v:opts)if(ms[v]>>u&1)o.push_back(v);int slack=o.size()-req;if(slack<0)return false;if(slack<sl){sl=slack;want=req;block.swap(o);jbest=u;}}
 if(jbest<0)return false;
 vector<int> dont;
 for(int idx=0;idx<=(int)block.size()-want;idx++){int w=block[idx];if(ms[w]&~rem1)continue;if(k==1&&sgn[w]!=s)continue;Z m=ms[w],nr=rem1&~(m&~rem2),nd=rem2&~m;vector<int> o;for(int z:opts)if((ms[z]&~nr)==0&&bit(ms[z]&m)<2&&find(dont.begin(),dont.end(),z)==dont.end())o.push_back(z);
 picked.push_back(w);if(xstar(i,k-1,s-sgn[w],o,nr,nd,picked))return true;picked.pop_back();dont.push_back(w);}
 return false;
}
bool extra(){substats[0]++;int deg0=0;for(int i=0;i<6;i++)deg0+=bit(adj[i]&63);if(deg0/2<lowcat)return false;substats[1]++;
 for(int a=0;a<12;a++){qty[a]=8-bit(adj[a]);for(int b=0;b<a;b++)rel[a][b]=rel[b][a]=2-int(adj[a]>>b&1)-bit(ms[selectId[a]]&ms[selectId[b]])-bit(adj[a]&adj[b]);
  for(int u=0;u<24;u++){int k=q[selectId[a]][u];for(int b=0;b<12;b++)if(adj[a]>>b&1)k-=ms[selectId[b]]>>u&1;assert(k>=0);idxneed[a][u]=k;}}
 vector<int> can[12];int wclass[30]{};unsigned bby[12]{},tby[12]{};for(int a=0;a<12;a++)for(int u=0;u<24;u++){if(idxneed[a][u])bby[a]|=1u<<u;if(idxneed[a][u]==2)tby[a]|=1u<<u;}
 for(int w=0;w<n;w++){option[w]=0;if(ty[w]==19||ty[w]==21)continue;if(!labelok[w])continue;int match[12];Z avail=0;
  for(int i=0;i<12;i++){match[i]=bit(ms[w]&ms[selectId[i]]);if((ms[w]&~bby[i])==0&&elig(w,selectId[i]))avail|=1u<<i;}
  const int s=sgn[w];bool valid=!s;Z poss=0;
  for(Z x=avail;x;x=(x-1)&avail){
   if(bit(x&63)-bit(x>>6)!=s)continue;
   bool good=true;Z touched=0,two=0;
   for(int a=0;a<12&&good;a++){
    if(match[a]+bit(x&adj[a])+int(x>>a&1)>2){good=false;break;}
    if(!(x>>a&1))continue;for(Z z=x&((1u<<a)-1);z;z&=z-1)if(!rel[a][__builtin_ctz(z)]){good=false;break;}
    if(!good)break;Z q0=ms[selectId[a]];if(two&q0){good=false;break;}two|=touched&q0;touched|=q0;
   }if(!good)continue;for(Z a=touched;a;a&=a-1){int u=__builtin_ctz(a);if(q[w][u]<1+int(two>>u&1)){good=false;break;}}if(!good)continue;
   valid=true;poss|=x;if(poss==avail)break;
  }
  option[w]=poss;if(valid)wclass[ty[w]]++;for(Z r=poss;r;r&=r-1)can[__builtin_ctz(r)].push_back(w);
 }
 for(unsigned c:{17u,22u,24u,28u})if(wclass[c]<3){nfails[0]++;return false;}substats[2]++;
 for(int s=0;s<2;s++){bool ok=false;Z req=s?4032:63;for(const auto&zw:zbank[s]){Z mask=0;bool fits=true;for(int w:zw){if(!option[w]){fits=false;break;}mask|=option[w];}if(fits&&(mask&req)==req){ok=true;break;}}if(!ok){nfails[1+s]++;return false;}}substats[3]++;
 vector<int> seq(12);for(int i=0;i<12;i++)seq[i]=i;stable_sort(seq.begin(),seq.end(),[&](int a,int b){return qty[a]!=qty[b]?qty[a]<qty[b]:can[a].size()<can[b].size();});
 for(int a:seq){if((int)can[a].size()<qty[a]){nfails[3]++;return false;}budgetu=0;vector<int>pp;if(!xstar(a,qty[a],a<6?1:-1,can[a],bby[a],tby[a],pp)){nfails[4]++;return false;}if(budgetu>fbudget)substats[7]++;}
 substats[4]++;printf("SURV");for(int a=0;a<12;a++)printf(" %d",selectId[a]);printf(" Y");for(int a=0;a<12;a++)printf(" %u",adj[a]);puts("");fflush(stdout);return true;}

void cross(int i,int e){if(stop)return;calls++;
 if(i==6){for(int j=0;j<6;j++)if(tdeg[j])return;nraw++;if(!localtest())return;freq[e]++;nreal++;if(!doextra||extra()){pass[e]++;valid1++;if(cap&&valid1>=cap)stop=true;}return;}
 for(int f=0;f<dm[i];f++){Z x=dom[i][f];bool ok=true;for(int j=0;j<6;j++){if(x>>j&1){if(!tdeg[j])ok=false;}else if(tdeg[j]>5-i)ok=false;}if(!ok)continue;
 for(int j=0;j<i;j++)if(bit(x&att[j])>bc[i][j]){ok=false;break;}if(!ok)continue;
 // Full row of a positive-side vertex is now known. Test all cross common-neighbour capacities involving current positive row using earlier positive rows and all known negative edges.
 att[i]=x;adj[i]=aa[i]|(x<<6);for(int j=0;j<6;j++)if(x>>j&1){adj[6+j]|=1u<<i;tdeg[j]--;}
 for(int a=0;a<=i&&ok;a++){for(int j=0;j<6;j++)if(bit(adj[a]&adj[6+j])+(adj[a]>>(6+j)&1)>2){ok=false;break;}} // old words on opposite shores have no common big site
 if(ok)cross(i+1,e);for(int j=0;j<6;j++)if(x>>j&1){adj[6+j]^=1u<<i;tdeg[j]++;}adj[i]=aa[i];
 }}
void drive(Inside&L,Inside&R){
 for(int k=0;k<6;k++)selectId[k]=L.w[k],selectId[6+k]=R.w[k];Z el[6]{};for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(elig(L.w[i],R.w[j]))el[i]|=1u<<j;
 for(int w=0;w<n;w++){sgn[w]=(ty[w]==17||ty[w]==24)-(ty[w]==22||ty[w]==28);labelok[w]=1;for(int i=0;i<12;i++)if(bit(ms[w]&ms[selectId[i]])>=3)labelok[w]=0;for(Z v=ms[w];v;v&=v-1){int a=__builtin_ctz(v);for(Z z=v&(v-1);z;z&=z-1){int b=__builtin_ctz(z),used=0;for(int i=0;i<12;i++)if((ms[selectId[i]]>>a&1)&&(ms[selectId[i]]>>b&1))used++;if(used>=remq[a][b])labelok[w]=0;}}}for(auto&a:L.sol){int e=0;for(int i=0;i<6;i++)e+=bit(a[i]);e/=2;for(auto&b:R.sol){int n2=0;for(int j=0;j<6;j++)n2+=bit(b[j]);if(n2!=2*e)continue;
 bool ok=true;for(int i=0;i<6;i++){aa[i]=a[i];bb[i]=b[i];adj[i]=a[i];adj[i+6]=b[i]<<6;tdeg[i]=bit(b[i])+1;for(int j=0;j<i;j++)bc[i][j]=2-bit(a[i]&a[j])-L.C[i][j]-(a[i]>>j&1);}
 for(int i=0;i<6&&ok;i++){dm[i]=0;for(Z x=el[i];;x=(x-1)&el[i]){if(bit(x)==bit(a[i])+1){bool op=true;for(int j=0;j<6&&op;j++)if(x>>j&1)for(int k=0;k<j;k++)if((x>>k&1)&&R.C[j][k]+(b[j]>>k&1)+bit(b[j]&b[k])>=2)op=false;
 if(op){Z one=0,two=0;int qq[24]{};for(int j=0;j<6;j++){if(a[i]>>j&1)for(Z u=ms[L.w[j]];u;u&=u-1)qq[__builtin_ctz(u)]++;if(x>>j&1)for(Z u=ms[R.w[j]];u;u&=u-1)qq[__builtin_ctz(u)]++;}for(int k=0;k<24;k++)if(qq[k]>q[L.w[i]][k])op=false;}if(op)dom[i][dm[i]++]=x;}if(!x)break;}if(!dm[i])ok=false;}
 if(ok)cross(0,e);if(stop)return;}}
}
int main(int argc,char**argv){assert(scanf("%d",&n)==1);int u;for(auto&r:remq)for(int&v:r)assert(scanf("%d",&v)==1);for(int i=0;i<30;i++)assert(scanf("%d",&u)==1);for(int i=0;i<n;i++){assert(scanf("%d",ty+i)==1);for(int z=0;z<4;z++){assert(scanf("%d",&u)==1);ms[i]|=1u<<u;}}
 for(int i=0;i<24;i++){int x;assert(scanf("%d",&x)==1);for(int j=0;j<x*10;j++)assert(scanf("%d",&u)==1);}for(int i=0;i<24;i++)for(int j=0;j<24;j++){assert(scanf("%d",&W[i][j])==1);if(W[i][j])nm[i]|=1u<<j;}
 for(int i=0;i<n;i++)for(int j=0;j<24;j++)q[i][j]=2-(ms[i]>>j&1)-bit(nm[j]&ms[i]);
 FILE*f=fopen(argv[1],"r");char l[800];while(fgets(l,800,f)){if(l[0]!='P')continue;int t;array<int,6>w;int v=sscanf(l,"P %d %d %d %d %d %d %d",&t,&w[0],&w[1],&w[2],&w[3],&w[4],&w[5]);if(t!=19&&t!=21)continue;assert(v==7);ps[t==21].push_back(w);}fclose(f);for(int u=0;u<2;u++)for(auto&w:ps[u]){Inside z;z.w=w;z.calc();ins[u].push_back(z);}assert(ins[0].size()==37&&ins[1].size()==37);int lo=atoi(argv[2]),hi=atoi(argv[3]);cap=argc>4?atoll(argv[4]):0;doextra=argc>5&&atoi(argv[5]);for(int s=0;s<2;s++){char name[20];sprintf(name,"sideZ%d.txt",s);FILE*f=fopen(name,"r");assert(f);array<int,6>w;while(fscanf(f,"%d%d%d%d%d%d",&w[0],&w[1],&w[2],&w[3],&w[4],&w[5])==6)zbank[s].push_back(w);fclose(f);assert(zbank[s].size()==2446);}if(argc>6)lowcat=atoi(argv[6]);if(argc>7)fbudget=atoll(argv[7]);for(int k=lo;k<hi;k++){stop=false;valid1=0;drive(ins[0][k/37],ins[1][k%37]);if((k-lo)%37==0||k+1==hi){printf("PAIR %d %lld %lld %lld %lld",k,calls,nraw,nreal,valid1);for(int j=0;j<5;j++)printf(" %lld",freq[j]);puts("");if(doextra){printf("EXTRA");for(int i=0;i<8;i++)printf(" %lld",substats[i]);printf(" FAIL");for(int i=0;i<5;i++)printf(" %lld",nfails[i]);printf(" N %lld\n",fnode);}fflush(stdout);}}}

