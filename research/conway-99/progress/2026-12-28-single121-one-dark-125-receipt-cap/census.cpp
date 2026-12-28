#include <array>
#include <set>
#include <fstream>
#include <sstream>
#include <tuple>
#include <cmath>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int e,b,a,dn[7],hi[7],di[7],bi[7],ti[7],dd[7][7],edge[7][7],cap[7][7],mu[7][7],covered[7][7]; int maxW,hiW,W,globalmx; unsigned long long tot,subtot,layouts,active;
vector<int> tri,quad,tc,qc,ps,hd,bdeg;
bool okmask(int m) { for(int i=0;i<7;i++)if(m>>i&1)for(int j=0;j<i;j++)if((m>>j&1)&&cap[i][j]==0)return false;return true;}
void adj(int m,int z) {for(int i=0;i<7;i++)if(m>>i&1)for(int j=0;j<i;j++)if(m>>j&1)cap[i][j]+=z;}
int ptri[7],pqua[7],w[20][20],deg[20],sct[20],pot,rootw,localbest;
int bit(int a){return __builtin_popcount(unsigned(a));} 
bool cut(int i,int n,int wrk){int x=wrk;for(int u=i;u<n;u++)if(!deg[u]) x+=sct[u];return x<=maxW;}

#include "strong.hpp"
long long ccuts=0,cyes=0; unsigned G25[25];int pw[20][20];int emb[16];

