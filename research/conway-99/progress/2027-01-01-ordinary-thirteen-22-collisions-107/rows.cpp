#include <cstring>
#include <unordered_set>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;

const int K=7, FULL=124; // colors: 0 inactive, 1 private, 2..6=positive load 1..5
struct T{int id,e,g,a,b,c,h[K];};T ts[900],x[13];int cnts[K],D[13][13],need[13][128],id[13],nt;long long tot,pr,vis;
int bits(int v){return __builtin_popcount(v);}
bool keep(int &c,int p,bool &chg){int d=c&p;if(d!=c){chg=true;c=d;}return d!=0;}
bool init(){for(int i=0;i<13;i++)for(int S=0;S<128;S++){int w=0;for(int a=0;a<K;a++)if((S>>a)&1)w+=x[i].h[a];need[i][S]=w;}
 for(int i=0;i<13;i++)for(int j=i+1;j<13;j++){int f=3;auto&a=x[i];auto&b=x[j];for(int n=1;n<=5;n++)if(a.h[n+1]&&b.h[n+1]){
 int xi=max({0,2*n+1-a.c,n-(a.a-a.b)}),xj=max({0,2*n+1-b.c,n-(b.a-b.b)});if(xi+xj<=n&&xi<=a.b&&xj<=b.b)f|=1<<(n+1);}
  for(int z=0;z<K;z++)if(!a.h[z]||!b.h[z])f&=~(1<<z);
  D[j][i]=D[i][j]=f;if(!f)return false;}return true;}
bool prop(){bool ch=true;while(ch){ch=false;for(int i=0;i<13;i++){
 int hist[128]={};for(int j=0;j<13;j++)if(j!=i)hist[D[i][j]]++;
 for(int sh=1;sh<128;sh<<=1)for(int s=0;s<128;s++)if(s&sh)hist[s]+=hist[s^sh];
 for(int s=1;s<127;s++)if(hist[s]){if(hist[s]>need[i][s])return false;if(hist[s]<need[i][s])continue;
  for(int j=0;j<13;j++)if(j!=i&&(D[i][j]&~s)&&(D[i][j]&s)){if(!keep(D[i][j],~s,ch))return false; D[j][i]=D[i][j];}
 }}
 // lambda full needs lambda or more common H neighbors, 2lambda distinct others possible private (each such must be private to exactly one root), and one K4-e certificate for a private edge.
 for(int i=0;i<13;i++)for(int j=i+1;j<13;j++)if(D[i][j]&126){int both=0,ui=0,uj=0,u[13],t=0;for(int k=0;k<13;k++)if(k!=i&&k!=j){bool a=D[i][k]&FULL,b=D[j][k]&FULL;if(a&&b){u[t++]=k;both++;}ui+=(bool)(D[i][k]&2)&&b;uj+=(bool)(D[j][k]&2)&&a;}
  int mask=D[i][j];if(mask&2){bool ok=false;for(int a=0;a<t;a++)for(int b=0;b<a;b++)if(D[u[a]][u[b]]&FULL)ok=true;if(!ok)mask&=~2;}
  for(int n=1;n<=5;n++)if(mask>>(n+1)&1){int xi=max({0,2*n+1-x[i].c,n-x[i].a+x[i].b}),xj=max({0,2*n+1-x[j].c,n-x[j].a+x[j].b});if(both<n||xi>ui||xj>uj||both+min(n,ui+uj)<2*n)mask&=~(1<<(n+1));}if(!keep(D[i][j],mask,ch))return false;D[j][i]=D[i][j];}}
 return true;}

unsigned long long globalnodes=0, globalleaves=0, exhausted=0;int cap;long long nodes;int memo[128][128],solution[13];

