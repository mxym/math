#include <array>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <cassert>
#include <cstdlib>
#include <map>
using namespace std;using M=uint64_t;int pc(M a){return __builtin_popcountll(a);}M bt(int x){return 1ULL<<x;}int first(M a){return __builtin_ctzll(a);}
const int K=33;struct Root{int w,neg[K],zz[K][2],map[14][14];M s;};Root b;M A[K],rho[K],XNEG,NP,T[66];int lhs[K][K],need[K],u0[66],v0[66],spos[66],master,source,mflag;long long hist[4][2],cash[4][2];int vpart[66];vector<M> tail[7],opt[66];int cut[6]={};
void ed(int i,int j){assert(i!=j);A[i]|=bt(j);A[j]|=bt(i);}
void ext(){int ix=0;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if(j!=(i^1)&&!b.map[i][j]){u0[ix]=i;v0[ix]=j;T[ix]=bt(i+1)|bt(j+1);spos[ix]=4+pc(T[ix]&NP)-pc(T[ix]&XNEG);vpart[ix]=(i>=2?2:i);ix++;}assert(ix==66);}
bool setup(int mate,int a,int c,const int dd[5],const vector<int>&zz,int e0,int e1){
 fill(A,A+K,0);for(int i=0;i<14;i++){ed(0,i+1);ed(i+1,(i^1)+1);}for(int i=15;i<33;i++){ed(i,1+b.zz[i][0]);ed(i,1+b.zz[i][1]);}ed(15,mate);if(a>=0)ed(a,c);if(e0>=0)ed(e0,e1);for(int i=0;i<(int)zz.size();i++)ed(zz[i],dd[i]);
 for(int i=0;i<K;i++){int val=bool(NP&bt(i))-b.neg[i];assert(pc(A[i]&XNEG)==4+4*val+pc(A[i]&NP));rho[i]=0;need[i]=14-pc(A[i]);if(need[i]<0)return false;for(int j=0;j<K;j++)if(i!=j){int h=2-bool(A[i]&bt(j))-pc(A[i]&A[j]);lhs[i][j]=h;if(h<0)return false;if(!h)rho[i]|=bt(j);}}
 return true;
}
int make(int i){auto&v=opt[i];v.clear();M base=T[i],ban=0;for(M w=base;w;w&=w-1)ban|=rho[first(w)];if(ban&base)return 0;
 for(M t:tail[spos[i]]){if(t&ban)continue;int bn=pc(t&((bt(7)-1)<<15));if((vpart[i]<2&&bn>1)||(vpart[i]==2&&bn>2))continue;
 M x=t|base;bool ok=1;for(M w=t;w;w&=w-1)if(x&rho[first(w)]){ok=0;break;}if(!ok)continue;for(int j=0;j<K;j++)if(pc(A[j]&x)>2-int(x>>j&1)){ok=0;break;}if(ok)v.push_back(x);
 }return v.size();
}
int mode;int process(int id){int vt[66],nt=0;for(int k=0;k<66;k++)if(vpart[k]<2)vt[nt++]=k;for(int k=0;k<66;k++)if(vpart[k]==2)vt[nt++]=k;int n=0;for(int j:vt){if(int s=make(j))n+=s;else return 0;}
 int mx[K][K]={},mn[K][K]={},mxv[K]={},mnv[K]={};
 for(auto& vs:opt){
  M all=(bt(K)-1),any=0,r[K]={};
  for(M x:vs){all&=x;any|=x;for(M a=x;a;a&=a-1)r[first(a)]|=x;}
  for(int k=0;k<K;k++){mxv[k]+=int(any>>k&1);mnv[k]+=int(all>>k&1);for(int l=0;l<k;l++){mx[k][l]+=int(r[k]>>l&1);mn[k][l]+=int((all>>l)&(all>>k)&1);}}
 }
 for(int k=0;k<K;k++)if(mxv[k]<need[k]||mnv[k]>need[k])return 1;
 for(int k=0;k<K;k++)for(int l=0;l<k;l++)if(mx[k][l]<lhs[k][l]||mn[k][l]>lhs[k][l])return 1;
 if(mode==2){
  printf("BOARD %d %d %d %d %d\n",master,id,source,mflag,n);for(int k=0;k<K;k++)printf("%llu%c",(unsigned long long)A[k],k==K-1?'\n':' ');
  for(int i=0;i<66;i++){printf("%lu",opt[i].size());for(auto w:opt[i])printf(" %llu",(unsigned long long)w);putchar('\n');}
 }
 return 2;
}
int main(int argc,char**argv){
 int lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):19200;mode=argc>3?atoi(argv[3]):0;for(int i=0;i<(1<<18);i++)if(pc(i)<=6)tail[pc(i)].push_back(M(i)<<15);
 NP=bt(1)|bt(3);int roots;assert(scanf("%d",&roots)==1&&roots==8);int id=0;for(int e=0;e<8;e++){assert(scanf("%d",&b.w)==1);fill(&b.map[0][0],&b.map[0][0]+196,0);XNEG=0;for(int i=0;i<K;i++){assert(scanf("%d",&b.neg[i])==1);if(b.neg[i])XNEG|=bt(i);}
 for(int i=15;i<K;i++){int a,c;assert(scanf("%d%d",&a,&c)==2);b.zz[i][0]=a;b.zz[i][1]=c;b.map[a][c]=i;}assert(pc(XNEG)==24);ext();master=e;vector<int>Q;for(int i=23;i<33;i++)if(b.zz[i][0]==2)Q.push_back(i);assert(Q.size()==5);
 for(int mate=17;mate<=21;mate++)for(int m=0;m<2;m++){vector<pair<int,int>> MM;for(int a=17;a<=21;a++)for(int c=a+1;c<=21;c++)if(a!=mate&&c!=mate)MM.emplace_back(a,c);if(!m)MM={{-1,-1}};
 for(auto [a,c]:MM){vector<int>zz{15};for(int i=17;i<=21;i++)if(i!=mate&&i!=a&&i!=c)zz.push_back(i);assert(zz.size()==5-2*m);for(int E=0;E<32;E++)if(pc(E)==2*m){vector<int>match,free;for(int i=0;i<5;i++)(E>>i&1?match:free).push_back(Q[i]);do{int t=id++;if(t<lo||t>=hi)continue;mflag=m;source=b.w;hist[0][m]++;cash[0][m]+=b.w;int dd[5];copy(free.begin(),free.end(),dd);if(!setup(mate,a,c,dd,zz, m?match[0]:-1,m?match[1]:-1))continue;hist[1][m]++;cash[1][m]+=b.w;if(mode){int s=process(t);if(s>=1)hist[2][m]++,cash[2][m]+=b.w;if(s>=2)hist[3][m]++,cash[3][m]+=b.w;}
 }while(next_permutation(free.begin(),free.end()));}}
 }}
 assert(id==19200);for(int i=0;i<4;i++)fprintf(stderr,"stage%d %lld %lld; weighted %lld %lld\n",i,hist[i][0],hist[i][1],cash[i][0],cash[i][1]);return 0;
}