std::set<std::vector<unsigned>> boards32;
struct Extend {
 unsigned h[32],mm[10],pm,nm;int tp[32],used[25]{},nodes=0,map[16]{},cid=0,epi=0,eni=0;
 vector<int> vx[25];
 bool ok(int off=0) {
  for(int i=0;i<32;i++){
    if(tp[i]!=9)for(int t=0;t<10;t++){if(bit(h[i]&mm[t])>R[tp[i]][t])return false;}
    for(int j=0;j<i;j++){int v=bit(h[i]&h[j]);if(v>2-int(h[i]>>j&1))return false;}
  }
  int e1=0,e2=0;for(int i=0;i<32;i++){if(pm>>i&1)e1+=bit(h[i]&pm);if(nm>>i&1)e2+=bit(h[i]&nm);}
  if(e1>8||e2>8)return false;
  for(int i=25;i<32;i++){
   int ln=bit(h[i]&127),lp=bit(h[i]&0x1ffff80),mn=0,mp=0,xn=0,xp=0;
   if(ln>3||lp>5)return false;
   for(int j=0;j<25;j++)if(!used[j]){
    bool yes=false,nay=false;for(int t:vx[j]){yes|=(t>>(i-25)&1);nay|=!(t>>(i-25)&1);if(yes&&nay)break;}
    if(yes)(j<7?xn:xp)++;if(!nay)(j<7?mn:mp)++;
   }
   if(max(ln+mn,lp+mp-2)>min({3,ln+xn,lp+xp-2}))return false;
  }
  return true;
 }
  bool cov(int sz,const unsigned *H){
  long long C[32][32];double B[32][32],M[32][32]{};int degH[32];
  for(int i=0;i<sz;i++)degH[i]=14-bit(H[i]);
  for(int i=0;i<sz;i++)for(int j=0;j<sz;j++){
   int r=i==j?degH[i]:2-int(H[i]>>j&1)-bit(H[i]&H[j]);C[i][j]=(99-sz)*r-degH[i]*degH[j];B[i][j]=C[i][j];
  }
  auto okv=[&](double *v){
    double mx=0;for(int i=0;i<sz;i++){if(!std::isfinite(v[i]))return false;mx=max(mx,abs(v[i]));}
    if(!(mx>0))return false;long long z[32],ans=0;
    for(int i=0;i<sz;i++){z[i]=llround((v[i]/mx)*10000);if(abs(z[i])>10000)return false;}
    for(int i=0;i<sz;i++)for(int j=0;j<sz;j++)ans+=C[i][j]*z[i]*z[j];return ans<0;
  };
  for(int i=0;i<sz;i++)M[i][i]=1;
  for(int i=0;i<sz;i++){
   if(B[i][i]<-1e-8&&okv(M[i]))return false;
   if(!(B[i][i]>1e-7)){continue;}
   for(int j=i+1;j<sz;j++){double k=B[j][i]/B[i][i];if(abs(k)<1.e-10)continue;
    for(int l=0;l<sz;l++)M[j][l]-=k*M[i][l];
    for(int l=j;l<sz;l++)B[j][l]=B[l][j]=B[j][l]-k*B[i][l];}
  }return true;
 }
 bool outside32(){
   if(!cov(32,h))return false;
   unsigned forbid[32]{},need[32]{};int rem[32];unsigned missing[10]{};
   for(int i=0;i<32;i++){rem[i]=14-bit(h[i]);if(rem[i]<0)return false;if(rem[i])need[i]|=1u<<i;
    for(int j=0;j<i;j++)if(2-int(h[i]>>j&1)-bit(h[i]&h[j])>0){need[i]|=1u<<j;need[j]|=1u<<i;}else{forbid[i]|=1u<<j;forbid[j]|=1u<<i;}
    if(tp[i]!=9)for(int t=0;t<10;t++)if(bit(h[i]&mm[t])<R[tp[i]][t])missing[t]|=1u<<i;
   }
   unsigned native=0;for(int j=0;j<16;j++)native|=1u<<map[j];
   int E[16],nr=0;for(int i=0;i<25;i++)if(!(native>>i&1))E[nr++]=i;assert(nr==16);
   struct Ex{unsigned M,B;};Ex ex[1<<16];ex[0]={0,0}; // indexed by majority-minus-minority +3 (may range -3..5)
   vector<Ex> rest[9];rest[3].push_back(ex[0]);
   unsigned P=(1u<<25)-128;
   for(int m=1;m<(1<<16);m++){
    int low=m&-m,i=E[__builtin_ctz(low)];Ex pre=ex[m^low];
    if(pre.B==~0u||pre.B>>i&1||rem[i]==0){ex[m]={0,~0u};continue;}
    unsigned M=pre.M|1u<<i,B=pre.B|forbid[i];int p=bit(M&P),n=bit(M&127);if(n>3||p>5){ex[m]={0,~0u};continue;}
    ex[m]={M,B};rest[3+p-n].push_back(ex[m]);
   }
   for(int t=2;t<10;t++)if(bit(mm[t])<POP[t])for(int f:FPT[cid][t]){
    bool a=f&1,b=f&2,xx=f&4;int z=-int(a)+int(b)+2*int(xx); // 2w=ds-2(d_x) = ds+2*adj(x)
    static const int charge[10]={0,0,0,1,-1,1,-1,2,-2,0};if(z!=charge[t])continue;
    unsigned M=0,B=0;bool ok=true;for(int k=0;k<16;k++)if(f>>k&1){int i=map[k];if((B>>i&1)||!rem[i]){ok=false;break;}M|=1u<<i;B|=forbid[i];}
    if(!ok)continue;int w=2-bit(M&P)+bit(M&127);if(w < -3||w>5)continue;
    for(Ex zz:rest[3+w]){
     if((B&zz.M)||(zz.B&M))continue;unsigned H=M|zz.M;
     if(bit(H&127)>3)continue; // D=0
     bool good=true;if(t!=9)for(int u=0;u<10;u++)if(bit(H&mm[u])>R[t][u]){good=false;break;}if(!good)continue;
     for(unsigned tmp=H;tmp;tmp&=tmp-1){int i=__builtin_ctz(tmp);if(tp[i]!=9&&bit(h[i]&mm[t])>=R[tp[i]][t]){good=false;break;}}
     if(!good)continue;
     int fv=-int(a)+int(b)+int(xx);if(abs(fv)>1)continue;
     if(fv>0&&bit(H&pm)+epi>4||fv<0&&bit(H&nm)+eni>4)continue;
     bool cap=true;for(int k=0;k<32;k++){int c=bit(h[k]&H);if(c>2-int(H>>k&1)){cap=false;break;}}
     if(!cap)continue;
     for(unsigned tmp=H;tmp;tmp&=tmp-1)need[__builtin_ctz(tmp)]&=~H;missing[t]&=~H;
    }
   }
   for(auto n:need)if(n)return false;
for(auto n:missing)if(n)return false;
vector<int> labels(map,map+16);unsigned mk=0;for(int i:labels)mk|=1u<<i;vector<int> rems;for(int i=0;i<32;i++)if(!(mk>>i&1))rems.push_back(i);
auto fp=[&](int v){int m=0;for(int j=0;j<16;j++)m+=int(h[v]>>map[j]&1)<<j;return m;};
sort(rems.begin(),rems.end(),[&](int u,int v){return make_tuple(u<7,tp[u],fp(u),u)<make_tuple(v<7,tp[v],fp(v),v);});labels.insert(labels.end(),rems.begin(),rems.end());
vector<unsigned> key={(unsigned)cid};for(int v:labels)key.push_back(tp[v]);unsigned neg=0,pos=0;for(int k=0;k<32;k++){int v=labels[k];if(v<7)neg|=1u<<k;else if(v<25)pos|=1u<<k;}key.push_back(neg);key.push_back(pos);
for(int u:labels){unsigned row=0;for(int k=0;k<32;k++)if(h[u]>>labels[k]&1)row|=1u<<k;key.push_back(row);}
if(boards32.insert(key).second){cout<<"panel ";for(unsigned x:key)cout<<x<<" ";cout<<endl;}
return false; /*collect all completions; never shortcut*/
 }