bool rigid(int j){return x[j].c==4&&x[j].a==6&&x[j].b==6;}
bool leftmatching(int u,int* e,int *mr,int &seen){for(int q=e[u]&~seen;q;q&=q-1){int v=__builtin_ctz(q);if(seen>>v&1)continue;seen|=1<<v;if(mr[v]==-1||leftmatching(mr[v],e,mr,seen)){mr[v]=u;return true;}}return false;}
bool localL(int t,int N,const unsigned*fp){int rr=0;for(int v=N;v;v&=v-1)rr+=rigid(__builtin_ctz(v));if(3*rr-min(rr*(rr-1)/2,3*rr/2)>x[t].a-x[t].b)return false;
 if(!rigid(t))return true;int to[6],s=0,mr[13];fill(mr,mr+13,-1);int piv=(8191^N)^(1<<t);
 for(int j=0;j<13;j++)if(!(D[t][j]&2))piv&=~(1<<j);
 for(int v=N;v;v&=v-1){int i=__builtin_ctz(v);for(int w=v&(v-1);w;w&=w-1){int j=__builtin_ctz(w);int m=fp[i]&fp[j]&piv;if(!m)return false;to[s++]=m;}}
 for(int k=0;k<s;k++){int vis=0;if(!leftmatching(k,to,mr,vis))return false;}return true;}

// At a prospective full neighborhood of t count, on the far ends
// of these full pairs, the incidences when the far end is private.
int lo[900][4],hi[900][4],L[13][13],U[13][13];
void prep(int i){
 auto &p=ts[i];
 for(int n=2;n<=3;n++){
   lo[i][n]=max({0,2*n+1-p.c,n-p.a+p.b});
   hi[i][n]=min(n,p.b);
 }
 int a=p.h[3]*lo[i][2]+p.h[4]*lo[i][3];
 int b=p.h[3]*hi[i][2]+p.h[4]*hi[i][3];
 for(int n=2;n<=3;n++){
   lo[i][n]=max(lo[i][n],2*p.b-(b-hi[i][n]));
   hi[i][n]=min(hi[i][n],2*p.b-(a-max({0,2*n+1-p.c,n-p.a+p.b})));
 }
}
bool facing(int t,int N,const unsigned*F){
 int sl=0,su=0;
 for(int y=N;y;y&=y-1){
    int i=__builtin_ctz(y);
    sl+=L[t][i];su+=U[t][i];
 }
 int R=2*(x[t].a-x[t].b);
 return sl<=R&&R<=su;
}
bool minmax(){
  for(int t=0;t<13;t++)for(int i=0;i<13;i++)if(i!=t){
    int l=4,u=-1;
    for(int n=2;n<=3;n++)if(D[t][i]>>(n+1)&1){
       int a=lo[id[i]][n],b=min(hi[id[i]][n],n-lo[id[t]][n]);
       if(a<=b)l=min(l,a),u=max(u,b);
    }
    if(u<0&&!(D[t][i]&3))return false;
    L[t][i]=l;U[t][i]=u;
  }
  return true;
}
bool row(int t,bool &chg){int yes=0,maybe=0;for(int j=0;j<13;j++)if(j!=t){int z=D[t][j];if(z&FULL){if(z&3)maybe|=1<<j;else yes|=1<<j;}}
 int c=x[t].c, need=c-bits(yes);if(need<0||need>bits(maybe))return false;
 int common=8191,un=0,possibleH[13]={},possibleN[13]={},sol=0;
 unsigned Fpot[13]={},Npot[13]={};for(int i=0;i<13;i++)for(int j=0;j<13;j++)if(i!=j){if(D[i][j]&FULL)Fpot[i]|=1<<j;if(D[i][j]&2)Npot[i]|=1<<j;}
 for(int z=maybe;;z=(z-1)&maybe){if(bits(z)==need){int N=z|yes;if(N&&facing(t,N,Fpot)){int X=0,Y=0;for(int v=N;v;v&=v-1){int j=__builtin_ctz(v);X+=bits(N&Fpot[j]);Y+=bits(N&Npot[j]);}
   if(X>=2*(2*x[t].a-x[t].b)&&Y>=2*(x[t].a-x[t].b)){// no row can use a neighbor at load n if it has fewer than n other potential H-neighbors inside this row
    bool ok=true;for(int v=N;v;v&=v-1){int j=__builtin_ctz(v);int d=bits(N&Fpot[j]);if(!(D[t][j]&FULL&((1<<(d+2))-1))){ok=false;break;}}
    if(ok&&localL(t,N,Fpot)){sol++;common&=N;un|=N;for(int i=0;i<13;i++){if(!(N>>i&1)){possibleH[i]|=8191;possibleN[i]|=8191;continue;}int outside=8191^N;possibleH[i]|=outside|((Y==2*(x[t].a-x[t].b))?(N&~Npot[i]):N);possibleN[i]|=outside|((X==2*(2*x[t].a-x[t].b))?(N&~Fpot[i]):N);}}
   }}}
  if(!z)break;}
 if(!sol)return false;for(int i=0;i<13;i++)if(i!=t){if(!(un>>i&1)){if(!keep(D[t][i],3,chg))return false;}else if(common>>i&1){if(!keep(D[t][i],FULL,chg))return false;}D[i][t]=D[t][i];
  for(int j=i+1;j<13;j++)if(j!=t){int p=((possibleH[i]>>j&1)?FULL:0)|((possibleN[i]>>j&1)?3:0);if(!keep(D[i][j],p,chg))return false;D[j][i]=D[i][j];}}
 return true;}
