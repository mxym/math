#include<bits/stdc++.h>
using namespace std;using u=unsigned;int pc(u x){return __builtin_popcount(x);}int lb(u x){return __builtin_ctz(x);}const int N=26,D=16;u A[N],R[D],fixD[D],varI;int wh[N],F[72][12],can[72][N],countR[72],W[72],wi[72],bm[72],nt,sp,pool,E;int need[N],cap[N][N],base[N],npair[D][D],rID[D];long long nodes,lim;int source;
#include "both.hpp"
struct Hflow{
 int needW[4],needB[4],c[4][4],pool=0,maxB[4],cnt=0;
 void make(int *a,int *b){copy(a,a+4,needW);copy(b,b+4,needB);}
 bool final(int *x,int *y,int rd){
  if(rd<0)return false;int sa=0,sb=0;for(int i=0;i<4;i++){if(x[i]<0||y[i]<0)return false;sa+=x[i];sb+=y[i];}if(sa!=sb||sa>rd||rd-sa>pool)return false;
  for(int m=1;m<16;m++){int r=0,t=0;for(int i=0;i<4;i++)if(m>>i&1)r+=x[i];for(int j=0;j<4;j++){int k=0;for(int i=0;i<4;i++)if(m>>i&1)k+=c[i][j];t+=min(k,y[j]);}if(t<r)return false;}return true;
 }
};
Hflow finance[N+72];int debt[N][4],preB[N][4],rnew[D];

Proj pnm,plus3;map<pair<int,u>,int> oid;int sel[D],srole[D],sind[D];struct opt{u mask,nob,req;int id;}; vector<opt> dom[D];u assigned[D],sa[D][N];struct templ{int id,overlap,role[D];u fixed[D],edges[D];};