 bool go(){
   if(!ok())return false;
   int j=-1;for(int i=0;i<25;i++)if(!used[i]&&(j<0||vx[i].size()<vx[j].size()))j=i;
   if(j<0){if(e!=2)return true;return outside32();}
   ++nodes;if(e!=2&&nodes>160)return true; // a cutoff RETAINS the chart // cutoff retains candidate
   used[j]=1;for(int m:vx[j]){
    h[j]|=unsigned(m)<<25;for(int i=25;i<32;i++)if(m>>(i-25)&1)h[i]|=1u<<j;
    if(go())return true;
    h[j]&=~(unsigned(m)<<25);for(int i=25;i<32;i++)if(m>>(i-25)&1)h[i]&=~(1u<<j);
   }used[j]=0;return false;
 }
};

bool checkcore(int id){
 unsigned h[32]{};Extend ext{};int tp[32]{},F[32]{},fs[32]{},fr[32]{},ix[32]{};
 unsigned mm[10]{},anchor=0;fill(ix,ix+32,-1);int p=emb[0],q=emb[1],x=emb[2];
 for(int k=0;k<16;k++){int u=(k<9?emb[k]:16+k);ix[u]=k;fs[u]=co_f[id][k];if(k<9)anchor|=1u<<u;}
 for(int i=0;i<25;i++){
 h[i]=G25[i];int v=i<7?-1:1;
 int ds=(i==p?3:-int(h[i]>>p&1))-(i==q?3:-int(h[i]>>q&1)),T=v+(i==x?3:-int(h[i]>>x&1));
 int j=ds-2*fs[i]-2*T;F[i]=ds-2*fs[i]-T;if(abs(F[i])>1)return false;
 int t=-1;
 if(i==p||i==q){if(j)return false;t=(i==q);}
 else {int a=h[i]>>p&1,b=h[i]>>q&1;if(a&&b){if(j)return false;t=2;}else if(a||b){if(abs(j)!=1)return false;t=(a?3:5)+(j<0);}else if(!j)t=9;else {if(abs(j)!=2)return false;t=7+(j<0);}}
 if(ix[i]>=0&&co_role[id][ix[i]]!=t)return false;tp[i]=t;mm[t]|=1u<<i;
 }
 for(int k=9;k<16;k++){int i=16+k,t=co_role[id][k];tp[i]=t;F[i]=0;mm[t]|=1u<<i;
  for(int z=0;z<16;z++)if(core[id][k]>>z&1){int v=z<9?emb[z]:16+z;h[i]|=1u<<v;h[v]|=1u<<i;}
  int ds=-int(h[i]>>p&1)+int(h[i]>>q&1),T=-int(h[i]>>x&1);F[i]=ds-2*fs[i]-T;if(abs(F[i])>1)return false;
 }
 for(int t=0;t<10;t++)if(bit(mm[t])>POP[t])return false;
 unsigned pm=0,nm=0;for(int i=0;i<32;i++){if(F[i]>0)pm|=1u<<i;if(F[i]<0)nm|=1u<<i;}
 if(bit(pm)>13||bit(nm)>13)return false;
 int ep=0,en=0;for(int i=0;i<32;i++){if(F[i]>0)ep+=bit(h[i]&pm);if(F[i]<0)en+=bit(h[i]&nm);
  for(int j=0;j<i;j++){int nc=bit(h[i]&h[j]);if(nc>2||((h[i]>>j&1)&&nc>1))return false;}
  if(tp[i]!=9)for(int t=0;t<10;t++)if(bit(h[i]&mm[t])>R[tp[i]][t])return false;
  if(ix[i]<0){int ob=0;for(int t=0;t<9;t++)ob|=int(h[i]>>emb[t]&1)<<t;bool ok=false;for(int m:FPT[id][tp[i]])if((m&511)==ob){ok=true;ext.vx[i].push_back(m>>9);}if(!ok)return false;}
 }
 if(ep>8||en>8)return false;
 for(int i=0;i<25;i++){ext.used[i]=ix[i]>=0;}
 copy(h,h+32,ext.h);copy(tp,tp+32,ext.tp);copy(mm,mm+10,ext.mm);ext.pm=pm;ext.nm=nm;
 for(int k=0;k<16;k++)ext.map[k]=k<9?emb[k]:16+k;ext.cid=id;ext.epi=ep/2;ext.eni=en/2;return ext.go();
}
bool match9(int i,int cid,unsigned used){const int*C=core[cid];
 if(i==9)return checkcore(cid);
 unsigned avail=i==4||i==5?127u:((1u<<25)-128);
 for(int j=0;j<i;j++)avail&=C[i]>>j&1?G25[emb[j]]:~G25[emb[j]];
 avail&=~used;
 while(avail){int k=__builtin_ctz(avail);avail&=avail-1;emb[i]=k;if(match9(i+1,cid,used|1u<<k))return true;}
 return false;
}
int oldcells=0;
void check25(){
 fill(G25,G25+25,0u);
 for(int k=0;k<2*e;k++)G25[k]|=1u<<(k^1);
 vector<int> bs=ps;for(int i=0;i<7;i++)for(int j=0;j<i;j++)for(int t=0;t<cap[i][j];t++)bs.push_back((1<<i)|(1<<j));
 assert(bs.size()==18);
 for(int i=0;i<18;i++){G25[i+7]=bs[i];for(int j=0;j<7;j++)if(bs[i]>>j&1)G25[j]|=1u<<(i+7);}
 int n=ps.size();for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(pw[i][j]){assert(pw[i][j]==1);G25[i+7]|=1u<<(j+7);G25[j+7]|=1u<<(i+7);}
 for(int i=0;i<25;i++)for(int j=0;j<i;j++)if(bit(G25[i]&G25[j])>2-int(G25[i]>>j&1))return;
 int score=0;for(int i=0;i<a;i++){int j=0;while(j<n&&!pw[i][j])j++;assert(j<n);if(!w[i][j])continue;
  for(int q=0;q<7;q++)if((bs[i]>>q&1)&&!(bs[j]>>q&1)&&(!dn[q]||(bs[j]>>(q^1)&1)))for(int x=2*e;x<7;x++)if(!((bs[i]|bs[j])>>x&1)&&dd[x][q]==2-dn[q]){
   emb[0]=i+7;emb[1]=q;emb[2]=x;emb[3]=j+7;unsigned mask=(1u<<emb[0])|(1u<<q)|(1u<<x)|(1u<<emb[3]);
   for(int id=0;id<8;id++) if(match9(4,id,mask)){score++;break;}
  }
 }
 if(score>maxW&&e!=2){maxW=score;}
}
void pairp(int i,int n,int wrk) {
 while(i<n&&deg[i]==1+(i>=a))++i;
 if(i==n){if(wrk>maxW)check25();return;}
 if(cut(0,a,wrk))return;
 for(int j=i+1;j<n;j++) if(deg[j]<1+(j>=a)&&!pw[i][j]&&bit(ps[i]&ps[j])<=1){
  // pw records existing edges; each simple positive-shore graph is covered.
  int wx=0;if(i<a)wx+=w[i][j];if(j<a)wx+=w[j][i];
  deg[i]++;deg[j]++;pw[i][j]=pw[j][i]=1;pairp(i,n,wrk+wx);pw[i][j]=pw[j][i]=0;deg[i]--;deg[j]--;
 }
}
void terminal() {
 active++;ps=tc;ps.insert(ps.end(),qc.begin(),qc.end());int n=ps.size();assert(n==a+b);
 for(int i=0;i<a;i++) {
   sct[i]=0;int fp=ps[i];bool indep=true;for(int q=0;q<2*e;q+=2)if((fp>>q&3)==3)indep=false;
   for(int j=0;j<n;j++) {int gp=ps[j],wt=0;
   if(indep&&i!=j&&bit(fp&gp)<=1)for(int q=0;q<7;q++)if((fp>>q&1)&&!(gp>>q&1)&&(!dn[q]||(gp>>(q^1)&1)))for(int x=2*e;x<7;x++)if(!((gp|fp)>>x&1)&&dd[x][q]==2-dn[q])++wt;
   w[i][j]=wt;sct[i]=max(sct[i],wt);}
 }
 if(cut(0,a,0))return;
 fill(deg,deg+n,0);pairp(0,n,0);
}
void choose(int start,bool isq) {
 vector<int>&cand=isq?quad:tri,&sels=isq?qc:tc;int tgt=isq?b:a;
 int*left=isq?pqua:ptri;
 if(int(sels.size())==tgt){if(isq){choose(0,false);}else terminal();return;}
 if(int(cand.size())-start<tgt-int(sels.size()))return;
 for(int mpos=start;mpos<int(cand.size());mpos++){
  int m=cand[mpos];bool can=true;
  for(int i=0;i<7;i++)if(m>>i&1&&!left[i])can=false;
  if(!can||!okmask(m))continue;
  if(!isq){for(int g:qc)if(bit(m&g)>2){can=false;break;}}
  else{for(int g:qc)if(bit(m&g)>2){can=false;break;}}
  if(!can)continue;
  for(int i=0;i<7;i++)if(m>>i&1)--left[i];
  sels.push_back(m);adj(m,-1);choose(mpos+1,isq);adj(m,1);sels.pop_back();
  for(int i=0;i<7;i++)if(m>>i&1)++left[i];
 }
}
void selectb(int i,int rem,int wrk) {
 if(wrk<=maxW)return;
 if(i==7){if(rem!=0)return;hiW=max(hiW,wrk);subtot++;
  for(int x=0;x<7;x++)for(int y=0;y<x;y++){cap[x][y]=mu[x][y];if(hi[x]+hi[y]>a+cap[x][y])return;}
  for(int x=0;x<7;x++){ptri[x]=hi[x];pqua[x]=bi[x];}
  choose(0,true);return;}
 for(int v=0;v<=min({rem,b,(6-2*dn[i]-di[i])/2});v++){bi[i]=v;hi[i]=6-2*dn[i]-di[i]-2*v;selectb(i+1,rem-v,wrk-2*v*ti[i]);}
}
void dfs(int i,int j,int rem) {
 if(j==7){if(i>2*e && make_pair(ti[i],di[i])>make_pair(ti[i-1],di[i-1]))return;
  if(i<2*e&&i%2==1&&make_pair(ti[i],di[i])>make_pair(ti[i-1],di[i-1]))return;
  i++;j=i+1;
 }
 if(i==6){if(rem)return;if(i>2*e&&make_pair(ti[i],di[i])>make_pair(ti[i-1],di[i-1]))return;tot++;int w=0;for(int k=0;k<7;k++)w+=ti[k]*(6-2*dn[k]-di[k]);if(w<=maxW)return;for(int x=0;x<7;x++)for(int y=0;y<x;y++)mu[x][y]=2-edge[x][y]-dd[x][y];selectb(0,4*b,w);return;}
 if(rem<0||rem>(21-(i*(13-i)/2+j-i-1))*2)return;
 for(int d=0;d<=min({rem,2-edge[i][j],6-2*dn[i]-di[i],6-2*dn[j]-di[j]});d++){
  dd[i][j]=dd[j][i]=d;di[i]+=d;di[j]+=d;int pi=(!dn[j]&&d==2-dn[i]),pj=(!dn[i]&&d==2-dn[j]);ti[i]+=pi;ti[j]+=pj;dfs(i,j+1,rem-d);di[i]-=d;di[j]-=d;ti[i]-=pi;ti[j]-=pj;
 }
}
int main(int argc,char**argv){int prices[3][5]={{4,2,0,0,0},{3,2,2,0,0},{0,0,0,0,0}};
 for(int m=0;m<128;m++){if(bit(m)==3)tri.push_back(m);if(bit(m)==4)quad.push_back(m);}
 for(e=argc>1?atoi(argv[1]):0;e<=(argc>1?atoi(argv[1]):2);e++){int sumMax=0;
 for(b=0;b<=e+3;b++){int R=12-5*e-b;if(R<0)continue;
  a=2*(e+3-b);maxW=prices[e][b];hiW=0;tot=subtot=active=0;
  for(int i=0;i<7;i++){dn[i]=i<2*e;for(int j=0;j<7;j++)edge[i][j]=i<2*e && j==(i^1);}
  dfs(0,1,R);
  if(e!=2)assert(maxW<=prices[e][b]);cout<<"e "<<e<<" b "<<b<<" delta "<<R<<" eligible "<<tot<<" wanted "<<subtot<<" cuts "<<ccuts<<" passed "<<cyes<<" partition "<<active<<" upper "<<maxW<<endl;sumMax=max(sumMax,maxW);
 } cout<<"ALL "<<e<<" "<<sumMax<<endl;}
}
