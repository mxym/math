#include <gmpxx.h>
#include <set>
#include <tuple>
#include <array>
#include <vector>
#include <unordered_set>
#include <cstdio>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <cassert>
using U=uint64_t;using namespace std;
struct M {U a,b,c;
 M operator&(M q)const{return {a&q.a,b&q.b,c&q.c};} M operator|(M q)const{return {a|q.a,b|q.b,c|q.c};}
 M operator-(M q)const{return {a&~q.a,b&~q.b,c&~q.c};}
 bool operator==(M q)const{return a==q.a&&b==q.b&&c==q.c;}
 int ct()const{return __builtin_popcountll(a)+__builtin_popcountll(b)+__builtin_popcountll(c);}
 bool em()const{return !(a|b|c);}
 int pop(){if(a){int i=__builtin_ctzll(a);a&=a-1;return i;}if(b){int i=__builtin_ctzll(b);b&=b-1;return 50+i;}int i=__builtin_ctzll(c);c&=c-1;return 100+i;}
 U grp()const{return a|b|c;}
};
using mat=vector<M>;
M B[150],N[150],D[150];int n,dneed,kroot,scarce,ab[6],k0;
const U lm=(1ULL<<50)-1;const M full={lm,lm,lm},zero={0,0,0};
M rd(){unsigned long long a,b,c;int n=scanf("%llu%llu%llu",&a,&b,&c);assert(n==3);return {a,b,c};}
long long pos[12]={},terminal=0,branches=0;int survive=0;vector<M> stars[150];
int R[150][150];unordered_set<int> codes[6];bool local(int i,M V){int k=V.ct();if(k<3)return true;if(k>5)return false;int v[5],h=0,n=0;
 while(!V.em())v[n++]=V.pop();
 for(int a=0;a<k;a++)for(int b=0;b<a;b++){int t=R[v[a]][v[b]];if(R[i][v[a]]!=R[i][v[b]])t=(7-t)%7;h=h*7+t;}return codes[k].count(h);}

const int BAD=600;
int vf(int *lo,int *hi,int occ){
 int a[3],b[3],sm=20;int budget=14*dneed-500;
 for(int j=0;j<3;j++){int off=occ<0?0:(j==occ?5:-2);a[j]=lo[j]+off;b[j]=hi[j]+off;}
 if(a[0]+a[1]+a[2]>sm || b[0]+b[1]+b[2]<sm)return BAD;
 int z0=0,z1=0;bool easy=1;for(int j=0;j<3;j++){if(a[j]>7||b[j]<6)easy=0;z0+=min(7,b[j]);z1+=max(6,a[j]);} if(easy&&z0>=sm&&z1<=sm)return 0;
 int best=BAD;
 // every coordinate of a qualifying triple lies between 0 and 13 at budget <=60
 for(int s=max(a[0],0);s<=min(b[0],13);s++){
 int l=max(a[1],20-s-b[2]),h=min(b[1],20-s-a[2]);if(l>h)continue;int t=min(h,max(l,(20-s)/2)),u=20-s-t;best=min(best,s*s+t*t+u*u-134);
 }
 return best;
}
bool prune(M S,M &P){
 U u=S.grp();if(__builtin_popcountll(u)!=S.ct())return false;
 M ex={u,u,u};P=P-(ex-S);
 M ss=S;
 while(!ss.em()){
  int a=ss.pop();M Z=N[a]&S;int k=Z.ct();if(k>kroot||!local(a,Z))return false;
 if(scarce && k>=3){int nc=0;M zz=Z;while(!zz.em()){int ii=zz.pop();if((N[ii]&S).ct()>=2){if(++nc>2)return false;}}}
  if(k==kroot)P=P-(N[a]-S);
  M lz=Z;while(!lz.em()){int l=lz.pop();M rz=lz;while(!rz.em()){int r=rz.pop();M other=(N[l]&N[r])-B[a];if(!(other&S).em())return false;P=P-other;}}

  while(!Z.em()){int b=Z.pop();if(b<a)continue;M f=N[a]&N[b];if(!(f&S).em())return false;P=P-f;}
 }
 
 if(__builtin_popcountll(P.grp())<n) return false;
 if(dneed<42 && S.ct()>=7){
 int g=0,cost[50][4],cmin[50],budget=14*dneed-500;M Q=P-S;int m=S.ct();
 for(int d=0;d<50;d++){
 int lo[3],hi[3];for(int j=0;j<3;j++){int a=50*j+d,l=(N[a]&S).ct();
 lo[j]=max(l, n-__builtin_popcountll((Q-N[a]).grp())-(m-l));
 hi[j]=l+min(n-m,__builtin_popcountll((N[a]&Q).grp()));}
 int mn=BAD;for(int occ=-1;occ<3;occ++){
 bool req=(S.grp()>>d)&1;int v=BAD;if((occ==-1&&!req)||(occ>=0&&!((P&B[occ*50+d]).em())&&(!req||!((S&B[occ*50+d]).em()))))v=vf(lo,hi,occ); cost[d][occ+1]=v;mn=min(mn,v);}
 g+=mn;cmin[d]=mn;if(g>budget)return false;
 }
 for(int d=0;d<50;d++)for(int j=0;j<3;j++)if(cost[d][j+1]+g-cmin[d]>budget)P=P-B[50*j+d];
 }
 return __builtin_popcountll(P.grp())>=n;

}
long long neggram=0,ngood=0;
bool realvis(M S){int ids[50],k=0;while(!S.em())ids[k++]=S.pop();const int phi[7]={0,1,2,-4,4,-2,-1};
 using cpp_int=mpz_class;cpp_int a[40][40],den=1;
 for(int i=0;i<k;i++)for(int j=0;j<=i;j++)a[i][j]= i==j?14:phi[R[ids[i]][ids[j]]];
 for(int i=0;i<k;i++){cpp_int v=a[i][i];if(v<0){neggram++;return false;}if(v==0){for(int j=i+1;j<k;j++)if(a[j][i]!=0){neggram++;return false;}continue;}
 for(int j=i+1;j<k;j++)for(int h=i+1;h<=j;h++){cpp_int z=a[j][h]*v-a[j][i]*a[h][i];assert(z%den==0);a[j][h]=z/den;}den=v;}
 ngood++;return true;}
