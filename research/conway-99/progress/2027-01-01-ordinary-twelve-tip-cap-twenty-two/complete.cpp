#include <cstdio>
#include <algorithm>
#include <cstdint>
#include <vector>
#include <array>
#include <cstring>
#include <cstdlib>
using U=unsigned;
static const int ALL=4095;int ma[12],u,v;int H[12],DG[12];int fixed_b[6];
long long ct[16];bool literal=false;
int pc(int x){return __builtin_popcount((U)x);}int at(int x){return __builtin_ctz((U)x);}int C2(int x){return x*(x-1)/2;}
int mate(int i){return ma[i]<0?0:1<<ma[i];}
void setE(int i,int j,int yes){if(yes){H[i]|=1<<j;H[j]|=1<<i;}else{H[i]^=1<<j;H[j]^=1<<i;}}
bool has(int i,int j){return H[i]>>j&1;}
int eds(int m){int s=0;for(int a=m;a;a&=a-1)s+=pc(m&H[at(a)]);return s/2;}
int matches(int m){int s=0;for(int a=m;a;a&=a-1)s+=pc(m&mate(at(a)));return s/2;}
int am[12][12][2];

int imin[12],imax[12];
int shareTri[4096];
int bans(int d){int c=0;for(auto b:fixed_b)c|=pc(d&b)>=3;return c;}
void textH(){for(int i=0;i<12;i++)printf(" %03x",H[i]);}
struct Block{int m,tri[4],e[6],t[4];};struct Row{int e;std::vector<int> v;};Block BL[4096];Row rows[24];int tl[12],Eload[144],cap[144],umax[12],lmin[12],Tused[4096],Sel[24],GX,GY,chosen[24],nr;
int ecode(int i,int j){return i*12+j;}
bool avail(int w){const auto& b=BL[w];for(auto t:b.tri)if(Tused[t])return false;for(auto k:b.t)if(tl[k]>=umax[k])return false;for(auto e:b.e)if(Eload[e]>=cap[e])return false;return true;}
bool emit(int s){
 ct[5]++;
 if(s==nr){
  for(int i=0;i<12;i++)if(tl[i]<lmin[i])return false;
  for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)if(has(i,j)&&!Eload[ecode(i,j)])return false;

  /* No collision-price cutoff at all. */
  ct[6]++;if(ct[6]<=1){printf("MODEL %d %d ",GX,GY);for(int a=0;a<nr;a++)printf("%03x ",Sel[a]);puts("");fflush(stdout);}return true;
 }
 int bst=-1,n=1000,reach[12]={};int cov[144]={};
 for(int r=0;r<nr;r++)if(!chosen[r]){
  int k=0,aff=0;for(int w:rows[r].v)if(avail(w)){k++;aff|=w;for(int e:BL[w].e)cov[e]=1;}
  if(!k)return false;if(k<n){n=k;bst=r;}for(int a=aff;a;a&=a-1)reach[at(a)]++;
 }
 for(int i=0;i<12;i++){if(reach[i]+tl[i]<lmin[i])return false;for(int j=i+1;j<12;j++)if(has(i,j)&&Eload[ecode(i,j)]==0&&!cov[ecode(i,j)])return false;}
 chosen[bst]=1;
 for(int w:rows[bst].v)if(avail(w)){auto &b=BL[w];for(auto t:b.tri)Tused[t]=1;for(auto t:b.t)tl[t]++;for(auto e:b.e)Eload[e]++;Sel[s]=w;
  bool yes=emit(s+1);
  for(auto t:b.tri)Tused[t]=0;for(auto t:b.t)tl[t]--;for(auto e:b.e)Eload[e]--;if(yes){chosen[bst]=0;return true;}
 }
 chosen[bst]=0;return false;
}
void cover(int gx,int gy){
 GX=gx;GY=gy;nr=0;
 for(int i=0;i<12;i++)for(int j=i+1;j<12;j++){cap[ecode(i,j)]=(ma[i]<0&&ma[j]<0)?5:4;if(has(i,j)||j==ma[i]||(i==gx&&j==gy))continue;
 Row&r=rows[nr++];r.e=ecode(i,j);r.v.clear();
 for(int a=H[i]&H[j];a;a&=a-1){int x=at(a);for(int b=(a^(1<<x))&H[x];b;b&=b-1){int y=at(b),mask=1<<i|1<<j|1<<x|1<<y;
  if(i==0){if(mask!=fixed_b[j-6])continue;}else if(shareTri[mask])continue;
  r.v.push_back(mask);}}
 if(r.v.empty())return;
 }
 if(nr!=23){printf("BAD nr %d\n",nr);exit(2);}
 ct[4]++;emit(0);
}

