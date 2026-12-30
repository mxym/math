#include <cmath>
#include <cstring>
#include <array>
#include <vector>
#include <cstdio>
#include <cassert>
#include <cstdint>
#include <set>
#include <map>
#include <algorithm>
using namespace std;using U=uint32_t;
int pc(U x){return __builtin_popcount(x);}int pop(U& x){int i=__builtin_ctz(x);x&=x-1;return i;} U bit(int a){return 1u<<a;}
U ALL=bit(28)-1;const int cor[4]={24,26,25,27};
U g[28],N[4];int Q[4][4]={{0,0,8,6},{0,4,8,2},{2,4,4,4},{3,2,8,1}};
long stages[7],nodes; int oldpair[28][28];vector<U> ext[4];int undo[28][4],want[28],leftneg[28][4],newpair[28][28];
struct Candi{int m;vector<U> opt;};
int lower[28],baseI[28],wantedroot[4],target3[2];U scoped[4],globalz;
using L=uint64_t;L lbit(int i){return 1ULL<<i;}int n1(L v){return __builtin_popcountll(v);}int take(L&v){int t=__builtin_ctzll(v);v&=v-1;return t;}
struct FF{int id,marks,fr[16],w[4][16][2];}; vector<FF>fs;vector<FF>possible; long n0=0,n1s=0,n2s=0;
U masksI[12];vector<U> wingspos[2];
bool wingpass(vector<Candi>&A,U z){
 int n=28+(int)A.size();L gg[40]={},cl[4]={scoped[0],scoped[1],scoped[2]&~z,z},neg[4]={N[0],N[1],N[2],N[3]},pos[4];
 for(int t=0;t<28;t++)gg[t]=g[t];
 for(int t=28;t<n;t++){U m=masksI[t-28];gg[t]=m;cl[0]|=lbit(t);
  for(U x=m;x;)gg[pop(x)]|=lbit(t);for(int h=0;h<4;h++)if(A[t-28].m>>h&1)neg[h]|=lbit(t);}
 for(int h=0;h<4;h++)pos[h]=bit(cor[(h-1)&3])|bit(cor[(h+1)&3]);
 int cs[40][4],ns[40][4],ty[40];L shared[40]={};int demand[40][4]={},supply[40][4]={};
 for(int t=0;t<n;t++){int c=0;while(!(cl[c]&lbit(t)))c++;
  ty[t]=c;for(int f=0;f<4;f++){
   cs[t][f]=Q[c][f]-n1(gg[t]&cl[f]);if(cs[t][f]<0)return false;
   ns[t][f]=4+4*(int(!!(pos[f]&lbit(t)))-int(!!(neg[f]&lbit(t))))+n1(gg[t]&pos[f])-n1(gg[t]&neg[f]);if(ns[t][f]<0)return false;
   if(c==0)demand[t][f]=ns[t][f];
  }
  for(int u=0;u<t;u++){int q=2-int(!!(gg[t]&lbit(u)))-n1(gg[t]&gg[u]);if(q<0)return false;if(!q){shared[t]|=lbit(u);shared[u]|=lbit(t);}}
 }
 for(int side=0;side<2;side++){int c=1+side*2;
  for(U x:wingspos[side]){
   int num=n1(x&cl[0]);if(num>3)continue;
   bool ok=1;L allowed=0;for(U a=x;a;){int t=pop(a);if(shared[t]&x)ok=0;}if(!ok)continue;
   for(int t=28;t<n;t++)if(!(shared[t]&x)&&n1(gg[t]&x)<=1)allowed|=lbit(t);
   for(int h=0;h<4;h++){if(h==((c+2)&3))continue;int mark=0;
    for(U v=x;v;){int t=pop(v);if(!ns[t][h])mark=1;}if(mark)continue;
    L seen=0;for(L extra=allowed;;extra=(extra-1)&allowed){
     int k=num+n1(extra);if(k==2||k==3){int cls=k;L mask=x|extra;bool yes=1;
      for(L a=mask;a&&yes;){int t=take(a);if(!cs[t][cls]||!ns[t][h]||(shared[t]&mask))yes=0;}
      for(int f=0;f<4&&yes;f++)if(n1(mask&cl[f])>Q[cls][f]||n1(mask&neg[f])>4*(h!=f)+n1(mask&pos[f]))yes=0;
      for(int t=0;t<n&&yes;t++)if(n1(gg[t]&mask)+int(!!(mask&lbit(t)))>2)yes=0;
      if(yes)seen|=mask&cl[0];
     }if(!extra)break;
    }for(L a=seen;a;)++supply[take(a)][h];
   }
  }
 }
 for(L x=cl[0];x;){int t=take(x);for(int h=0;h<4;h++)if(supply[t][h]<demand[t][h])return false;}
 return true;
}

