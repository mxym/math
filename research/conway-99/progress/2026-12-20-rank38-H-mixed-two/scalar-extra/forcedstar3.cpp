#include <cmath>
#include <array>
#include <vector>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <string>
#include <map>
#include <numeric>
#include <functional>
using namespace std;
using Mask=uint64_t;
int N,B,request[36],need[36],h[3600][4],R[3600][3600],sig[3600],V[10],pa[10],res[10][10],rankH,depN,rootseen;
Mask m[3600],over[10];
int hh[4][4],hc[4][10],pivs[4],dc[10][10],clr[10],basisSign[10]; // basis generators are unit pivot and not reduced upward.
int inv[7]={0,1,4,5,2,3,6};
using C=array<int,10>;
int mod(int x){return(x%7+7)%7;}
unsigned long long nodes,secs,leaf,bound,rr[11];int solved;
struct Rel{int q0=0, depDot[10]={},cc[10]={},ind=0;};
Rel prepareRelation(int k,int z){
 Rel o;o.cc[k]=1;int a[4];copy(h[z],h[z]+4,a);
 for(int i=0;i<rankH;i++){int s=a[pivs[i]];if(!s)continue;for(int j=0;j<4;j++)a[j]=mod(a[j]-s*hh[i][j]);for(int j=0;j<k;j++)o.cc[j]=mod(o.cc[j]-s*hc[i][j]);}
 int p=0;while(p<4&&!a[p])p++;
 if(p!=4){o.ind=1;pivs[rankH]=p;int d=inv[a[p]];for(int j=0;j<4;j++)hh[rankH][j]=a[j]*d%7;for(int j=0;j<10;j++)hc[rankH][j]=o.cc[j]*d%7;return o;}
 int v[10]={};for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)v[i]+=o.cc[j]*res[i][j];
 for(int i=0;i<=k;i++)o.q0+=o.cc[i]*v[i];o.q0%=7;
 for(int i=0;i<depN;i++){for(int j=0;j<k;j++)o.depDot[i]+=dc[i][j]*v[j];o.depDot[i]%=7;}
 copy(o.cc,o.cc+10,dc[depN]);return o;
}