void check(){
 /* Allow even a nonfull u,v. */
 ct[0]++;for(int i=0;i<12;i++)DG[i]=pc(H[i]);

 int maxs=0;int cheap[12][2];
 for(int i=0;i<12;i++){
  int c=DG[i],p=ma[i]>=0,b=11-p-c,full=H[i],ne=eds(full),cm=matches(full);
  for(int gap=0;gap<=1;gap++){
   int b0=b-gap,ls=std::max(i==u||i==v?10:5,b0);
   int hi=std::min({am[i][c][gap], (ne+b0)/2, C2(c)-cm-ne+b0});
   if(hi<ls)hi=-100;
   cheap[i][gap]=hi;
  }
  maxs+=std::max(cheap[i][0],cheap[i][1]);if(cheap[i][0]<0&&cheap[i][1]<0)return;
 }
 if(maxs<92)return;ct[1]++;
 int needA=-1,needB=-1,n=0;
 for(int i=1;i<12;i++)for(int j=i+1;j<12;j++)if(j!=ma[i]&&!has(i,j)){
  int ff=H[i]&H[j]&~1;
  int ne=0;
  for(int a=ff;a;a&=a-1){
   int x=at(a);
   int yset=(a^(1<<x))&H[x];
   for(int b=yset;b;b&=b-1){int y=at(b);int q=(1<<x)|(1<<y)|(1<<i)|(1<<j);if(!shareTri[q])ne++;}
  }
  if(!ne){if(n++)return;needA=i;needB=j;}
 }
 ct[2]++;
 for(int i=1;i<12;i++)for(int j=i+1;j<12;j++)if(j!=ma[i]&&!has(i,j)&&(n==0||(needA==i&&needB==j))){
  int m=0;
  for(int t=0;t<12;t++){int g=t==i||t==j,c=DG[t],p=ma[t]>=0,b=11-p-c-g,bb=ALL ^ H[t] ^ (1<<t),d=0,inside=eds(bb),sum=0,high=-1;
   for(int a=bb;a;a&=a-1){int w=at(a);int pr=(w!=ma[t])&&!(g&&(w==i||w==j));int val=DG[w]-2*pr;sum+=val;high=std::max(high,val);}
   d=std::max(high,sum-inside);int mx=std::min(cheap[t][g],(37-(11-p-g)-d)/2);
   if(mx<std::max(p?5:10,b)){m=-1000;break;}
   m+=mx;umax[t]=mx;lmin[t]=std::max(p?5:10,b);
  }
  if(m<92)continue;ct[3]++;printf("BOARD %d %d",i,j);textH();puts("");
  cover(i,j);
 }
}

