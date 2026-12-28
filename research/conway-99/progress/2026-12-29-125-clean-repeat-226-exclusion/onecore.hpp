#include <bits/stdc++.h>
using namespace std;using ui=unsigned;int pc(ui v){return __builtin_popcount(v);}
struct term{short r,v;};struct Model{
 static const int K=18,T=22;ui a[K]={},ps[2]={127,911},ns[2]={261120,3072};
 int typS[T][2],sz[T],tags;int b[400],pairid[T][T],hid[T][T],beQ,beP,beEC,beH,beM,nr;int deg[K][T];vector<vector<term>>cols;vector<pair<int,ui>> masks;vector<int> bnb;
 void edge(int u,int v){a[u]|=1<<v;a[v]|=1<<u;}
 void setup(int root,int v,int p,int q,int m[6]){
  edge(0,1);edge(2,3);
  for(int i=0;i<9;i++)if(v>>i&1)edge(4+i/3,7+i%3);
  edge(10,0);edge(11,root);for(int j=0;j<6;j++){if(p>>j&1)edge(10,j+4);if(q>>j&1)edge(11,j+4);}
  for(int j=0;j<6;j++)for(int i=0;i<12;i++)if(m[j]>>i&1)edge(12+j,i);
  ns[0]=261120u; // bit10..17: two Cs and six A vertices (1024*255).
  ns[1]=3072;
  for(int t=0;t<K;t++){sz[t]=1;for(int i=0;i<2;i++)typS[t][i]=int(ps[i]>>t&1)-int(ns[i]>>t&1);}
  int sz0[4]={10,6,18,47},va[4][2]={{-1,-1},{0,-1},{0,0},{0,0}};
  for(int j=0;j<4;j++){sz[K+j]=sz0[j];for(int k=0;k<2;k++)typS[K+j][k]=va[j][k];}
  fill(b,b+400,0);nr=0;
  for(int u=0;u<T;u++)for(int v=u;v<T;v++)if(u!=v||u>=K){pairid[u][v]=nr;b[nr++]=2*sz[u]*(sz[v]-(u==v));}
  beQ=nr; // exact numbers of unnamed neighbors by target group for each named point
  nr+=K*4;beP=nr;for(int j=0;j<4;j++)b[nr++]=sz[K+j];
  beEC=nr;b[nr++]=2;b[nr++]=2;beH=nr;b[nr++]=18;
  beM=nr;for(int j=0;j<6;j++)b[nr++]=1; // A_j needs one same-X B neighbor
  for(int j=K;j<T;j++)for(int k=j+1;k<T;k++)hid[j][k]=nr++;
  assert(nr<400);
 }
 bool makeRow(int t,ui m,int *d){for(int j=0;j<K;j++)d[j]=m>>j&1;int h=pc(m&15),P=pc(m&112),N=pc(m&896),C=pc(m&3072),A=pc(m&258048);
  int u=h+P+4*typS[t][0]+2-C-A,v=h+N+4*typS[t][1]+2-C-u;
  if(u<0||v<0)return false;
  int one=(t<4?8:8-2*h-2*u);int dd=one-v-C-A;int o=14-pc(m)-u-v-dd;
  d[K]=u;d[K+1]=v;d[K+2]=dd;d[K+3]=o;
  for(int j=K;j<T;j++)if(d[j]<0||d[j]>sz[j]-(j==t))return false;
  for(int j=0;j<2;j++){
   int z=typS[t][j],p0=j?h+N:h+P;
   if(z==1&&p0!=(t<4))return false;if(z==0&&p0>2)return false;if(z==-1&&(p0<2||p0>4))return false;
  }
  int f=typS[t][0]-typS[t][1],fp=P+v,fn=N+A;
  if(f==1&&(fp!=0||fn!=4))return false;if(f==-1&&(fp!=4||fn!=0))return false;if(f==0&&(fp!=fn||fp>3))return false;
  if(t<4&&(u!=5||v!=2-C||dd!=4+C||A!=2-C))return false;
  if(t>=10&&t<12&&dd<1)return false;
  if(t>=12&&t<18&&v<1)return false;
  if(t==K&&(m&15)!=3&&(m&15)!=12&&dd<2)return false;
  if(t==K+1){ // B must have exactly one neighbor in A with its same X
   int count=0;for(int j=12;j<18;j++)if(m>>j&1 && (a[j]&m&15))count++;
   if(count!=1)return false;
  }
  if(t==K+2){bool cm=false;for(int j=10;j<12;j++)if(m>>j&1&&(a[j]&m&15))cm=true;if(!cm&&!u)return false;}
  return true;
 }
 string build(int root,int v,int p,int q,int mk[6]){
  setup(root,v,p,q,mk);
  for(int t=0;t<K;t++){
   if(!makeRow(t,a[t],deg[t]))return "fixed";
   for(int j=0;j<2;j++)if(typS[t][j]==1)for(int u=0;u<K;u++)if((a[t]&ns[j])>>u&1 && (a[u]&a[t]&ns[j]))return "triangle";
   for(int u=0;u<T;u++)for(int v=u;v<T;v++)if(u!=v||u>=K)b[pairid[u][v]]-=deg[t][u]*(deg[t][v]-(u==v))+(t==u?deg[t][v]:0);
   for(int j=0;j<4;j++)b[beQ+4*t+j]=deg[t][K+j];
   for(int j=0;j<2;j++){int n=pc(a[t]&ps[j]);b[beEC+j]-=(typS[t][j]==-1&&n==4)||(typS[t][j]==0&&n==2);}
   if(!typS[t][0]&&!typS[t][1]||typS[t][0]==typS[t][1]){int x=pc(a[t]&896)+pc(a[t]&258048);b[beH]-=x*(x-1)/2;}
  }
  for(int j=0;j<beM+6;j++)if(b[j]<0)return "margin";
  for(int t=K;t<T;t++){
   int h=t==K?2:(t==K+3?0:1);
   for(ui x=0;x<16;x++)if(pc(x)==h)for(ui pp=0;pp<8;pp++)for(ui nn=0;nn<8;nn++){
    int h0=h+pc(pp),h1=h+pc(nn);if((typS[t][0]==-1?(h0<2||h0>4):h0>2)||(typS[t][1]==-1?(h1<2||h1>4):h1>2))continue;
    if(t==K+1&&pp)continue;
    for(ui cc=0;cc<4;cc++)for(ui aa=0;aa<64;aa++){
     ui m=x|(pp<<4)|(nn<<7)|(cc<<10)|(aa<<12);int d[T];if(!makeRow(t,m,d))continue;
     bool ok=true;for(int j=0;j<K&&ok;j++){if(pc(m&a[j])>2-int(m>>j&1))ok=false;
      if(!(m>>j&1))continue;
      if(!deg[j][t])ok=false;
      for(int k=0;k<2&&ok;k++)if(typS[t][k]==-1){if((ps[k]>>j&1)&&(m&a[j]&ns[k]))ok=false;if((ns[k]>>j&1)&&(m&a[j]&ps[k]))ok=false;}
     }if(!ok)continue;
     vector<term> cl;auto put=[&](int k,int g){if(g){if(g>b[k])ok=false;cl.push_back({short(k),short(g)});}};
     for(int u=0;u<T&&ok;u++)if(d[u]||u==t)for(int v=u;v<T;v++)if(d[v]&&(u!=v||u>=K))put(pairid[u][v],d[u]*(d[v]-(u==v))+(t==u?d[v]:0));
     if(!ok)continue;
     for(int j=0;j<K;j++)if(m>>j&1)put(beQ+4*j+t-K,1);
     put(beP+t-K,1);
     for(int j=0;j<2;j++){int n=pc(m&ps[j]);put(beEC+j,((typS[t][j]==-1&&n==4)||(typS[t][j]==0&&n==2))?1:0);}
     if(typS[t][0]==typS[t][1]){int nf=pc(nn)+pc(aa);put(beH,nf*(nf-1)/2);}
     if(t==K+1)for(int j=12;j<18;j++)if(m>>j&1&&(a[j]&m&15))put(beM+j-12,1);
     if(!ok)continue;
     for(int u=K;u<T;u++)for(int v=u+1;v<T;v++){int g=(u==t?d[v]:0)-(v==t?d[u]:0);if(g)cl.push_back({short(hid[u][v]),short(g)});}
     cols.push_back(move(cl));masks.push_back({t,m});bnb.push_back(d[K+1]);
    }
   }
  }
  vector<int>cov(nr);for(auto &cl:cols)for(auto t:cl)if(t.v>0)cov[t.r]++;
  for(int j=0;j<nr;j++)if(b[j]>0&&!cov[j])return "missing";
  return "live";
 }
 void dump(){printf("%d %d\n",nr,int(cols.size()));for(int i=0;i<nr;i++)printf("%d ",b[i]);puts("");for(auto &c:cols){for(auto t:c)printf("%d:%d ",t.r,t.v);puts("");}}
};
