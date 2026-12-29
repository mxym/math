using A39=array<L,39>;using Col=L;using ll=uint64_t;
int pop(L x){return pc(x);}int ind(L x){return ct(x);}
#include "prank.hpp"
#include "xrank.hpp"
struct Ledger{A39 A{};Proj pr;unique_ptr<XGen> X;
 Ledger(Deck&d){copy(d.A,d.A+39,A.begin());pr.init(A);X=make_unique<XGen>(A,pr);}
 struct C{L m;int x,y;};long long nodes=0;
 int run(Deck&a,Deck&b){
 vector<C>cand;int sx[8192],sy[8192];fill(sx,sx+8192,-1);fill(sy,sy+8192,-1);
 for(int i=0;i<60;i++){L la=(a.xl[i]>>3)&4095,ra=(b.xl[i]>>15)&4095;assert(la==((a.xh[i]>>3)&4095)&&ra==((b.xh[i]>>15)&4095));assert(sx[la]<0&&sy[ra]<0);sx[la]=sy[ra]=i;}
 for(auto&c:X->cols){L m=c.m;int x=sx[m>>3&4095],y=sy[m>>15&4095];assert(x>=0&&y>=0);if(a.fg[x]!=b.fg[y]||(m&~(a.xh[x]&b.xh[y]))||((a.xl[x]|b.xl[y])&~m))continue;
 bool ok=true;for(int k=0;k<4;k++){int w=a.fg[x]>>k&1;int t=4*(1-w)+pc(m&a.mfield[k][0])-pc(m&a.mfield[k][1]);L ax=0,bx=0;for(int h=0;h<60;h++){if(a.fg[h]>>k&1)ax|=1ull<<h;if(b.fg[h]>>k&1)bx|=1ull<<h;}if(t<max(pc(a.el[x]&ax),pc(b.el[y]&bx))||t>min(pc(a.eh[x]&ax),pc(b.eh[y]&bx))){ok=false;break;}}
 if(ok)cand.push_back({m,x,y});}
 using Dom=array<vector<int>,60>;Dom d;for(int n=0;n<(int)cand.size();n++)d[cand[n].x].push_back(n);
 int target[39][39];for(int i=0;i<39;i++)for(int j=i;j<39;j++)target[i][j]=i==j?14-pc(a.A[i]):2-int(a.A[i]>>j&1)-pc(a.A[i]&a.A[j]);
 int num[39][4];for(int i=0;i<39;i++)for(int k=0;k<4;k++)num[i][k]=4+4*(int(a.mfield[k][0]>>i&1)-int(a.mfield[k][1]>>i&1))+pc(a.A[i]&a.mfield[k][0])-pc(a.A[i]&a.mfield[k][1]);
 const int budget=3000;auto rec=[&](auto&&self,Dom& ds)->int{
 if(++nodes>budget)return 2;
 for(int it=0;it<5;it++){bool changed=false;int lo[39][39]{},hi[39][39]{},mn[39][4]{},mx[39][4]{};L yp[60]{},ycover=0;
 for(int i=0;i<60;i++){if(ds[i].empty())return 0;L au=0,al=all,hm[39]{};for(int n:ds[i]){auto &c=cand[n];au|=c.m;al&=c.m;yp[i]|=1ull<<c.y;for(L s=c.m;s;s&=s-1)hm[ct(s)]|=c.m;}ycover|=yp[i];for(int u=0;u<39;u++){
 if(hm[u])for(L s=hm[u]&(-(1ull<<u));s;s&=s-1)hi[u][ct(s)]++;
 if(al>>u&1)for(L s=al&(-(1ull<<u));s;s&=s-1)lo[u][ct(s)]++;
 for(int k=0;k<4;k++)if(a.fg[i]>>k&1){mn[u][k]+=al>>u&1;mx[u][k]+=au>>u&1;}}}
 if(ycover!=ext)return 0;for(int i=0;i<39;i++){for(int j=i;j<39;j++)if(lo[i][j]>target[i][j]||hi[i][j]<target[i][j])return 0;for(int k=0;k<4;k++)if(mn[i][k]>num[i][k]||mx[i][k]<num[i][k])return 0;}
 int own[60];fill(own,own+60,-1);auto aug=[&](auto&&self,int x,L&vs)->bool{for(L s=yp[x]&~vs;s;s&=s-1){int j=ct(s);if(vs>>j&1)continue;vs|=1ull<<j;if(own[j]<0||self(self,own[j],vs)){own[j]=x;return true;}}return false;};for(int x=0;x<60;x++){L vs=0;if(!aug(aug,x,vs))return 0;}
 for(int i=0;i<60;i++){auto &cd=ds[i];vector<int>newds;for(int n:cd){auto&c=cand[n];bool ok=true;
 for(int j=0;j<60&&ok;j++)if(j!=i){bool good=false;int x=c.x,y=c.y;for(int t:ds[j]){auto&d=cand[t];if(d.y==y)continue;int g=pc(c.m&d.m);int ed0=max(int(a.el[x]>>j&1),int(b.el[y]>>d.y&1)),ed1=min(int(a.eh[x]>>j&1),int(b.eh[y]>>d.y&1));int minext=max(pc(a.el[x]&a.el[j]),pc(b.el[y]&b.el[d.y]));int maxext=min(pc(a.eh[x]&a.eh[j]),pc(b.eh[y]&b.eh[d.y]));if(ed0<=ed1&&g+minext<=2-ed0&&g+maxext>=2-ed1){good=true;break;}}if(!good)ok=false;}
 if(ok)newds.push_back(n);}if(newds.empty())return 0;if(newds.size()!=cd.size()){changed=true;cd.swap(newds);}}
 if(!changed)break;}
 int best=-1;for(int i=0;i<60;i++)if(ds[i].size()>1&&(best<0||ds[i].size()<ds[best].size()))best=i;if(best<0)return 1;for(int n:ds[best]){Dom alt=ds;alt[best]={n};int z=self(self,alt);if(z)return z;}return 0;};
 return rec(rec,d);}
};