// A is an upper bound on all through-block occurrences at settled vertices.
// D is the full degree still required on unsettled vertices.  Ignore the
// unsettled edges and the integral gap allocation to build an upper bound.
const int YY[]={1,6,7,8,9,10,11};int DP[8][80],top[12][12];
void gy(int rr,int need,int A,int D){
 if(D<0||D>=80||(!literal&&A+DP[rr][D]<92)||need>C2(7-rr)||need<0)return;
 if(rr>=7){if(need==0)check();return;}
 int x=YY[rr],pool=0;for(int k=rr+1;k<7;k++)if(YY[k]!=ma[x])pool|=1<<YY[k];
 int init=pc(H[x]),lo=std::max(0,imin[x]-init),hi=std::min({pc(pool),imax[x]-init,need});
 if(lo>hi)return;
 for(int s=pool;;s=(s-1)&pool){
  int ns=pc(s),c=ns+init;
  if(ns>=lo&&ns<=hi&&D>=c&&need-ns<=C2(6-rr)&&(literal||A+top[x][c]+DP[rr+1][D-c]>=92)){
   for(int a=s;a;a&=a-1)setE(x,at(a),1);
   gy(rr+1,need-ns,A+top[x][c],D-c);
   for(int a=s;a;a&=a-1)setE(x,at(a),0);
  }
  if(!s)break;
 }
}
void starty(int need){
 int A=6,D=70;int ym=(2|4032);
 for(int i=1;i<12;i++)for(int c=0;c<12;c++)top[i][c]=std::max(am[i][c][0],am[i][c][1]);
 for(int z=2;z<=5;z++){
  int F=H[z],c=pc(F),p=ma[z]>=0,fy=F&ym;
  int ne=eds(F),w=C2(pc(fy))-matches(fy); // as yet unchosen edges inside YY
  int mx=-100;
  for(int g=0;g<2;g++){
   int b=11-p-g-c,va=std::min({am[z][c][g],(ne+w+b)/2,C2(c)-matches(F)-ne+b});
   if(va>=std::max(b+3,p?5:10))mx=std::max(mx,va); // three fixed central blocks through z
  }
  if(!literal&&mx<0)return;D-=c;A+=(literal?99:mx);
 }
 for(auto&r:DP)for(int &a:r)a=-1000;
 DP[7][0]=0;
 for(int r=6;r>=0;r--){int x=YY[r],mi=std::max(imin[x],pc(H[x]));
  for(int c=mi;c<=imax[x];c++)for(int a=c;a<80;a++)DP[r][a]=std::max(DP[r][a],top[x][c]+DP[r+1][a-c]);
 }
 gy(0,need,A,D);
}
void gz(int z,int need){
 if(z==6){starty(need);return;}
 int ymask=(2|4032)&~(H[z]|mate(z));int init=pc(H[z]);
 for(int s=ymask;;s=(s-1)&ymask){
  int n=pc(s);if(n+init>=imin[z]&&n+init<=imax[z]){
   for(int a=s;a;a&=a-1)setE(z,at(a),1);
   gz(z+1,need-n);
   for(int a=s;a;a&=a-1)setE(z,at(a),0);
  }
  if(!s)break;
 }
}
int main(int argc,char**argv){literal=argc==2&&std::strcmp(argv[1],"--literal")==0;for(int b=0;b<4096;b++)if(pc(b)==4){int k=0,l=0;BL[b].m=b;for(int i=0;i<12;i++)if(b>>i&1){BL[b].tri[k]=(b^(1<<i));BL[b].t[k++]=i;for(int j=i+1;j<12;j++)if(b>>j&1)BL[b].e[l++]=ecode(i,j);}}while(scanf("%d%d",&u,&v)==2){for(int i=0;i<12;i++)scanf("%d",ma+i);
 for(int i=0;i<12;i++){H[i]=0;int p=ma[i]>=0;imin[i]=p?4:8;imax[i]=p?8:10;for(int c=0;c<12;c++)for(int g=0;g<2;g++){int b=11-p-c-g;am[i][c][g]=(b<1+p?-100:std::min({(C2(c)-std::max(0,c-6)+2*b)/3,(C2(c+b)-std::max(0,c+b-6))/3,((5-p)*c+b)/3,p?99:12}));}}
 int r=0;for(int z=2;z<=5;z++)setE(0,z,1);for(int z=2;z<=5;z++)for(int y=z+1;y<=5;y++){setE(z,y,1);setE(z,6+r,1);setE(y,6+r,1);fixed_b[r]=(1|(1<<z)|(1<<y)|(1<<(6+r)));r++;}
 for(int i=0;i<4096;i++)shareTri[i]=bans(i);
 memset(ct,0,sizeof(ct));gz(2,15);printf("%d %d total",u,v);for(int i=0;i<7;i++)printf(" %lld",ct[i]);puts("");fflush(stdout);
 }}
