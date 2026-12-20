#include <bits/stdc++.h>
using namespace std;using U=unsigned long long;using V=array<U,3>;const int N=24;
int n,Q[N][N],quota[30];array<int,5> row[1000];vector<array<int,30>> B[N];int t,m,sz,lim=200001,emit=0,sel[10],ids[200],cnt[N],lo[N],hi[N],used[N][N],pc,mn[N][N];unsigned pos[200];V many[N],mult[N][N],banrow[200],all;long long pt,nodes;
void avoid(V&v,const V&w){for(int k=0;k<3;k++)v[k]&=~w[k];}
V join(V v,const V&w){for(int k=0;k<3;k++)v[k]&=w[k];return v;}
int norm(V v){return __builtin_popcountll(v[0])+__builtin_popcountll(v[1])+__builtin_popcountll(v[2]);}
bool go(V v,int dep){nodes++;if(dep==sz){for(int a=0;a<N;a++){bool has=false;for(auto&b:B[a])has|=b[t]==cnt[a];if(!has)return false;for(int k=0;k<a;k++)if(used[a][k]<mn[a][k])return false;}
 if(emit){printf("P %d",t);for(int i=0;i<sz;i++)printf(" %d",ids[sel[i]]);puts("");}return ++pt>=lim;}
 int need=sz-dep,sl=norm(v)-need;if(sl<0)return false;V ops=v;
 auto check=[&](int k,V r){if(k<=0)return true;auto a=join(v,r);int a1=norm(a)-k;if(a1<0)return false;if(a1<sl||(a1==sl&&k==1)){sl=a1;ops=a;need=k;}return true;};
 for(int i=0;i<N;i++){if(!check(lo[i]-cnt[i],many[i]))return false;for(int j=0;j<i;j++)if(mn[i][j]-used[i][j]>0&&!check(mn[i][j]-used[i][j],mult[i][j]))return false;}
 int free=norm(ops);for(int j=0;j<3;j++){while(ops[j]){if(free--<need)return false;U f=ops[j]&-ops[j];int k=64*j+__builtin_ctzll(f);ops[j]^=f;v[j]&=~f;V a=v;avoid(a,banrow[k]);for(int u=1;u<=4;u++){int x=row[ids[k]][u];if(++cnt[x]==hi[x])avoid(a,many[x]);for(int l=1;l<u;l++){int y=row[ids[k]][l];if(++used[x][y]==Q[x][y])avoid(a,mult[x][y]);}}sel[dep]=k;bool stop=go(a,dep+1);
 for(int u=1;u<=4;u++){int x=row[ids[k]][u];cnt[x]--;for(int l=1;l<u;l++){int y=row[ids[k]][l];used[x][y]--;}}if(stop)return true;}}return false;}
void calc(){m=pt=nodes=0;sz=quota[t];if(!sz)return;memset(many,0,sizeof many);memset(mult,0,sizeof mult);memset(banrow,0,sizeof banrow);memset(mn,0,sizeof mn);all.fill(0);
 for(int i=0;i<N;i++){lo[i]=11;hi[i]=-1;for(auto &p:B[i]){lo[i]=min(lo[i],p[t]);hi[i]=max(hi[i],p[t]);}for(int j=0;j<i;j++)mn[i][j]=Q[i][j];}
 for(int j=0;j<n;j++){auto&r=row[j];if(r[0]!=t){for(int a=1;a<=4;a++)for(int b=1;b<a;b++)mn[r[a]][r[b]]=0;continue;}int k=m++;ids[k]=j;pos[k]=0;for(int a=1;a<=4;a++){int x=r[a];pos[k]|=1u<<x;many[x][k/64]|=1ULL<<(k%64);for(int b=1;b<a;b++)mult[x][r[b]][k/64]|=1ULL<<(k%64);}all[k/64]|=1ULL<<(k%64);assert(m<192);}
 for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(__builtin_popcount(pos[i]&pos[j])>=3)banrow[i][j/64]|=1ULL<<(j%64);
 for(int i=0;i<N;i++)if(!hi[i])avoid(all,many[i]);
 bool cut=go(all,0);printf("COUNT %d %d %lld %lld %d\n",t,sz,nodes,pt,cut);fflush(stdout);}
int main(int argc,char**argv){assert(scanf("%d",&n)==1);for(auto &r:Q)for(int &x:r)assert(scanf("%d",&x)==1);for(int &v:quota)assert(scanf("%d",&v)==1);for(int j=0;j<n;j++)for(auto&v:row[j])assert(scanf("%d",&v)==1);
 for(auto&b:B){int z;assert(scanf("%d",&z)==1);while(z--){array<int,30> p{};for(int k=0;k<10;k++){int x;assert(scanf("%d",&x)==1);p[x]++;}b.push_back(p);}}
 if(argc>1)lim=atoi(argv[1]);if(argc>2)emit=atoi(argv[2]);if(argc>3){for(int i=3;i<argc;i++){t=atoi(argv[i]);calc();}}else for(t=0;t<30;t++)calc();}
