#include <array>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cassert>
using namespace std;constexpr int NL=100,C=10000;int nobs,ng;
int N[NL],G[NL][NL];unsigned char v[C][NL],u[C][NL];vector<int>ids;
struct Rel{int i,j,b[4];};vector<Rel>T;
int typ(int x,int y){return 3-2*x-y;}
unsigned long long mm[C];
int test(int r,int s){ // bits 1 and 2 respectively allow nonadjacency and adjacency.
 int ov=__builtin_popcountll(mm[r]&mm[s]),ok=ov>=3?0:ov==2?1:3;
 for(const auto&t:T){int i=t.i,j=t.j,rp=typ(v[r][i],v[r][j]),sp=typ(v[s][i],v[s][j]);int z[4];for(int k=0;k<4;k++)z[k]=t.b[k]-(rp==k)-(sp==k);if(*min_element(z,z+4)<0)return 0;
  for(int a=0;a<2;a++)if(ok>>a&1){int n=8-a,ir=u[r][i]-a*v[s][i],jr=u[r][j]-a*v[s][j],is=u[s][i]-a*v[r][i],js=u[s][j]-a*v[r][j],need=2-a-ov;
   int lr=max({0,ir+jr-n,ir-z[1],jr-z[2]}),ur=min({ir,jr,z[0],z[3]+ir+jr-n});
   int ls=max({0,is+js-n,is-z[1],js-z[2]}),us=min({is,js,z[0],z[3]+is+js-n});
   if(lr>ur||ls>us){ok^=1<<a;continue;}
   int x=ir+is-z[1],y=jr+js-z[2],w=z[3]+ir+is+jr+js-2*n;
   // sum of four positive parts has slope initially -2. Clamp its lower median breakpoint.
   auto med=[](int x,int y,int v,int w){return min(max(min(x,y),min(v,w)),min(max(x,y),max(v,w)));};
   int k=clamp(med(x,y,z[0],w),lr+ls,ur+us);
   int lo=max(0,k-z[0])+max(0,x-k)+max(0,y-k)+max(0,k-w);
   if(lo>need){ok^=1<<a;continue;}
   int di=ir-is,dj=jr-js,d=clamp(med(0,di,dj,di+dj),lr-us,ur-ls);
   int hi=n-(abs(d)+abs(d-di)+abs(d-dj)+abs(d-di-dj))/2;
   if(hi<need)ok^=1<<a;
  }
 if(!ok)return 0;}return ok;}
int main(int ac,char**av){int iz=atoi(av[1]);char nm[150];snprintf(nm,sizeof(nm),"cadj-%03d.txt",iz);FILE*f=fopen(nm,"r");assert(f);assert(fscanf(f,"%d%d",&nobs,&ng)==2&&nobs<NL);for(int i=0;i<nobs;i++)assert(fscanf(f,"%d",N+i)==1);for(int i=0;i<nobs;i++)for(int j=0;j<nobs;j++)assert(fscanf(f,"%d",&G[i][j])==1);
 for(int r=0;r<ng;r++){int q,z;assert(fscanf(f,"%d",&q)==1);ids.push_back(q);for(int i=0;i<nobs;i++){assert(fscanf(f,"%d",&z)==1);assert(z==0||z==1);v[q][i]=z;}for(int i=0;i<nobs;i++){assert(fscanf(f,"%d",&z)==1);assert(z>=0&&z<=8);u[q][i]=z;}}
 for(int i=0;i<nobs;i++)for(int j=0;j<i;j++){int c=G[i][j];Rel x={i,j,{c,N[i]-c,N[j]-c,60-N[i]-N[j]+c}};T.push_back(x);}
 sort(T.begin(),T.end(),[](const Rel&a,const Rel&b){return *min_element(a.b,a.b+4)<*min_element(b.b,b.b+4);});fclose(f);snprintf(nm,sizeof(nm),"anchor-%03d.txt",iz);f=fopen(nm,"r");int r,x,z,p,q; char other[150];snprintf(other,sizeof(other),"cadj-mask-%03d.txt",iz);
 FILE* mf=fopen(other,"r");assert(mf);for(int i:ids){int k;assert(fscanf(mf,"%d%llu",&k,mm+i)==2&&k==i);}assert(fscanf(mf,"%d",&r)==EOF);fclose(mf);
 while(fscanf(f,"%d%d%d%d%d",&r,&x,&z,&p,&q)==5){array<int,4>ct{};vector<unsigned char>buf(C,0);for(int i:ids)if(i!=r){int a=test(i,r);ct[a]++;buf[i]=a;}snprintf(nm,sizeof(nm),"adjoint-%03d-%d.bin",iz,r);FILE*g=fopen(nm,"wb");fwrite(buf.data(),1,buf.size(),g);fclose(g);printf("%d %d %d %d %d %d\n",iz,r,ct[0],ct[1],ct[2],ct[3]);fflush(stdout);}}
