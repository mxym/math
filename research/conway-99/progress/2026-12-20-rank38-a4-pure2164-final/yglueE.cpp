#include <bits/stdc++.h>
using namespace std;using V=array<int,4>;typedef unsigned U;int mo(int a){a%=7;return a<0?a+7:a;}int iv[]={0,1,4,5,2,3,6};int dot(V a,V b){int z=0;for(int i=0;i<4;i++)z+=a[i]*b[i];return z;}struct Alt{int w,a,b;V h;};int N,ty[1000];U sp[1000],sb[1000];int Qb[12][12];vector<Alt>A;vector<vector<char>>G;vector<vector<int>>neg;int site[6];vector<int> bcol[1000];long long roots=0,rkMore=0,phys=0,signedS=0,classes=0,true2=0,known=0,alc=0;
int PA[6],Ndeg[6],crossload[6],globec;struct Cand{int x,p;V v,d;};vector<Cand> bank;vector<int> opt[1000];int load1[12],load2[12],snum[12][12],smix[12][24];vector<int> chose;int mod7(int k){return mo(k);}
int solvs[6],cur[6][6];vector<int>as;int ec=0;long long pairassign=0;
void test(const vector<int>&w,int t,unsigned dummy,int remB){
 if(t==6){for(int i=0;i<6;i++){if(crossload[i]!=1+__builtin_popcount((unsigned)PA[i])||Ndeg[i]!=__builtin_popcount((unsigned)bank[chose[i]].p)-1)return;}for(int i=0;i<12;i++)if(load1[i]!=load2[i])return;true2++;if(true2<=4){cout<<"RETAIN";for(int x:site)cout<<" "<<x;cout<<" /";for(int q:chose)cout<<" "<<bank[q].x<<":"<<bank[q].p;cout<<"\n";}return;}
 for(int z:opt[w[t]]){auto&y=bank[z];int x=y.x;
  int mask=y.p,a=A[x].a,b=A[x].b,nd=__builtin_popcount((unsigned)mask)-1;if(load2[a]>=load1[a]||load2[b]>=load1[b]||snum[a][b]>=Qb[a][b])continue;
  bool yes=true;for(int i=0;i<6;i++)if((mask>>i&1)&&crossload[i]>=1+__builtin_popcount((unsigned)PA[i]))yes=false;if(!yes)continue;
  int links=0,deg=0;for(int v=0;v<t;v++){auto&o=bank[chose[v]];int j=o.x;int old=__builtin_popcount(sp[x]&sp[j])+__builtin_popcount(sb[x]&sb[j])+__builtin_popcount((unsigned)(mask&o.p));if(old>2){yes=false;break;}
   int sc=G[x][j]-dot(y.v,o.d)-dot(o.v,y.d);
   for(int u=0;u<4;u++)for(int c=0;c<4;c++)sc+=y.v[u]*cur[u][c]*o.v[c];int ed=mo(sc);
   if(ed>1||old+ed>2){yes=false;break;}if(ed){deg++;links|=1<<v;if(Ndeg[v]>=__builtin_popcount((unsigned)o.p)-1){yes=false;break;}}}
  if(!yes||deg>nd||deg+(5-t)<nd)continue;
  for(U g=sp[x];g&&yes;g&=g-1){int k=__builtin_ctz(g);if(smix[a][k]>=2-int(k/8==a/4)||smix[b][k]>=2-int(k/8==b/4))yes=false;}if(!yes)continue;
  load2[a]++;load2[b]++;snum[a][b]++;for(U g=sp[x];g;g&=g-1){int k=__builtin_ctz(g);smix[a][k]++;smix[b][k]++;}for(int i=0;i<6;i++)crossload[i]+=mask>>i&1;for(int i=0;i<t;i++)Ndeg[i]+=links>>i&1;Ndeg[t]=deg;
  chose.push_back(z);test(w,t+1,0,0);chose.pop_back();for(int i=0;i<6;i++)crossload[i]-=mask>>i&1;for(int i=0;i<t;i++)Ndeg[i]-=links>>i&1;
  for(U g=sp[x];g;g&=g-1){int k=__builtin_ctz(g);smix[a][k]--;smix[b][k]--;}load2[a]--;load2[b]--;snum[a][b]--;}
}
void doPlus(int rank){
 roots++;if(rank!=4){rkMore++;return;}int piv[4]={},B[4][8]{},seen[4]={},k=0;for(int q=0;q<6&&k<4;q++){
 V h=A[site[q]].h;for(int t=0;t<4;t++)if(h[t]){if(seen[t]){int v=h[t];for(int c=t;c<4;c++)h[c]=mo(h[c]-v*B[t][c]);continue;}seen[t]=1;int vv=iv[h[t]];for(int c=t;c<4;c++)B[t][c]=h[c]*vv%7;piv[k++]=q;break;}}
 assert(k==4);for(int i=0;i<4;i++)for(int j=0;j<8;j++)B[i][j]=j<4?A[site[piv[i]]].h[j]:int(j==i+4);
 for(int t=0;t<4;t++){int r=t;while(r<4&&!B[r][t])r++;assert(r<4);for(int j=0;j<8;j++)swap(B[t][j],B[r][j]);int v=iv[B[t][t]];for(int j=0;j<8;j++)B[t][j]=B[t][j]*v%7;for(int i=0;i<4;i++)if(i!=t){v=B[i][t];for(int j=0;j<8;j++)B[i][j]=mo(B[i][j]-v*B[t][j]);}}
 auto cf=[&](int x){V c{};for(int i=0;i<4;i++)for(int j=0;j<4;j++)c[i]+=A[x].h[j]*B[j][i+4];for(auto&z:c)z%=7;return c;};
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)cur[i][j]=mo(G[site[piv[i]]][site[piv[j]]]+3*int(i==j)-int(PA[piv[i]]>>piv[j]&1));
 V co[6],tau[6],cb[6];bool is[6]={};for(int i=0;i<4;i++)is[piv[i]]=true;for(int i=0;i<6;i++){co[i]=cf(site[i]);for(int a=0;a<4;a++){int s=G[site[i]][site[piv[a]]]+3*int(i==piv[a])-int(PA[i]>>piv[a]&1);for(int b=0;b<4;b++)s-=co[i][b]*cur[b][a];tau[i][a]=mo(s);}}
 bank.clear();for(auto&v:opt)v.clear();memset(load1,0,sizeof load1);memset(load2,0,sizeof load2);memset(snum,0,sizeof snum);memset(smix,0,sizeof smix);
 for(int u:site){load1[A[u].a]++;load1[A[u].b]++;snum[A[u].a][A[u].b]++;for(U r=sp[u];r;r&=r-1){int k=__builtin_ctz(r);smix[A[u].a][k]++;smix[A[u].b][k]++;}}
 for(int x=0;x<N;x++){if(ty[A[x].w]!=21||!load1[A[x].a]||!load1[A[x].b]||snum[A[x].a][A[x].b]>=Qb[A[x].a][A[x].b])continue;bool ok=true;int oc[6];for(int i=0;i<6;i++){oc[i]=__builtin_popcount(sb[x]&sb[site[i]])+__builtin_popcount(sp[x]&sp[site[i]]);if(oc[i]>2)ok=false;}if(!ok)continue;
  V cv=cf(x),tuc{};for(int a=0;a<4;a++)for(int b=0;b<4;b++)tuc[a]+=cv[b]*cur[b][a];int quad=dot(tuc,cv);
  for(int mate=1;mate<64;mate++){if(__builtin_popcount((unsigned)mate)>globec+1)continue; bool valid=true;for(int j=0;j<6;j++)if(oc[j]+int(mate>>j&1)+__builtin_popcount((unsigned)(mate&PA[j]))>2)valid=false;if(!valid)continue;V d;for(int a=0;a<4;a++)d[a]=mo(G[x][site[piv[a]]]-int(mate>>piv[a]&1));if(mo(G[x][x]+3-2*dot(d,cv)+quad))continue;ok=true;
   for(int i=0;i<6;i++)if(!is[i]&&mo(G[x][site[i]]-int(mate>>i&1)-dot(co[i],d)-dot(tau[i],cv))){ok=false;break;}if(ok){opt[A[x].w].push_back(bank.size());bank.push_back({x,mate,cv,d});alc++;}}
 }
 for(auto w:neg){sort(w.begin(),w.end(),[](int a,int b){return opt[a].size()<opt[b].size();});if(opt[w[0]].empty())continue;classes++;test(w,0,0,0);}
}
int main(int argc,char**argv){FILE*f=fopen("global4-2164.in","r");int m,t;fscanf(f,"%d",&m);for(int i=0;i<24*24+30;i++)fscanf(f,"%d",&t);U W[1000]{};for(int i=0;i<m;i++){fscanf(f,"%d",ty+i);for(int j=0;j<4;j++){fscanf(f,"%d",&t);W[i]|=1u<<t;}}fclose(f);
 f=fopen(argv[1],"r");assert(f);fscanf(f,"%d",&N);A.resize(N);G.resize(N,vector<char>(N));for(int i=0;i<N;i++){fscanf(f,"%d%d%d",&A[i].w,&A[i].a,&A[i].b);for(auto&a:A[i].h)fscanf(f,"%d",&a);sp[i]=W[A[i].w];sb[i]=(1u<<A[i].a)|(1u<<A[i].b);}for(auto&v:G)for(auto&a:v){fscanf(f,"%d",&t);a=t;}for(auto&a:Qb)for(int&v:a)fscanf(f,"%d",&v);fclose(f);
 ifstream fp("pat2164.tbl");string ln;while(getline(fp,ln))if(ln.rfind("P 21 ",0)==0){istringstream s(ln);string z;s>>z>>t;vector<int> w(6);for(int&v:w)s>>v;neg.push_back(w);}assert(neg.size()==37);
 ifstream y(argv[2]);assert(y);int tails=0,shapeCount=0;long long stated=-1;while(getline(y,ln)){if(ln.find(" shapes ")!=string::npos)shapeCount++;if(ln.rfind("rk0=",0)==0){tails++;long long u0,u1,u2,u3,u4;assert(sscanf(ln.c_str(),"rk0=%lld rk1=%lld rk2=%lld rk3=%lld rk4=%lld",&u0,&u1,&u2,&u3,&u4)==5);stated=u0+u1+u2+u3+u4;}if(ln.rfind("ROW ",0)!=0)continue;istringstream s(ln);string z;s>>z;for(int&i:site)s>>i;int rk;s>>rk;globec=0;memset(PA,0,sizeof PA);for(int i=0;i<6;i++){s>>PA[i];globec+=__builtin_popcount((unsigned)PA[i]);}globec/=2;doPlus(rk);}assert(shapeCount==37&&tails==1&&stated==roots);printf("RESULT plus=%lld deficient=%lld possible-sites=%lld candidate-six-groups=%lld complete-labelled=%lld\n",roots,rkMore,alc,classes,true2);}