using ID3=tuple<int,int,int>;map<ID3,vector<u>> supportY;int templID;
#include "mutual.hpp"
int dfs(u rem){if(++nodes>lim)return 2;if(!rem){if(*min_element(need,need+N)!=0||*max_element(need,need+N)!=0)return 0;
 for(int y=0;y<N;y++){int a[4];copy(finance[y].needW,finance[y].needW+4,a);int rd=14-pc(A[y]);for(int j=0;j<D;j++)if(assigned[j]>>y&1){rd--;for(int k=0;k<4;k++)a[k]-=wi[rnew[j]]>>k&1;}
 if(!finance[y].final(a,debt[y],rd))return 0;}return 1;}u no=0,yes=0;int n=pc(rem);for(int j=0;j<N;j++){if(need[j]<0||need[j]>n)return 0;if(!need[j])no|=1u<<j;if(need[j]==n)yes|=1u<<j;}u ban[N]={};for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(!cap[i][j]){ban[i]|=1u<<j;ban[j]|=1u<<i;}
 int best=-1,bs=1<<29,mn[N]={},mx[N]={};vector<opt> bp;
 for(u rr=rem;rr;rr&=rr-1){int v=lb(rr);vector<opt> valid;u all=(1<<26)-1,any=0;
  for(auto &a:dom[v]){u m=a.mask;bool afford=true;for(u t=m;t&&afford;t&=t-1){int a=lb(t);for(int k=0;k<4;k++)if((bm[rnew[v]]>>k&1)&&debt[a][k]==0)afford=false;}if(!afford)continue;
  for(int j=0;j<D;j++)if(!(rem>>j&1)&&rnew[j]==rnew[v]&&fixD[j]==fixD[v]&&R[j]==R[v]&&(j<v?assigned[j]>m:assigned[j]<m)){afford=false;break;}if(!afford)continue;
  if((m&no)||(yes&~m))continue;
    bool ok=true;for(u t=m;t;t&=t-1)if(ban[lb(t)]&m){ok=false;break;}if(!ok)continue;
    for(int j=0;j<D;j++)if(!(rem>>j&1)&&(pc(assigned[j]&m)>npair[v][j]||!((pnm.ok[a.id][sel[j]] & plus3.ok[a.id][sel[j]])&(1<<((R[v]>>j)&1))))){ok=false;break;}if(!ok)continue;
    // Incidences to fixed real neighbors from the new-new graph.  Every edge here is already known.
    u nbs=R[v]&~rem;u once=0,twice=0;for(u t=nbs;t;t&=t-1){const u x=assigned[lb(t)];twice|=once&x;once|=x;}if((once&a.nob)||(twice&a.req))continue;
    for(u t=nbs;t;t&=t-1){int j=lb(t);u other=R[j]&~rem;for(u t0=m;t0;t0&=t0-1){int p=lb(t0),z=(assigned[j]>>p&1)+pc(A[p]&assigned[j])+1;for(u k=other;k;k&=k-1)z+=assigned[lb(k)]>>p&1;if(z>2){ok=false;break;}}if(!ok)break;}if(!ok)continue;
    valid.push_back(a);all&=m;any|=m;
  }if(valid.empty())return 0;for(u t=all;t;t&=t-1)mn[lb(t)]++;for(u t=any;t;t&=t-1)mx[lb(t)]++;
  if((int)valid.size()<bs){best=v;bs=valid.size();bp.swap(valid);}
 }for(int j=0;j<N;j++)if(mn[j]>need[j]||mx[j]<need[j])return 0;
 for(auto &a:bp){u m=a.mask;int nn=D-pc(rem);srole[nn]=best;sind[nn]=a.id;
 if(!pnm.psd(nn+1,srole,sind,R)||!plus3.psd(nn+1,srole,sind,R))continue;sel[best]=a.id;assigned[best]=m;for(u r=m;r;r&=r-1){int a=lb(r);need[a]--;for(int d=0;d<4;d++)debt[a][d]-=(bm[rnew[best]]>>d)&1;for(u s=r&(r-1);s;s&=s-1){int b=lb(s);cap[a][b]--;cap[b][a]--;}}
  int ret=dfs(rem&~(1u<<best));for(u r=m;r;r&=r-1){int a=lb(r);need[a]++;for(int d=0;d<4;d++)debt[a][d]+=(bm[rnew[best]]>>d)&1;for(u s=r&(r-1);s;s&=s-1){int b=lb(s);cap[a][b]++;cap[b][a]++;}}if(ret)return ret;
 }return 0;
}
int main(int ac,char**av){ifstream f(av[1]),ff(av[2]);lim=stoll(av[3]);f>>nt>>sp>>pool;for(auto&t:wh)f>>t;for(int i=0;i<nt;i++){f>>countR[i];for(int&x:F[i])f>>x;for(int&x:can[i])f>>x;for(int j=0;j<4;j++){W[i]+=F[i][j+4]-F[i][j];wi[i]|=(F[i][j]<0)<<j;bm[i]|=(F[i][4+j]<0)<<j;}}
 vector<templ> tt;templ t;while(ff>>t.id>>t.overlap){for(auto&x:t.role)ff>>x;for(auto&x:t.fixed)ff>>x;for(auto&x:t.edges)ff>>x;tt.push_back(t);}
 u si=0;for(int h=0;h<N;h++)if(W[wh[h]]==-2)si|=1u<<h;assert(pc(si)==6);const u pm=63u<<14,mm=63u<<20,helpers=(1<<5)|(1<<6)|(1<<8)|(1<<9);
 ifstream exact(av[4]),hy(av[5]);vector<vector<int>> EE(nt,vector<int>(nt));for(auto&row:EE)for(auto &x:row)hy>>x;assert(hy);
 for(int h=0;h<N+nt;h++){int u=h<N?wh[h]:h-N;auto &v=finance[h];for(int w=0;w<nt;w++)if(W[w]==0&&(EE[u][w]&2)){
 if(w>=sp){v.pool=pool;continue;}if(!countR[w])continue;
 assert(pc(wi[w])==1&&pc(bm[w])==1);v.c[lb(wi[w])][lb(bm[w])]+=countR[w];v.cnt+=countR[w];
 }}for(int ai=6;ai<ac;ai++){ifstream lists(av[ai]);int t,u,m,n;while(lists>>t>>u>>m>>n){auto& v=supportY[{t,u,m}];assert(v.empty());v.resize(n);for(auto&x:v)lists>>x;assert(lists);}}int bn=0;while(cin>>A[0]){for(int h=1;h<14;h++)cin>>A[h];for(int h=0;h<14;h++){u x;cin>>x;A[h]|=x<<14;}for(int h=14;h<N;h++){u x;cin>>x;A[h]=x<<14;for(int j=0;j<14;j++)A[h]|=((A[j]>>h)&1)<<j;}
  bn++;set<pair<int,u>> ext;string tag;int row,pass;exact>>tag>>row;assert(row==bn);
  if(tag=="SKIP"){cout<<bn<<" 0 0 0 0 0\n";continue;}exact>>pass;assert(tag=="LIVE");
  for(int r=0;r<pass;r++){int u,a,b;exact>>u>>a>>b;ext.emplace(u,a|(b<<14));}
  vector<vector<int>> GG(31,vector<int>(31));for(int i=0;i<4;i++)for(int j=0;j<4;j++){
  int sm=0;for(int h=0;h<26;h++)sm+=F[wh[h]][4+i]*F[wh[h]][4+j];for(int h=0;h<sp;h++)sm+=countR[h]*F[h][4+i]*F[h][4+j];GG[i][j]=9*sm-44;}
 for(int h=0;h<26;h++){for(int j=0;j<4;j++)GG[4+h][j]=GG[j][4+h]=63*F[wh[h]][4+j]+14;for(int j=0;j<26;j++)GG[4+h][4+j]=189*(h==j)+7-63*int((A[h]>>j)&1);}
 int eI=tt[0].overlap,ds=0;for(int v=0;v<D;v++){eI+=pc(tt[0].fixed[v]&si);ds+=pc(tt[0].edges[v]);}eI+=ds/2;
 GG[30][30]=9*(130-14*eI)-44;
 for(int z=0;z<4;z++){int Wb=0,sb=0;for(int h=0;h<26;h++){Wb+=W[wh[h]]*F[wh[h]][4+z];if(h>=14)sb+=(h<20?1:-1)*F[wh[h]][4+z];}for(int h=0;h<sp;h++)Wb+=countR[h]*W[h]*F[h][4+z];assert((Wb-7*sb)%2==0);GG[z][30]=GG[30][z]=9*((Wb-7*sb)/2)-44;}
 vector<vector<int>> G2(26,vector<int>(26));for(int h=0;h<26;h++){int sg=h<14?0:h<20?1:-1;int U=(W[wh[h]]-3*sg+pc(A[h]&pm)-pc(A[h]&mm))/2;
 GG[4+h][30]=GG[30][4+h]=63*U+14;for(int j=0;j<26;j++)G2[h][j]=44*(h==j)-2+11*int((A[h]>>j)&1);}
 plus3.dg=42;plus3.bas=-2;plus3.pen=11;plus3.maxr=54;
 if(!pnm.init(GG)||!plus3.init(G2)){int n0=0;for(auto&t:tt)n0+=t.overlap==int((A[4]>>7)&1);cout<<bn<<" "<<n0<<" "<<n0<<" 0 0 0\n";continue;}
 oid.clear();for(auto [id,m]:ext){vector<int> v,w;for(int j=0;j<4;j++)v.push_back(63*F[id][4+j]+14);for(int j=0;j<26;j++){v.push_back(7-63*int(m>>j&1));w.push_back(-2+11*int(m>>j&1));}assert(W[id]==-2);int U=(-2+pc(m&pm)-pc(m&mm))/2;v.push_back(63*U+14);
 int z=pnm.pts.size();if(!pnm.add(v))continue;if(!plus3.add(w)){pnm.pts.pop_back();continue;}assert(pnm.pts.size()==plus3.pts.size());oid[{id,m}]=z;}pnm.build();plus3.build();
  int n0=0,n1=0,n2=0,np=0;long long total=0;
  for(int i=0;i<N;i++){int DI=4+2*W[wh[i]]+(pc(A[i]&pm)-pc(A[i]&mm))/2;assert((pc(A[i]&pm)-pc(A[i]&mm))%2==0);base[i]=DI-pc(A[i]&si);for(int j=0;j<N;j++)cap[i][j]=i==j?99:2-((A[i]>>j)&1)-pc(A[i]&A[j]);}
  for(int h=0;h<N;h++)for(int q=0;q<4;q++){int a=h==q?14-pc(A[h]):(2-int(A[h]>>q&1)-pc(A[h]&A[q]));finance[h].needW[q]=a;
 int r=4+4*F[wh[h]][q+4];for(u t=A[h];t;t&=t-1)r+=F[wh[lb(t)]][q+4];preB[h][q]=r;}
 map<tuple<int,int,u>,vector<opt>> cache;
  for(auto &q:tt){templID=q.id;if(q.overlap!=(int)(A[4]>>7&1))continue;nodes=0;np++;copy(base,base+N,need);memcpy(debt,preB,sizeof(debt));copy(q.role,q.role+D,rnew);copy(q.fixed,q.fixed+D,fixD);bool dead=false;for(int j=0;j<D;j++)R[j]=q.edges[j];
  for(int j=0;j<D;j++){int id=q.role[j],deg=pc(R[j])+pc(si&q.fixed[j]);u fix=q.fixed[j];
   for(int h=0;h<D;h++)npair[j][h]=2-int(R[j]>>h&1)-pc(R[j]&R[h]);
   auto key=make_tuple(id,deg,fix);if(!cache.count(key)){auto &v=cache[key];
   for(u part=helpers;;part=(part-1)&helpers){u k=fix|part;bool ok=true;for(int h=0;h<14;h++)if(!(can[id][h]&(1<<(k>>h&1))))ok=false;
   if(ok)for(u o=0;o<4096;o++){
    if(pc(o)>6||pc(o&63)-pc(o>>6)!=2*deg)continue;u ar=k|(o<<14);bool good=true;u nob=0,req=0;
    for(int h=14;h<26;h++)if(!(can[id][h]&(1<<(ar>>h&1)))){good=false;break;}if(!good)continue;
    for(int h=0;h<26;h++){int c=pc(A[h]&ar)+(ar>>h&1);if(c>2){good=false;break;}if(c==2)nob|=1<<h;if(c==1)req|=1<<h;}if(!good)continue;
    for(u m=ar;m&&good;m&=m-1)for(u l=m&(m-1);l;l&=l-1)if(cap[lb(m)][lb(l)]<=0){good=false;break;}
    if(!good)continue;int rd=14-pc(ar);for(int h=0;h<4;h++){int z=4+4*F[id][4+h];for(u l=ar;l;l&=l-1)z+=F[wh[lb(l)]][4+h];if(z<0||z>rd)good=false;}
    if(good&&oid.count({id,ar}))v.push_back({ar,nob,req,oid.at({id,ar})});
   }if(!part)break;}}
   dom[j].clear();for(auto&o:cache[key]){int a[4],b[4];for(int c=0;c<4;c++){
 a[c]=2-int(o.mask>>c&1)-pc(o.mask&A[c]);b[c]=4+4*F[id][4+c];for(u r=o.mask;r;r&=r-1)b[c]+=F[wh[lb(r)]][4+c];
 for(u r=R[j];r;r&=r-1){a[c]-=(wi[q.role[lb(r)]]>>c)&1;b[c]-=(bm[q.role[lb(r)]]>>c)&1;} }
 if(finance[N+id].final(a,b,14-pc(o.mask)-pc(R[j])))dom[j].push_back(o);}
 if(dom[j].empty()){dead=true;break;}
  }int v=(dead||!reduceDual())?0:dfs((1u<<D)-1);if(v==2)n2++;else if(v==1)n1++;else n0++;total+=nodes;
  }cout<<bn<<" "<<np<<" "<<n0<<" "<<n1<<" "<<n2<<" "<<total<<"\n";
 }
}
