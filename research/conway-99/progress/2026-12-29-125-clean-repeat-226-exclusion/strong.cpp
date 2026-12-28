#include "twocore.hpp"
struct Full{
 static const int K=24,T=27;
 ui a[K]={},ps[2]={127,911},ns[2]={261120,16518144};
 int b[600]={},sz[T];short yy[T][2];int deg[K][T],id[T][T],nsr,ncl,ne,nh,signhand,nr;vector<vector<term>> cols;
 vector<pair<int,ui>>tags;
#include "bounds.inc"
 void edge(int u,int v){a[u]|=1<<v;a[v]|=1<<u;}
 void setup(Model &old, ui *bm){
  for(int j=0;j<18;j++)a[j]=old.a[j];
  for(int j=0;j<6;j++)for(int i=0;i<18;i++)if(bm[j]>>i&1)edge(18+j,i);
  ns[1]=((63u<<18)|3072);
  for(int j=0;j<K;j++){sz[j]=1;for(int k=0;k<2;k++)yy[j][k]=int(ps[k]>>j&1)-int(ns[k]>>j&1);}
  for(int j=K;j<T;j++){sz[j]=(j==K?10:j==K+1?18:47);for(int k=0;k<2;k++)yy[j][k]=j==K?-1:0;}
  nr=0;for(int u=0;u<T;u++)for(int v=u;v<T;v++)if(v!=u||u>=K){id[u][v]=nr;b[nr++]=2*sz[u]*(sz[v]-(u==v));}
  nsr=nr;nr+=3*K;ncl=nr;for(int j=K;j<T;j++)b[nr++]=sz[j];
  ne=nr;b[nr++]=2;b[nr++]=2;nh=nr;b[nr++]=18;signhand=nr;nr+=3;assert(nr<=600);
 }
 bool row(int t,ui m,int *d){
  for(int j=0;j<K;j++)d[j]=m>>j&1;
  int h=pc(m&15),A=pc(m&258048),B=pc(m&(63u<<18)),C=pc(m&3072),P=pc(m&112),N=pc(m&896);
  int b=h+P+4*yy[t][0]+2-C-A;if(b!=h+N+4*yy[t][1]+2-C-B)return false;
  int dd=(t<4?8:8-2*h-2*b)-C-A-B;int o=14-pc(m)-b-dd;d[K]=b;d[K+1]=dd;d[K+2]=o;
  for(int j=K;j<T;j++)if(d[j]<0||d[j]>sz[j]-(t==j))return false;
  for(int j=0;j<2;j++){int pos=pc(m&ps[j]),z=yy[t][j];if((z==1&&pos!=(t<4))||(z==0&&pos>2)||(z==-1&&(pos<2||pos>4)))return false;}
  if(t>=10&&t<12&&dd<1)return false;
  if(t==K&&(m&15)!=3&&(m&15)!=12&&dd<2)return false;
  if(t==K+1){bool cm=false;for(int j=10;j<12;j++)if(m>>j&1&&(a[j]&m&15))cm=true;if(!cm&&!b)return false;}
  int fp=P+B,fn=N+A,f=yy[t][0]-yy[t][1];
  if(f==1&&(fp!=0||fn!=4))return false;if(f==-1&&(fp!=4||fn!=0))return false;if(!f&&(fp!=fn||fp>3))return false;
  return true;
 }
 string build(Model &old,ui *bm){
  setup(old,bm);
  for(int u=0;u<K;u++){
   if(!row(u,a[u],deg[u]))return "fixed";
   if(yy[u][0]==1||yy[u][1]==1)for(int k=0;k<2;k++)if(yy[u][k]==1)for(ui w=a[u]&ns[k];w;w&=w-1)if(a[__builtin_ctz(w)]&a[u]&ns[k])return "triangle";
   for(int j=0;j<T;j++)for(int k=j;k<T;k++)if(j!=k||j>=K)b[id[j][k]]-=deg[u][j]*(deg[u][k]-(j==k))+(u==j?deg[u][k]:0);
   for(int j=0;j<3;j++)b[nsr+3*u+j]=deg[u][K+j];
   for(int k=0;k<2;k++){int po=pc(a[u]&ps[k]);b[ne+k]-=(yy[u][k]==0&&po==2)||(yy[u][k]==-1&&po==4);}
   if(yy[u][0]==yy[u][1]){int h=pc(a[u]&896)+pc(a[u]&258048);b[nh]-=h*(h-1)/2;}
  }
  for(int j=0;j<signhand;j++)if(b[j]<0)return "margin";
  for(int j=0;j<int(old.masks.size());j++){
   auto [t0,m0]=old.masks[j];int nb=old.bnb[j];if(t0==19)continue;int t=t0==18?K:t0==20?K+1:K+2;
   for(ui bs=0;bs<64;bs++)if(pc(bs)==nb){
    ui m=m0|(bs<<18);int d[T];if(!row(t,m,d))continue;bool ok=true;
    for(int u=0;u<K&&ok;u++){
     if(pc(m&a[u])>2-int(m>>u&1)){ok=false;break;}
     if(!(m>>u&1))continue;if(!deg[u][t]){ok=false;break;}
     if(t==K)for(int k=0;k<2;k++){if((ps[k]>>u&1)&&(m&a[u]&ns[k]))ok=false;if((ns[k]>>u&1)&&(m&a[u]&ps[k]))ok=false;}
    }
    if(!ok)continue;vector<term> cl;auto put=[&](int r,int x){if(x){if(x>b[r])ok=false;cl.push_back({short(r),short(x)});}};
    for(int u=0;u<T&&ok;u++)if(d[u]||u==t)for(int v=u;v<T;v++)if(d[v]&&(u!=v||u>=K))put(id[u][v],d[u]*(d[v]-(u==v))+(u==t?d[v]:0));
    if(!ok)continue;
    for(int u=0;u<K;u++)if(m>>u&1)put(nsr+3*u+t-K,1);
    put(ncl+t-K,1);
    for(int k=0;k<2;k++){int po=pc(m&ps[k]);put(ne+k,(yy[t][k]==0&&po==2)||(yy[t][k]==-1&&po==4));}
    int hf=pc(m&896)+pc(m&258048);put(nh,hf*(hf-1)/2);
    if(!ok)continue;
    int idx=signhand;for(int u=K;u<T;u++)for(int v=u+1;v<T;v++){int x=(t==u?d[v]:0)-(t==v?d[u]:0);if(x)cl.push_back({short(idx),short(x)});idx++;}
    tags.push_back({t,m});cols.push_back(move(cl));
   }
  }
  vector<int> cov(nr);for(auto &cl:cols)for(auto tr:cl)if(tr.v>0)cov[tr.r]++;
  for(int i=0;i<nr;i++)if(b[i]>0&&!cov[i])return "missing";
  return bounds();
 }
 void dump(){printf("%d %d\n",nr,int(cols.size()));for(int i=0;i<nr;i++)printf("%d ",b[i]);puts("");for(auto &c:cols){for(auto t:c)printf("%d:%d ",t.r,t.v);puts("");}}
};
int main(int argc,char**argv){int idx,r,j,v,p,q,m,xx[6];while(scanf("%d%d%d%d%d%d%d%d%d%d%d%d%d",&idx,&r,&j,&v,&p,&q,&m,&xx[0],&xx[1],&xx[2],&xx[3],&xx[4],&xx[5])==13){
 Model a;auto z=a.build(r,v,p,q,xx);if(z!="live"){printf("unexpected %d\n",idx);exit(1);}
 if(argc>1){ui bm[6];for(ui &p:bm)assert(scanf("%u",&p)==1);Full f;auto s=f.build(a,bm);if(s=="live")f.dump();else printf("%s\n",s.c_str());break;}
 Branch b;b.init(a);int tall=0;map<string,int>sum;
 b.emit=[&](ui*bm){Full f;auto s=f.build(a,bm);sum[s]++;if(s=="live"){printf("L %d %d",idx,tall);for(int j=0;j<6;j++)printf(" %u",bm[j]);printf(" %d\n",int(f.cols.size()));}tall++;};
 b.rec(0);printf("C %d %d",idx,tall);for(auto [k,v]:sum)printf(" %s=%d",k.c_str(),v);puts("");fflush(stdout);
}return 0;
}