// A quadratic plane of square determinant in F7 is anisotropic: any zero norm is zero.
// xy stores coordinates of previous kernel relations in at most two orthogonal pivots.
int scalar_mode,singleB,geo,kg[2],nm[2],xy[10][2];
bool fits(const Rel&o,int a){
 if(o.ind)return true;
 int q=a<0?o.q0:mod(o.q0-2*o.cc[a]);int v[10];
 for(int i=0;i<depN;i++)v[i]=a<0?o.depDot[i]:mod(o.depDot[i]-dc[i][a]);
 if(scalar_mode){if(q)return false;for(int i=0;i<depN;i++)if(v[i])return false;return true;}
 int x=0,y=0;if(geo>=1)x=inv[nm[0]]*v[kg[0]]%7;
 if(geo==2)y=mod(v[kg[1]]-xy[kg[1]][0]*nm[0]*x)*inv[nm[1]]%7;
 for(int i=0;i<depN;i++){
  int pred=geo?xy[i][0]*nm[0]*x:0;if(geo==2)pred+=xy[i][1]*nm[1]*y;
  if(pred%7!=v[i])return false;
 }
 int left=mod(q-(geo?nm[0]*x*x:0)-(geo==2?nm[1]*y*y:0));
 if(left){if(geo==2)return false;if(geo==1){int d=nm[0]*left%7;if(d!=1&&d!=2&&d!=4)return false;}
  kg[geo]=depN;nm[geo]=left;if(geo==0)x=1;else y=1;geo++;
 }xy[depN][0]=x;xy[depN][1]=y;return true;
}
using I128=__int128_t;
vector<int> g0,cu,cv,uu,vv,uv;
int ri[3600][3600],rv[10][10],den; double ld[10][10];
unsigned long long realcut[10];
void load_real(const char*name,int kl,int kr){
 g0.resize(2);cu.resize(kl);cv.resize(kr);uu.resize(kl*kl);vv.resize(kr*kr);uv.resize(kl*kr);
 FILE*f=fopen(name,"rb");assert(f);for(auto p:{&g0,&cu,&cv,&uu,&vv,&uv})assert(fread(p->data(),4,p->size(),f)==p->size());assert(fgetc(f)==EOF);fclose(f);den=g0[0];
}
bool positive(int k){ // Necessary exact filter; doubles only propose the signed integer witness.
 double a[10]={}; double dd=rv[k][k]/double(den)+0.000001;
 for(int i=0;i<k;i++){double x=rv[k][i]/double(den);for(int j=0;j<i;j++)x-=a[j]*ld[i][j]*ld[j][j];
    a[i]=x/ld[i][i];dd-=x*a[i];}
 for(int i=0;i<k;i++)ld[k][i]=a[i];ld[k][k]=dd;
 if(dd>0.0000001)return true;
 double z[10]={};z[k]=1;for(int i=k;i-->0;){for(int j=i+1;j<=k;j++)z[i]-=ld[j][i]*z[j];}
 double mx=1;for(int i=0;i<=k;i++)mx=max(mx,abs(z[i]));long long u[10];for(int i=0;i<=k;i++)u[i]=llround(z[i]*(5e8/mx));
 I128 q=0;for(int i=0;i<=k;i++)for(int j=0;j<=k;j++)q+=I128(u[i])*rv[i][j]*u[j];if(q<0){realcut[k]++;return false;}
 // A tiny pivot only weakens the subsequent heuristic; every later rejection still checks q < 0 exactly.
 ld[k][k]=max(0.000001,dd);return true;
}
extern int adjacent[18][18];const int SZ=54;struct Rows{array<Mask,SZ> a{};};
Rows sites[36],conf[3600];int nw;
int pop(Mask w){return __builtin_popcountll(w);}
Rows mates[3600],noedges[3600];int caps[2];
bool addrow(int k,int z,int a){
 for(int j=0;j<k;j++)res[k][j]=res[j][k]=R[z][V[j]];
 res[k][k]=R[z][z];Rel r=prepareRelation(k,z);if(!fits(r,a))return false;
 for(int j=0;j<k;j++)rv[k][j]=rv[j][k]=ri[z][V[j]]-(j==a?9*den:0);rv[k][k]=ri[z][z];
 if(!positive(k))return false;if(a>=0)res[k][a]=res[a][k]=mod(res[k][a]-1);
 return true;
}
int colkey[3600],colh[3600][4],ar[3600][4];unsigned epoch,stamp[3600];int qual[3600];bool closed4;
unsigned long long anchors, reject4, skip4;
bool diagonal(int z){
 if(stamp[z]==epoch)return qual[z];stamp[z]=epoch;
 int a[4];copy(h[z],h[z]+4,a);auto c=colh[z];fill(c,c+4,0);
 for(int i=0;i<4;i++){int v=a[pivs[i]];if(v){for(int j=0;j<4;j++)a[j]=mod(a[j]-v*hh[i][j]);for(int j=0;j<4;j++)c[j]+=v*hc[i][j];}}
 int d=R[z][z];for(int i=0;i<4;i++)c[i]%=7;
 for(int i=0;i<4;i++){int b=-R[z][V[i]];for(int j=0;j<4;j++)b+=res[i][j]*c[j];ar[z][i]=b=mod(b);d+=c[i]*(b-R[z][V[i]]);}
 if(mod(d))return qual[z]=0;
 for(int j=0;j<4;j++)rv[4][j]=rv[j][4]=ri[z][V[j]];rv[4][4]=ri[z][z];
 return qual[z]=positive(4);
}
int cross4(int i,int j){auto a=colh[i],b=ar[j],c=colh[j];int v=R[i][j];for(int t=0;t<4;t++)v+=a[t]*b[t]-R[i][V[t]]*c[t];return mod(v);}
bool filter4(Rows&Q){ // Near-empty required columns first, caching exactly tested individual rows.
 anchors++;epoch++;array<pair<int,int>,36>ord;int n=0;
 for(int j=0;j<36;j++)if(need[j]){int a=0;for(int k=0;k<nw;k++)a+=pop(sites[j].a[k]&Q.a[k]);if(a<need[j])return false;ord[n++]={a-need[j],j};}
 sort(ord.begin(),ord.begin()+n);
 for(int p=0;p<n;p++){int j=ord[p].second,c=0;for(int k=0;k<nw&&c<need[j];k++){Mask y=sites[j].a[k]&Q.a[k];while(y&&c<need[j]){Mask b=y&-y;int z=k*64+__builtin_ctzll(y);y^=b;if(diagonal(z))c++;else Q.a[k]&=~b;}}if(c<need[j])return false;}
 for(int k=0;k<nw;k++){Mask y=Q.a[k];while(y){Mask b=y&-y;int z=k*64+__builtin_ctzll(y);y^=b;if(!diagonal(z))Q.a[k]&=~b;}}
 return true;
}
struct Edge0{int i,j;Mask m;};unsigned long long epass,ecovers,exfull;
bool peers(int i,int j){return i!=j&&!(conf[i].a[j/64]>>(j%64)&1)&&(noedges[i].a[j/64]>>(j%64)&1)&&cross4(i,j)==0;}
bool ep(const Edge0&a,const Edge0&b){return peers(a.i,b.i)&&peers(a.i,b.j)&&peers(a.j,b.i)&&peers(a.j,b.j);}
bool whole(const Edge0&a,const Edge0&b,const Edge0&c){int t[6]={a.i,a.j,b.i,b.j,c.i,c.j};for(int n=0;n<6;n++){int k=4+n,z=t[n];V[k]=z;for(int i=0;i<k;i++)rv[k][i]=rv[i][k]=ri[z][V[i]]-((n%2==1&&i==k-1)?9*den:0);rv[k][k]=ri[z][z];if(!positive(k))return false;}return true;}
void finish6(const Rows&Q){
 Mask one=0,two=0;for(int j=0;j<36;j++)if(need[j]==1)one|=Mask(1)<<j;else if(need[j]==2)two|=Mask(1)<<j;
 vector<Edge0> e;int counts[36]={};for(int w=0;w<nw;w++){for(Mask z=Q.a[w];z;z&=z-1){int i=w*64+__builtin_ctzll(z);
  for(int v=w;v<nw;v++)for(Mask s=Q.a[v]&mates[i].a[v];s;s&=s-1){int j=v*64+__builtin_ctzll(s);if(i>=j||cross4(i,j)!=1)continue;
   Mask mm=m[i]|m[j];e.push_back({i,j,mm});for(Mask y=mm;y;y&=y-1)counts[__builtin_ctzll(y)]++;}}}
 int iv=-1;for(int j=0;j<36;j++)if(need[j]){if(counts[j]<need[j])return;if(iv<0||counts[j]<counts[iv])iv=j;}
 if(e.size()<3||iv<0)return;epass++;sort(e.begin(),e.end(),[](const auto&a,const auto&b){return a.m<b.m;});
 for(auto&a:e)if(a.m>>iv&1)for(auto&b:e){
  if((a.m&b.m&one)||((a.m|b.m)&two)!=two)continue;
  Mask t=(one&~(a.m|b.m))|(two&(a.m^b.m));if(pop(t)!=10)continue;
  auto p=lower_bound(e.begin(),e.end(),t,[](const auto&a,Mask m){return a.m<m;});
  if(p==e.end()||p->m!=t||!ep(a,b))continue;
  for(;p!=e.end()&&p->m==t;p++){ecovers++;if(!ep(a,*p)||!ep(b,*p))continue;exfull++;if(whole(a,b,*p)){solved=1;return;}}
 }
}
int forceid=-1,flocal=-1,firstcap=0;vector<char> enabled_words;
void dfs(int k,Rows Q){
 nodes++;rr[k]++;if(nodes>=bound||solved)return;
 if(k==10){solved=1;return;}
 if(k==4 && rankH==4){if(!filter4(Q))reject4++;else finish6(Q);return;}
 int mate=firstcap?((k>=3&&(k&1))?k-1:-1):((k==1||(k>=5&&(k&1)))?k-1:-1); bool capslot=firstcap?(k<2):(k==2||k==3);
 Rows choices;int vi=-1,best=0;
 for(int j=0;j<36;j++)if(need[j]){
   int count=0;for(int w=0;w<nw;w++)count+=pop(sites[j].a[w]&Q.a[w]);if(count<need[j])return;
   int price=(need[j]==1)?count:(count*(count-1)/2);
   if(vi<0||price<best){vi=j;best=price;}
 }
 if(capslot)vi=caps[firstcap?k:k-2]; // Each is a mandatory unit request, and a row cannot touch both (lambda=1).
 if(k==0){choices.a[flocal/64]=Q.a[flocal/64]&(Mask(1)<<(flocal%64));}else if(mate>=0){for(int w=0;w<nw;w++)choices.a[w]=Q.a[w]&mates[V[mate]].a[w];}
 else {if(vi<0)return;for(int w=0;w<nw;w++)choices.a[w]=Q.a[w]&sites[vi].a[w];}
 for(int w0=0;w0<nw;w0++){Mask rem=choices.a[w0];while(rem){
  int z=w0*64+__builtin_ctzll(rem);Mask bit=rem&-rem;rem^=bit;
  if(mate<0)Q.a[w0]&=~bit;
  if(!capslot&&!sig[z])continue;
  int oldrank=rankH,olddep=depN;
  if(k>=4&&closed4){
   int ok=1;for(int j=4;j<k;j++)if(cross4(z,V[j])!=(j==mate)){ok=0;break;}if(!ok)continue;
   for(int j=0;j<k;j++)rv[k][j]=rv[j][k]=ri[z][V[j]]-(j==mate?9*den:0);rv[k][k]=ri[z][z];if(!positive(k))continue;
  }else if(!addrow(k,z,mate))continue;
  int dep=1;{int h2[4];copy(h[z],h[z]+4,h2);for(int i=0;i<rankH;i++){int x=h2[pivs[i]];for(int j=0;j<4;j++)h2[j]=mod(h2[j]-x*hh[i][j]);}for(int j:h2)if(j)dep=0;}
  if(dep)depN++;else rankH++;
  V[k]=z;Rows Q2=Q; Q2.a[w0]&=~bit;
  for(int w=0;w<nw;w++)Q2.a[w]&=~conf[z].a[w];
  // Every existing selected vertex except the future mate of the just-selected first
  // half of a pair is a known non-neighbor of all remaining points.
  if(capslot||mate>=0)for(int w=0;w<nw;w++){Q2.a[w]&=noedges[z].a[w];if(mate>=0)Q2.a[w]&=noedges[V[mate]].a[w];}
  for(Mask v=m[z];v;v&=v-1){int j=__builtin_ctzll(v);assert(need[j]>0);if(--need[j]==0)for(int w=0;w<nw;w++)Q2.a[w]&=~sites[j].a[w];}
  dfs(k+1,Q2);if(k==3)closed4=false;rankH=oldrank;depN=olddep;
  for(Mask v=m[z];v;v&=v-1)need[__builtin_ctzll(v)]++;
  if(nodes>=bound||solved)return;
 }}
}
struct Side{int d,W[3][18]{},D[18][18],id[18][18],G[18][18];vector<array<int,3>>tr;vector<int>z,sh;};Side sideL,sideR;
int addv[343][343],dotv[343][343],mul[7][343],idX[18][18],rhs[635],rows;
struct Col{array<int,15> ix;int i,j;};vector<Col>unused_columns;
void read(Side&S,FILE*f){assert(fscanf(f,"%d",&S.d)==1);for(int k=0;k<S.d;k++)for(int &j:S.W[k])assert(fscanf(f,"%d",&j)==1);for(auto&r:S.D)for(auto&j:r)assert(fscanf(f,"%d",&j)==1);
 for(int i=0;i<18;i++)for(int j=0;j<i;j++)if(S.D[i][j]){S.id[i][j]=S.id[j][i]=rows;rhs[rows++]=S.D[i][j];}
 int n;assert(fscanf(f,"%d",&n)==1);for(int o=0;o<n;o++){array<int,3>a;int h=0,k=0;for(int&j:a){assert(fscanf(f,"%d",&j)==1);h=addv[h][S.W[0][j]+7*S.W[1][j]+49*S.W[2][j]];k+=j<6?1:j<12?3:9;}S.tr.push_back(a);S.z.push_back(h);S.sh.push_back(k);}
 for(auto&r:S.G)for(int&j:r)assert(fscanf(f,"%d",&j)==1);
}
void input(FILE*f){for(int i=0;i<343;i++)for(int j=0;j<343;j++){addv[i][j]=(i%7+j%7)%7+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);dotv[i][j]=(i%7*(j%7)+i/7%7*(j/7%7)+i/49*(j/49))%7;}for(int i=0;i<343;i++)for(int j=1;j<7;j++)mul[j][i]=addv[mul[j-1][i]][i];read(sideL,f);read(sideR,f);
 for(int i=0;i<18;i++)for(int j=0;j<18;j++){idX[i][j]=rows;rhs[rows++]=2-(i/6==j/6);}assert(rows<635);}