using ll=long long;
bool certifiedNegative(int n,int A[42][42]){
 double L[42][42]{},d[42]{},x[42]{};ll w[42];for(int i=0;i<n;i++){
  for(int j=0;j<i;j++){double v=A[i][j];for(int k=0;k<j;k++)v-=L[i][k]*L[j][k]*d[k];
   L[i][j]=d[j]>1e-8?v/d[j]:0;}
  double v=A[i][i];for(int j=0;j<i;j++)v-=L[i][j]*L[i][j]*d[j];
  if(v>=-1e-7){d[i]=v>1e-8?v:0;continue;}
  x[i]=1;double mx=1;for(int j=i-1;j>=0;j--){x[j]=0;for(int k=j+1;k<=i;k++)x[j]-=L[k][j]*x[k];mx=std::max(mx,std::abs(x[j]));}
  for(const int scale:{16,256,4096,65536,1048576,67108864}){
   for(int j=0;j<=i;j++)w[j]=llround(x[j]*scale/mx);__int128 val=0;
   for(int j=0;j<=i;j++){val+=(__int128)A[j][j]*w[j]*w[j];for(int k=0;k<j;k++)val+=(__int128)2*A[j][k]*w[j]*w[k];}
   if(val<0)return true;
  }
  // No contradictory integer witness found: never use floating-point sign by itself.
  return false;
 }return false;
}
struct Tstat{array<int,4>v;int dot[4][4]{};};
int origs;long screens[5];
bool grams(vector<Candi>& A,U z){
 int k=A.size(),n=28+k,nn=n-2;L gg[40]={},neg[4]={N[0],N[1],N[2],N[3]},pos[4],I=scoped[0],E=scoped[1];
 int y[4]={5,5,5,5};int countI[4]={pc(scoped[0]&4092),!!(globalz&bit(26)),pc(scoped[0]&(4092u<<12)),!!(globalz&bit(27))};
 for(int t=0;t<28;t++)gg[t]=g[t];for(int j=0;j<k;j++){int t=28+j;I|=lbit(t);gg[t]=masksI[j];for(U a=masksI[j];a;)gg[pop(a)]|=lbit(t);for(int i=0;i<4;i++)if(A[j].m>>i&1){
   neg[i]|=lbit(t);if(!(masksI[j]&(3u<<26)))y[i]--;}}
 for(int i=0;i<4;i++)pos[i]=bit(cor[(i+1)&3])|bit(cor[(i+3)&3]);
 int G[42][42]={},ii=0,charge[6]={4,1,2,2,2,2};
 vector<int>keep;for(int j=0;j<n;j++)if(j!=24&&j!=25)keep.push_back(j);
 for(auto t:keep){int jj=0;for(auto u:keep)G[ii][jj++]=27*(t==u)+1-9*int(gg[t]>>u&1);
  for(int f=0;f<6;f++){int b=f==0?-2*int(I>>t&1)-int(E>>t&1):f==1?int(I>>t&1)-int(z>>(t<28?t:0)&1)*(t<28):int(pos[f-2]>>t&1)-int(neg[f-2]>>t&1);
   G[ii][nn+f]=G[nn+f][ii]=63*b+7*charge[f];}
  ii++;}
 G[nn][nn]=63*66-77*16;G[nn+1][nn+1]=63*33-77;G[nn][nn+1]=G[nn+1][nn]=63*(-22)-77*4;
 if(certifiedNegative(nn+2,G)){++screens[0];return false;}
 vector<Tstat> opts[2];int base[4][4]={},nI[4],v0[4];
 for(int i=0;i<4;i++){nI[i]=n1(neg[i]&I);v0[i]=y[i]+n1(neg[i]&E);for(int j=0;j<4;j++)
  base[i][j]=n1(neg[i]&neg[j])+n1(pos[i]&pos[j])-n1(neg[i]&pos[j])-n1(neg[j]&pos[i])+(i==j?y[i]:0);}
 for(int side=0;side<2;side++){int c=2*side+1,h=(c+1)&3,j=(c+3)&3,ic=countI[c];
  for(int a=ic;a<=4-ic;a++)for(int b=0;b<=6+ic-a;b++){int bb=6+ic-a-b;
   int E2=5-a-b,E3=5-a-bb,E1=a-ic;if(min(E1,min(E2,E3))<0)continue;Tstat t{};
   for(auto [m,z]:vector<pair<int,int>>{{1<<c,a},{1<<h,b},{1<<j,bb},{(1<<h)|(1<<j),E1},{(1<<c)|(1<<h),E2},{(1<<c)|(1<<j),E3}})for(int i=0;i<4;i++)if(m>>i&1){
      if(pc(m)==2)t.v[i]+=z;for(int jj=0;jj<4;jj++)if(m>>jj&1)t.dot[i][jj]+=z;}
   opts[side].push_back(t);}}
 for(auto p:opts[0])for(auto q:opts[1]){
  int Gm[4][4]{};
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)Gm[i][j]=base[i][j]+p.dot[i][j]+q.dot[i][j];
  if(26-Gm[0][2]<14||26-Gm[0][2]>17)continue;
  for(int i=0;i<4;i++){assert(Gm[i][i]==26&&Gm[1][3]==26-origs);int v=v0[i]+p.v[i]+q.v[i];
   G[nn+i+2][nn]=G[nn][nn+i+2]=63*(2*nI[i]+v)-77*8;
   G[nn+i+2][nn+1]=G[nn+1][nn+i+2]=63*(2*v-3*nI[i])-77*2;
   for(int j=0;j<4;j++)G[nn+i+2][nn+j+2]=63*Gm[i][j]-77*4;
  }
  if(!certifiedNegative(nn+6,G)){screens[2]++;return true;}
 }screens[1]++;return false;
}