set<tuple<U,U,U>> seen; long long visits=0;
bool search(M S,M P){
 branches++;if(!prune(S,P))return false;
 M Q=P-S;int m=S.ct(),miss=n-m;if(m>n)return false;
 if(!miss){M t=S;int twice=0;while(!t.em())twice+=(N[t.pop()]&S).ct();if(dneed<42?twice!=dneed:twice<dneed)return false;visits++;if(!seen.insert({S.a,S.b,S.c}).second)return false;if(!realvis(S))return false;printf("SURVIVE %llu %llu %llu\n",(unsigned long long)S.a,(unsigned long long)S.b,(unsigned long long)S.c);return false;}
 if(__builtin_popcountll(P.grp())==n){U singles=P.grp()&~((P.a&P.b)|(P.a&P.c)|(P.b&P.c));M must=M{singles,singles,singles}&Q;if(!must.em())return search(S|must,P);}
 int dmax=0,arr[6]{};M t=S;while(!t.em())dmax+=min(5,__builtin_popcountll((N[t.pop()]&P).grp()));
 U u=Q.grp();int best=-1,score=-1;
 while(u){int i=__builtin_ctzll(u),md=0;u&=u-1;for(int k=0;k<3;k++){int j=k*50+i;if((Q&B[j]).em())continue;int a=(N[j]&S).ct();int b=__builtin_popcountll((N[j]&P).grp());md=max(md,min(5,b));int s=3*a+b;if(s>score){score=s;best=j;}}arr[md]++;}
 for(int k=5;k>=0;k--){int d=min(miss,arr[k]);dmax+=d*k;miss-=d;}
 if(dmax<dneed)return false;
 assert(best>=0);return search(S|B[best],P)||search(S,P-B[best]);
}
void grow(vector<int> left,M S,M P,int h){
 pos[h]++;if(left.empty()){terminal++;if(search(S,P)){survive++;}return;}
 int best=-1;mat options;
 for(int i:left){mat opts;M fixed=N[i]&S;for(M v:stars[i])if((v&P)==v&&(v&fixed)==fixed)opts.push_back(v);
 if(opts.empty())return;if(best<0||opts.size()<options.size()){best=i;options.swap(opts);}}
 left.erase(find(left.begin(),left.end(),best));
 for(M v:options){M p=P-(N[best]-v);M s=S|v;if(prune(s,p))grow(left,s,p,h+1);}
}
int main(int ac,char**av){
 n=atoi(av[1]);int rlo=atoi(av[2]),rhi=atoi(av[3]),mdepth=atoi(av[4]);dneed=atoi(av[5]);int bidx=atoi(av[6]);kroot=atoi(av[7]);scarce=0; // k=4 or 5
 for(int j=0;j<150;j++){U u=1ULL<<(j%50);B[j]={j<50?u:0,j>=50&&j<100?u:0,j>=100?u:0};D[j]={u,u,u};N[j]=rd();}
 for(int i=0;i<150;i++)for(int j=0;j<150;j++)scanf("%d",&R[i][j]); for(int d=3;d<=5;d++){int m;scanf("%d",&m);while(m--){int x;scanf("%d",&x);codes[d].insert(x);}}
 int cases;scanf("%d",&cases);for(int j=0;j<150;j++){int k;scanf("%d",&k);while(k--){M w=rd();if(w.ct()<=kroot)stars[j].push_back(w);}}
 for(int i=0;i<cases;i++){int k;scanf("%d",&k);M f=B[0],P=full;vector<int> arms;for(int j=0;j<k;j++){int a;scanf("%d",&a);arms.push_back(a);f=f|B[a];}
 if(i<rlo||i>=rhi||k!=bidx)continue;
 P=P-(N[0]-f);if(!prune(f,P))continue;for(int t=0;t<1<<k;t++)if(__builtin_popcount(t)==mdepth){vector<int> left;for(int j=0;j<k;j++)if(t>>j&1)left.push_back(arms[j]);grow(left,f,P,0);}
 printf("case %d %d %lld %lld %lld %lld %lld %lld %lld %d\n",i,k,pos[0],pos[1],pos[2],pos[3],pos[4],terminal,branches,survive);printf("Gram %lld %lld %lld\n",neggram,ngood,visits);fflush(stdout);
 }
}