int adjacent[18][18];
vector<unsigned char> b0,lc,rc,ll,rrr,lr;
vector<Mask>left_masks,right_masks;struct Cand{int x,y;Mask z;};vector<Cand>cand;vector<int>ats[36];
void readgram(const char*g){
 int l=sideL.tr.size(),r=sideR.tr.size();b0.resize(1);lc.resize(l);rc.resize(r);ll.resize(l*l);rrr.resize(r*r);lr.resize(l*r);
 FILE*f=fopen(g,"rb");assert(f);for(auto p:{&b0,&lc,&rc,&ll,&rrr,&lr})assert(fread(p->data(),1,p->size(),f)==p->size());assert(fgetc(f)==EOF);fclose(f);
 for(auto t:sideL.tr)left_masks.push_back((1ULL<<t[0])|(1ULL<<t[1])|(1ULL<<t[2]));
 for(auto t:sideR.tr)right_masks.push_back((1ULL<<t[0])|(1ULL<<t[1])|(1ULL<<t[2]));
 for(int i=0;i<18;i++)for(int j=0;j<18;j++)adjacent[i][j]=sideL.G[i][j];
}
void init(int n,int u,int v){
 int a=n<49?1+49*(n%7):n<56?1+7*(n-49):7,b=n<49?7+49*(n/7):49;
 scalar_mode=n<0;if(scalar_mode){a=u;b=0;singleB=(v%7)?7:1;u=v;v=0;}
 vector<int>r[27][49];for(int j=0;j<(int)sideR.tr.size();j++){int s=sideR.z[j];r[sideR.sh[j]][(7-dotv[u][s])%7+7*((7-dotv[v][s])%7)].push_back(j);}
 cand.clear();for(auto&x:ats)x.clear();
 for(int i=0;i<(int)sideL.tr.size();i++){int s=sideL.z[i];for(int j:r[26-sideL.sh[i]][dotv[a][s]+7*dotv[b][s]]){
  int k=cand.size();cand.push_back({i,j,left_masks[i]|(right_masks[j]<<18)});for(int z:sideL.tr[i])ats[z].push_back(k);for(int z:sideR.tr[j])ats[z+18].push_back(k);
 }}
}
using Flags=array<uint64_t,32>;vector<Flags> clowner;int curChart;unsigned char jointly[10000];
void loadextra(int chart){
 char file[64];snprintf(file,sizeof(file),"clique-%03d.txt",chart);FILE*f=fopen(file,"r");assert(f);
 clowner.resize(cand.size());int k,t=0,z;while(fscanf(f,"%d",&k)==1){assert(t<2048);while(k--){assert(fscanf(f,"%d",&z)==1);clowner[z][t/64]|=1ULL<<(t%64);}t++;}fclose(f);
}
bool commonflat(int a,int b){for(int j=0;j<32;j++)if(clowner[a][j]&clowner[b][j])return true;return false;}
int single(int q,unsigned long long cap){
 B=q;nodes=solved=rankH=depN=geo=0;fill(rr,rr+11,0);bound=cap;vector<int>v;for(int i:ats[q])if(enabled_words[i]&&(i==forceid||jointly[i]))v.push_back(i);N=v.size();auto fi=find(v.begin(),v.end(),forceid);if(fi==v.end())return 0;flocal=fi-v.begin();assert(N<SZ*64);nw=(N+63)/64;
 Side &sq=q<18?sideL:sideR;int base=q/18*18,qv=q%18;for(int j=0;j<36;j++){need[j]=(j/18==q/18)?sq.D[j%18][qv]:2-(j%18/6==qv/6);sites[j]={};}
 Rows all;for(int r=0;r<N;r++){
 auto&c=cand[v[r]];Mask bit=Mask(1)<<(r%64);int wr=r/64;all.a[wr]|=bit;m[r]=c.z&~(Mask(1)<<q);conf[r]={};
 for(Mask w=m[r];w;w&=w-1)sites[__builtin_ctzll(w)].a[wr]|=bit;
 int z=sideL.z[c.x];h[r][0]=z%7;h[r][1]=z/7%7;h[r][2]=z/49;h[r][3]=scalar_mode?dotv[sideR.z[c.y]][singleB]:0;sig[r]=1;for(int i:sq.tr[q<18?c.x:c.y])if(sq.G[qv][i])sig[r]=0;
 }
 int kl=sideL.tr.size(),kr=sideR.tr.size();
 for(int i=0;i<N;i++){auto&a=cand[v[i]];for(int j=0;j<=i;j++){auto&b=cand[v[j]];
 int val=(i==j?0:4)-b0[0]-lc[a.x]-rc[a.y]-lc[b.x]-rc[b.y]-ll[a.x*kl+b.x]-rrr[a.y*kr+b.y]-lr[a.x*kr+b.y]-lr[b.x*kr+a.y];R[i][j]=R[j][i]=mod(val);
 long long r0=(long long)(i==j?28:1)*den-g0[1]-cu[a.x]-cv[a.y]-cu[b.x]-cv[b.y]-uu[a.x*kl+b.x]-vv[a.y*kr+b.y]-uv[a.x*kr+b.y]-uv[b.x*kr+a.y];assert(abs(r0)<0x70000000);
 ri[i][j]=ri[j][i]=r0;
 if(pop(m[i]&m[j])>=2||commonflat(v[i],v[j])){conf[i].a[j/64]|=Mask(1)<<(j%64);conf[j].a[i/64]|=Mask(1)<<(i%64);}
 }}
 for(int i=0;i<N;i++)if(scalar_mode&&!h[i][0]&&!h[i][1]&&!h[i][2]&&!h[i][3]&&R[i][i])all.a[i/64]&=~(Mask(1)<<(i%64));
 int ca=0;for(int j=0;j<18;j++)if(sq.G[qv][j]&&sq.D[qv][j]){assert(ca<2&&need[base+j]==1);caps[ca++]=base+j;}assert(ca==2);
 firstcap=!sig[flocal];
 if(firstcap){if(!((m[flocal]>>caps[0])&1))swap(caps[0],caps[1]);assert((m[flocal]>>caps[0])&1);}else {int ct[2]={};for(int u=0;u<2;u++)for(int n=0;n<nw;n++)ct[u]+=pop(sites[caps[u]].a[n]);if(ct[1]<ct[0])swap(caps[0],caps[1]);}
 vector<Mask>blocked(N);for(int i=0;i<N;i++){mates[i]={};noedges[i]={};auto mask=m[i]|(Mask(1)<<q);
   for(int j=0;j<36;j++){int v0=(mask>>j)&1;for(int z=(j/18)*18;z<(j/18+1)*18;z++)if((mask>>z&1)&&(j<18?sideL:sideR).G[j%18][z%18])v0++;
   if(v0==2)blocked[i]|=Mask(1)<<j;assert(v0<=2);}}
 for(int i=0;i<N;i++)for(int j=0;j<i;j++){
   long long x=ri[i][j],y=x-9*den,ct=(long long)ri[i][i]*ri[j][j];
   if((!(conf[i].a[j/64]>>(j%64)&1))&&(v[i]!=forceid||(jointly[v[j]]&1))&&(v[j]!=forceid||(jointly[v[i]]&1))&&x*x<=ct){noedges[i].a[j/64]|=Mask(1)<<(j%64);noedges[j].a[i/64]|=Mask(1)<<(i%64);}
   if((!(conf[i].a[j/64]>>(j%64)&1))&&(v[i]!=forceid||(jointly[v[j]]&2))&&(v[j]!=forceid||(jointly[v[i]]&2))&&sig[i]&&sig[j]&&!(m[i]&m[j])&&!(m[i]&blocked[j])&&!(m[j]&blocked[i])&&y*y<=ct){
    mates[i].a[j/64]|=Mask(1)<<(j%64);mates[j].a[i/64]|=Mask(1)<<(i%64);}
 }
 dfs(0,all);return solved?1:nodes==bound?-1:0;
}
int main(int ac,char**av){int chart=atoi(av[1]);unsigned long long lim=strtoull(av[2],0,10);int start=(ac>3)?atoi(av[3]):0,end=(ac>4)?atoi(av[4]):200;FILE*f=fopen("pair-11.txt","r");input(f);fclose(f);readgram("pair-11.gram");load_real("real-11.bin",sideL.tr.size(),sideR.tr.size());
 f=fopen("pair-11h1.orbits","r");int n,a,b;for(int i=0;i<=chart;i++)assert(fscanf(f," rep %d %d %d",&n,&a,&b)==3);fclose(f);init(n,a,b);curChart=chart;loadextra(chart);char name[100];snprintf(name,sizeof(name),"good-%03d.txt",chart);f=fopen(name,"r");assert(f);enabled_words.assign(cand.size(),0);int k;while(fscanf(f,"%d",&k)==1)enabled_words[k]=1;fclose(f);
 snprintf(name,sizeof(name),"anchor-%03d.txt",chart);f=fopen(name,"r");assert(f);int qq,mode,x,y,it=0;
 while(fscanf(f,"%d%d%d%d%d",&forceid,&qq,&mode,&x,&y)==5){int ix=it++;if(ix<start||ix>=end)continue;char fn[100];snprintf(fn,sizeof(fn),"adjoint-%03d-%d.bin",chart,forceid);FILE*ff=fopen(fn,"rb");assert(ff&&fread(jointly,1,10000,ff)==10000);fclose(ff);assert(cand[forceid].x==x&&cand[forceid].y==y&&enabled_words[forceid]);auto tx=sideL.tr[x],ty=sideR.tr[y];vector<int>tri(tx.begin(),tx.end());for(int t:ty)tri.push_back(t+18);vector<int>qs;
 for(int q:tri){auto &g=q<18?sideL:sideR;int nc=0;for(int j=0;j<18;j++)nc+=g.G[q%18][j]&&g.D[q%18][j];if(nc==2)qs.push_back(q);}
 auto adj=[&](int i,int j){return i/18==j/18?(i<18?sideL:sideR).G[i%18][j%18]:0;};
 sort(qs.begin(),qs.end(),[&](int i,int j){int ai=0,aj=0;for(int t:tri){ai+=adj(i,t);aj+=adj(j,t);}if(ai!=aj)return ai>aj;return ats[i].size()<ats[j].size();});
 int res0=-1,q0=-1;unsigned long long sum=0;for(int q:qs){if(ac>=6&&q!=atoi(av[5]))continue;int res=single(q,lim);sum+=nodes;printf("try %d %d %d %d %d %d %llu\n",chart,ix,forceid,q,firstcap,res,nodes);fflush(stdout);if(res==0){res0=0;q0=q;break;}}
 printf("end %d %d %d %d %d %llu\n",chart,ix,forceid,res0,q0,sum);fflush(stdout);}
}