int leave(int *out){for(int i=0;i<13;i++){out[i]=0;for(int j=0;j<13;j++)if(i!=j&&(D[i][j]&FULL))out[i]|=1<<j;}return 1;}
int search(int done=0){++nodes;if(!prop())return 0;bool ch=true;while(ch){ch=false;if(!minmax())return 0;for(int t=0;t<13;t++)if(!row(t,ch))return 0;if(ch&&!prop())return 0;}
 int rep[13],pclass[13];for(int i=0;i<13;i++){rep[i]=i;pclass[i]=0;for(int j=0;j<i;j++)if(x[i].id==x[j].id&&!(done>>i&1)&&!(done>>j&1)){bool ok=true;for(int v=done;v;v&=v-1){int k=__builtin_ctz(v);if((bool)(D[i][k]&FULL)!=(bool)(D[j][k]&FULL)){ok=false;break;}}if(ok){rep[i]=rep[j];break;}}}
 int t=-1;vector<int>choices;
 for(int i=0;i<13;i++)if(i==rep[i]&&!(done>>i&1)){int yes=0,mix=0;for(int j=0;j<13;j++)if(j!=i&&(D[i][j]&FULL)){if(D[i][j]&3)mix|=1<<j;else yes|=1<<j;}if(!mix)continue;
  vector<int>local;unordered_set<unsigned long long>is;for(int q=mix;;q=(q-1)&mix){int N=q|yes;if(bits(N)==x[i].c){unsigned long long key=0;for(int t=N;t;t&=t-1)key+=1ull<<(4*rep[__builtin_ctz(t)]);if(is.insert(key).second)local.push_back(N);}if(!q)break;}
  if(local.empty())return 0;if(t<0||local.size()<choices.size()||(local.size()==choices.size()&&rigid(i)&&!rigid(t))){t=i;choices.swap(local);}}
 if(t<0){globalleaves++;return leave(solution);}int save[13][13];memcpy(save,D,sizeof(D));for(int N:choices){for(int j=0;j<13;j++)if(j!=t){D[t][j]&=(N>>j&1)?FULL:3;D[j][t]=D[t][j];}int h=search(done|(1<<t));memcpy(D,save,sizeof(D));if(h)return h;}return 0;}
int main(int n,char**v){assert(n==2);FILE*f=fopen(v[1],"r");assert(f);cap=0;int ii,e,g,a,b,c,n1,n2,n4,n5;while(fscanf(f,"%d%d%d%d%d%d%d%d%d%d",&ii,&e,&g,&a,&b,&c,&n1,&n2,&n4,&n5)==10){assert(ii==nt&&ii<900&&!n1&&!n4&&!n5);ts[ii]={ii,e,g,a,b,c,{e+g,b,n1,n2,c-n1-n2-n4-n5,n4,n5}};prep(ii);nt++;}while(cin>>id[0]){for(int i=1;i<13;i++){cin>>id[i];assert(cin);}for(int i=0;i<13;i++)x[i]=ts[id[i]];tot++;nodes=0;bool ok=init()&&prop();vis+=ok;int sol=ok?search():0;globalnodes+=nodes;if(sol){pr++;exhausted+=sol<0;cout<<(sol>0?"H ":"U ");for(int i:id)cout<<i<<" ";if(sol>0){cout<<" | ";for(int v:solution)cout<<v<<' ';}cout<<'\n';}}cerr<<tot<<" "<<vis<<" "<<globalnodes<<" "<<globalleaves<<" "<<pr<<"\n";return 0;}