bool fill(vector<Candi>& A,int ix){
 ++nodes;if(ix==(int)A.size()){
  U z=0;for(int v=0;v<28;v++){if(lower[v]>0)return false;if(want[v]==0&&(scoped[2]&bit(v)))z|=bit(v);}
  U corp=15u<<24;if((z&corp)!=globalz)return false;
  for(int i=0;i<2;i++)if(pc(z&(4092u<<(12*i)))!=target3[i])return false;
  U cls[4]={scoped[0],scoped[1],scoped[2]&~z,z};
  for(int i=0;i<28;i++){int c=0;while(!(cls[c]&bit(i)))c++;for(int j=0;j<4;j++)if(pc(g[i]&cls[j])>Q[c][j])return false;}
  bool accept=false;
  for(auto &F:possible){bool a=true;for(int k:{0,2}){
   int HH[16][2]={};for(U V=(4092u<<(6*k));V;){int t=pop(V),m=0;for(int j=0;j<4;j++)if(N[j]&bit(t))m|=1<<j;HH[m][(z>>t)&1]++;}
   if(memcmp(HH,F.w[k],sizeof(HH)))a=false;
  }if(a){accept=true;break;}}if(!accept)return false;
  ++stages[5];if(!grams(A,z))return false;if(!wingpass(A,z))return false;
  printf("C %d 0 0 %d %u %u",origs,(int)A.size(),globalz,z);for(U v:scoped)printf(" %u",v);for(U v:N)printf(" %u",v);for(U v:g)printf(" %u",v);
  for(int j=0;j<(int)A.size();j++)printf(" %d %u",A[j].m,masksI[j]);puts("");return false;
 }
 int rem=A.size()-ix;U must=0;
 for(int v=0;v<28;v++){if(lower[v]>rem)return false;if(lower[v]==rem)must|=bit(v);}
 for(auto S:A[ix].opt){if(must&~S)continue;int m=A[ix].m;bool ok=1;for(U k=S;k&&ok;){int v=pop(k);if(!want[v])ok=0;for(int i=0;i<4;i++)if((m>>i&1)&&!leftneg[v][i])ok=0;for(U l=k;l;){int w=pop(l);if(newpair[v][w]>=oldpair[v][w])ok=0;}}if(!ok)continue;
  for(U k=S;k;){int v=pop(k);--want[v];--lower[v];for(int i=0;i<4;i++)leftneg[v][i]-=m>>i&1;for(U l=k;l;)++newpair[v][pop(l)];}
  masksI[ix]=S;if(fill(A,ix+1))return true;
  for(U k=S;k;){int v=pop(k);++want[v];++lower[v];for(int i=0;i<4;i++)leftneg[v][i]+=m>>i&1;for(U l=k;l;)--newpair[v][pop(l)];}
 }return false;
}
map<pair<int,int>,long>hist;
struct Types{U x,e,d;};struct Profi{int g;array<int,6>fr;};
vector<Profi> prof;
void ck(int id,int r,int b0,int b1){
 U L=3|(3u<<12),nearL=0;for(U q=L;q;)nearL|=g[pop(q)];
 for(int h=0;h<2;h++){int a=cor[2*h+1];wingspos[h].clear();
 for(U iu=g[24]&~(3u<<26);iu;){int i=pop(iu);for(U ku=g[25]&~(3u<<26);ku;){int k=pop(ku);U S=bit(i)|bit(k)|bit(a);if((g[i]&bit(a))||(g[k]&bit(a))||oldpair[i][a]!=1||oldpair[k][a]!=1||oldpair[i][k]<1)continue;
 bool ok=1;for(int v=0;v<28;v++)if(pc(S&g[v])+(S>>v&1)>2)ok=0;if(ok)wingspos[h].push_back(S);}}}
 vector<Types> xs[2]; U wings[2];
 for(int s=0;s<2;s++){
  U v=4092u<<(12*s),opts=v&~nearL; wings[s]=v;
  for(U x=opts;x;x=(x-1)&opts)if(pc(x)==4){
   bool ok=1;for(U k=x;k;){int n=pop(k);if(g[n]&k)ok=0;}if(!ok)continue;
   U plus=v&~(b0|b1|x),d=v&b0&b1&x,e=v&~(b0^b1^x);
   if(plus||pc(d)>1||pc(e)!=4-2*pc(d))continue;
   xs[s].push_back({x,e,d});
  }
 }
 for(auto a:xs[0])for(auto b:xs[1]){
  U d=a.d|b.d|L,e=a.e|b.e;bool ok=1;
  for(int i=0;i<28;i++)if(d&bit(i)?(g[i]&(d|e)):((e&bit(i))&&((g[i]&d)||pc(g[i]&e)>4)))ok=0;
  if(!ok)continue;++stages[0];
  N[0]=L|a.x|bit(25);N[1]=b0;N[2]=L|b.x|bit(24);N[3]=b1;
  for(int v=0;v<28&&ok;v++)for(int i=0;i<4;i++){
    int pos=(v==cor[(i+1)%4]||v==cor[(i+3)%4]),sign=pos-int((N[i]>>v)&1);
    if(pc(g[v]&N[i])>4+4*sign+pc(g[v]&(bit(cor[(i+1)%4])|bit(cor[(i+3)%4]))))ok=0;
  }
  if(!ok)continue;++stages[1];
  int base[28][4];
  for(int v=0;v<28;v++)for(int i=0;i<4;i++)base[v][i]=4+4*(int(v==cor[(i+1)%4]||v==cor[(i+3)%4])-int((N[i]>>v)&1))+pc(g[v]&(bit(cor[(i+1)%4])|bit(cor[(i+3)%4])))-pc(g[v]&N[i]);
  vector<U> choices[3][16];
  for(auto c:{1,3,-1}){
    int h=c<0?2:c/2;
    for(U iu=g[24];iu;){int i=pop(iu);for(U ju=iu;ju;){int j=pop(ju);if((g[i]&bit(j))||pc(g[i]&g[j])!=1)continue;U A=bit(i)|bit(j);if((A&(bit(26)|bit(27)))!=(c<0?0:bit(cor[c])))continue;
    for(U ku=g[25];ku;){int k=pop(ku);for(U lu=ku;lu;){int l=pop(lu);if((g[k]&bit(l))||pc(g[k]&g[l])!=1)continue;U B=bit(k)|bit(l);if((B&(bit(26)|bit(27)))!=(A&(bit(26)|bit(27))))continue;
     U S=A|B;if(S&(d|e))continue;bool ok=1;for(U v=S;v;){int p=pop(v);for(U w=v;w;)if(!oldpair[p][pop(w)])ok=0;}
     for(int v=0;v<28;v++)if(pc(S&g[v])+(S>>v&1)>2)ok=0;if(!ok)continue;
     for(int m=0;m<16;m++){if(c<0?pc(m)!=2:m!=(15^(1<<((c+2)%4))))continue;bool ys=1;
      for(int ii=0;ii<4;ii++)if(pc(S&N[ii])>4*(1-(m>>ii&1))+int((c>=0)&&(ii-c)%2!=0))ys=0;
      for(U k=S;k;){int v=pop(k);for(int ii=0;ii<4;ii++)if((m>>ii&1)&&base[v][ii]==0)ys=0;}
      if(ys)choices[h][m].push_back(S);
     }
    }} }}
  }
  for(auto t:prof){
   int k=t.g;if((pc(k)==1&&!(k&5))||k==10)continue;if(((k&1)>0)!=bool(a.d)||bool(k&4)!=bool(b.d)||t.fr[4]!=r)continue; // masks ordering (01,02,03,12,13,23)
   possible.clear();
   for(auto&F:fs){if(F.marks!=k)continue;bool ok=true;int pp=0;for(int aa=0;aa<4;aa++)for(int bb=aa+1;bb<4;bb++)if(F.fr[bit(aa)|bit(bb)]!=t.fr[pp++])ok=false;if(!ok)continue;
    for(int u:{0,2}){int counts[16]={};for(U V=(4092u<<(6*u));V;){int v=pop(V),m=0;for(int j=0;j<4;j++)if(N[j]&bit(v))m|=1<<j;counts[m]++;}for(int j=0;j<16;j++)if(counts[j]!=F.w[u][j][0]+F.w[u][j][1])ok=false;}
    if(ok)possible.push_back(F);
   }if(possible.empty())continue;
   U cm=0;for(int i=0;i<4;i++)if(k>>i&1)cm|=bit(cor[i]);globalz=cm;
   for(int side=0;side<2;side++){int c=2*side;target3[side]=4-3*(k>>c&1)-(k>>((c+1)%4)&1)-(k>>((c+3)%4)&1);}
   int pi=0,fmask[4][4]={};for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)fmask[i][j]=fmask[j][i]=t.fr[pi++];
   scoped[0]=d;scoped[1]=e;scoped[2]=ALL&~(d|e);{
    vector<array<int,2>> outside;
    for(int c:{1,3})if(k>>c&1)outside.push_back({c,15^(1<<((c+2)%4))});
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int vv=0;vv<fmask[i][j];vv++)outside.push_back({-1,(1<<i)|(1<<j)});
    vector<Candi>A;bool good=1;
    for(int v=0;v<28;v++){want[v]=((scoped[2]&bit(v))?3:0)-pc(g[v]&d);lower[v]=((scoped[2]&bit(v))?2:0)-pc(g[v]&d);if(v>=24)lower[v]=2+int(cm>>v&1)-pc(g[v]&d);for(int i=0;i<4;i++)leftneg[v][i]=base[v][i];}
    for(auto [c,m]:outside){vector<U>w;for(U S:choices[c<0?2:c/2][m]){bool ok=1;for(U k=S;k;)if(!want[pop(k)])ok=0;if(ok)w.push_back(S);}
      if(w.empty()){good=0;break;}A.push_back({m,w});}
    if(good){for(int v=0;v<28;v++)if(want[v]<0)good=0;}if(good){++stages[3];hist[{k,1}]++;memset(newpair,0,sizeof(newpair));sort(A.begin(),A.end(),[](const Candi&a,const Candi&b){return a.opt.size()<b.opt.size();});
       if(fill(A,0)){++stages[4];hist[{k,2}]++;}}
   }
  }
 }
}
int main(){FILE*ff=fopen("ff.txt","r");FF f{};while(fscanf(ff,"%d%d",&f.id,&f.marks)==2){for(int &x:f.fr)assert(fscanf(ff,"%d",&x)==1);for(auto &u:f.w)for(auto &v:u)for(int &x:v)assert(fscanf(ff,"%d",&x)==1);fs.push_back(f);}assert(fs.size()>0);set<pair<int,array<int,6>>>uniq;
 for(auto [g,fr]:vector<Profi>{{1,{1,1,1,1,1,1}},{3,{0,1,1,1,1,1}},{5,{2,0,1,1,0,1}}}){
  for(int a=0;a<4;a++)for(int d:{1,-1}){
   int tg=0,n=0;array<int,6> tf{};vector<pair<int,int>> pairs;
   for(int i=0;i<4;i++){if(g>>i&1)tg|=1<<((a+d*i+4)%4);for(int j=i+1;j<4;j++)pairs.emplace_back(i,j);}
   for(auto [i,j]:pairs){int x=(a+d*i+4)%4,y=(a+d*j+4)%4;if(x>y)swap(x,y);int idx=find(pairs.begin(),pairs.end(),make_pair(x,y))-pairs.begin();tf[idx]=fr[n++];}
   if(uniq.emplace(tg,tf).second)prof.push_back({tg,tf});
  }
 }
 int id,i,j,s,r;U b0,b1;
 int last=-1;while(scanf("%d%d%d%d%d",&id,&i,&j,&s,&r)==5){if(id!=last){fprintf(stderr,"start %d cumulative %ld/%ld terminal %ld\n",id,stages[4],stages[3],stages[5]);fflush(stderr);last=id;}for(U&q:g)scanf("%u",&q);scanf("%u%u",&b0,&b1);for(int u=0;u<28;u++)for(int v=u+1;v<28;v++)oldpair[u][v]=2-(g[u]>>v&1)-pc(g[u]&g[v]);origs=s;ck(id,r,b0,b1);}
 printf("screens %ld %ld %ld\n",screens[0],screens[1],screens[2]);printf("dfs %ld\n",nodes);for(int i=0;i<6;i++)printf("stage %d %ld\n",i,stages[i]);for(auto [k,n]:hist)printf("hist %d %d %ld\n",k.first,k.second,n);
}
