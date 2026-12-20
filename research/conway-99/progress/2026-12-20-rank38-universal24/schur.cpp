#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <map>
#include <set>
#include <vector>
using namespace std;
typedef array<int,8> P;typedef unsigned U;
P compose(P p,P q){P a;for(int i=0;i<8;i++)a[i]=p[q[i]];return a;}
P inverse(P p){P a;for(int i=0;i<8;i++)a[p[i]]=i;return a;}
int code(P a){int z=0;for(int i:a)z=8*z+i;return z;}
struct R{U a,b,c;};
R times(R q,int k){if(k==3||k==5||k==6){q={~q.a,~q.b,~q.c};k=7-k;}
 if(k==2)return {q.c,q.a,q.b};if(k==4)return {q.b,q.c,q.a};assert(k==1);return q;}
R plus7(R x,R y){U a=x.a^y.a,t=x.a&y.a;U bb=x.b^y.b,b=bb^t;t=(x.b&y.b)|(bb&t);U cc=x.c^y.c,c=cc^t;t=(x.c&y.c)|(cc&t);
 U t1=a&t;a^=t;t=b&t1;b^=t1;c^=t;return {a,b,c};}
int get(const R&x,int i){int z=((x.a>>i)&1)+2*((x.b>>i)&1)+4*((x.c>>i)&1);return z==7?0:z;}
int nu(U* A){
 R t[23];for(int i=0;i<23;i++){U b=1u<<i;t[i]={b,A[i]|b,A[i]};} // diag 3, adjacent 6, last row/col omitted
 int k=0,iv[7]={0,1,4,5,2,3,6};
 for(int j=0;j<23&&k<23;j++){int z=k,v=0;for(;z<23;z++)if((v=get(t[z],j)))break;if(z==23)continue;
  swap(t[z],t[k]);R h=times(t[k],iv[v]),mul[7];for(int b=1;b<7;b++)mul[b]=times(h,7-b);
  for(int i=k+1;i<23;i++){int b=get(t[i],j);if(b)t[i]=plus7(t[i],mul[b]);}k++;}
 return 23-k;
}
int nref(U*A){int b[23][23]{};for(int i=0;i<23;i++)for(int j=0;j<23;j++)b[i][j]=(3*(i==j)+6*((A[i]>>j)&1))%7;
 int k=0,iv[7]={0,1,4,5,2,3,6};for(int j=0;j<23;j++){int z=k;while(z<23&&!b[z][j])z++;if(z==23)continue;
 for(int t=j;t<23;t++)swap(b[z][t],b[k][t]);for(int i=k+1;i<23;i++)if(b[i][j]){int f=(7-b[i][j])*iv[b[k][j]]%7;for(int a=j;a<23;a++)b[i][a]=(b[i][a]+f*b[k][a])%7;}k++;}return 23-k;}
bool connected(const U *A,int rem1=-1,int rem2=-1){
 U s=1,last=0;while(last!=s){U x=s^last;last=s;while(x){int i=__builtin_ctz(x);x&=x-1;U y=A[i];
 for(int e:{rem1,rem2})if(e>=0){int a=e>>5,b=e&31;if(i==a)y&=~(1u<<b);if(i==b)y&=~(1u<<a);}s|=y;}}
 return s==0xffffff;}
bool three(const U*A){vector<int>e;for(int i=0;i<24;i++)for(int j=i+1;j<24;j++)if(A[i]>>j&1)e.push_back(32*i+j);assert(e.size()==36);
 for(int i=0;i<36;i++)for(int j=0;j<i;j++)if(!connected(A,e[i],e[j]))return false;return true;}
struct Chart {
 int r=0,c=0,ix[8]{},other[8]{},D[8][7][8]{},B[7][8][7][8]{},um[8][8]{},mp[8][8]{};
 Chart(P p,P q,P t){int top[8][8]{},basis[8][8]{};for(int i=0;i<8;i++)top[i][p[i]]++,top[i][q[i]]++;int inv[7]={0,1,4,5,2,3,6};int col[8],u=0;
  for(int i=0;i<8;i++)for(int j=0;j<8;j++)basis[i][j]=top[i][j];
  for(int j=0;j<8;j++){int z=u;while(z<8&&!basis[z][j])z++;if(z==8)continue;for(int k=0;k<8;k++)swap(basis[z][k],basis[u][k]);int iv=inv[basis[u][j]];
   for(int i=u+1;i<8;i++){int v=(7-basis[i][j])*iv%7;for(int k=j;k<8;k++)basis[i][k]=(basis[i][k]+v*basis[u][k])%7;}ix[u++]=j;}
  r=u;bool seen[8]{};for(int i=0;i<r;i++)seen[ix[i]]=true;for(int i=0;i<8;i++)if(!seen[i])other[c++]=i;
  int M[8][16]{};for(int i=0;i<r;i++){for(int j=0;j<r;j++)M[i][j]=top[ix[i]][ix[j]];M[i][i+r]=1;}
  for(int i=0;i<r;i++){int z=i;while(z<r&&!M[z][i])z++;assert(z<r);for(int j=0;j<2*r;j++)swap(M[z][j],M[i][j]);int f=inv[M[i][i]];for(int j=0;j<2*r;j++)M[i][j]=M[i][j]*f%7;
   for(int k=0;k<r;k++)if(k!=i){int a=(7-M[k][i])%7;for(int j=0;j<2*r;j++)M[k][j]=(M[k][j]+a*M[i][j])%7;}}
  int vv[7][8][8]{},pp[7][8][8]{};for(int i=0;i<7;i++)for(int x=0;x<8;x++){
   vv[i][x][i]+=3;vv[i][x][q[i]]++;vv[i][x][x]++;
   for(int j=0;j<r;j++){int a=0;for(int k=0;k<r;k++)a+=M[j][r+k]*vv[i][x][ix[k]];pp[i][x][j]=a%7;}
   for(int j=0;j<c;j++){int a=vv[i][x][other[j]];for(int k=0;k<r;k++)a-=top[other[j]][ix[k]]*pp[i][x][k];D[j][i][x]=(a%7+7)%7;}}
  for(int i=0;i<7;i++)for(int x=0;x<8;x++)for(int j=0;j<7;j++)for(int y=0;y<8;y++){
    int a=int(t[i]==j)+int(q[i]==j);for(int k=0;k<r;k++)a-=vv[i][x][ix[k]]*pp[j][y][k];B[i][x][j][y]=(a%7+7)%7;}
 }
 int run(P e){int n=c+7,a[20][20]{},k=0,iv[7]={0,1,4,5,2,3,6};for(int i=0;i<c;i++)for(int j=0;j<7;j++)a[i][c+j]=a[c+j][i]=D[i][j][e[j]];
  for(int i=0;i<7;i++)for(int j=0;j<7;j++)a[c+i][c+j]=B[i][e[i]][j][e[j]];
  for(int j=0;j<n;j++){int z=k;while(z<n&&!a[z][j])z++;if(z==n)continue;for(int h=j;h<n;h++)swap(a[k][h],a[z][h]);int f=iv[a[k][j]];
   for(int h=k+1;h<n;h++)if(a[h][j]){int g=f*(7-a[h][j])%7;for(int b=j;b<n;b++)a[h][b]=(a[h][b]+g*a[k][b])%7;}k++;}
  return n-k;
 }
};

int main(int argc,char**argv){int first=argc>1?atoi(argv[1]):0,last=argc>2?atoi(argv[2]):86;P id={0,1,2,3,4,5,6,7},m0,t=id;for(int i=0;i<8;i++)m0[i]=i^1;
 vector<P>perm,match,G;do{perm.push_back(t);if(compose(t,m0)==compose(m0,t))G.push_back(t);if(compose(t,t)==id){bool ok=true;for(int i=0;i<8;i++)if(t[i]==i)ok=false;if(ok)match.push_back(t);}}while(next_permutation(t.begin(),t.end()));
 assert(G.size()==384&&match.size()==105);set<pair<P,P>> cubes;for(auto a:match)for(auto b:match)cubes.insert({a,b});int h=0;long long total[25]{},lab=0;
 while(cubes.size()){auto c=*cubes.begin();P a=c.first,b=c.second;vector<pair<P,P>>stab;
 for(auto g:G){P inv=inverse(g),u=compose(compose(g,a),inv),v=compose(compose(g,b),inv);cubes.erase({u,v});if(u==a&&v==b)stab.push_back({g,inv});}int w=384/stab.size(),hi=h++;if(hi<first||hi>=last)continue;
 U base[24]{};auto edge=[&](int i,int j){base[i]|=1u<<j;base[j]|=1u<<i;};
 for(int i=0;i<8;i++){edge(i,m0[i]);edge(8+i,8+a[i]);edge(16+i,16+b[i]);edge(i,8+i);edge(8+i,16+i);}
 long long cnt[25]{},local=0,disc=0;int counter=0,his=0;map<P,int> gh;int ei3=0;
 Chart sch(m0,a,b);for(const P&pi:perm){
  U A[24];copy(base,base+24,A);for(int i=0;i<8;i++){A[16+i]|=1u<<pi[i];A[pi[i]]|=1u<<(16+i);}bool ok=true;for(int i=0;i<24&&ok;i++)for(int j=0;j<i;j++)if(__builtin_popcount(A[i]&A[j])+int(A[i]>>j&1)+(i/8==j/8)>2){ok=false;break;}if(!ok)continue;if(!connected(A)){disc++;continue;}local++;
  int d=sch.run(pi);if(d>=3||counter++%1009==0){assert(d==nref(A));for(int i=0;i<24;i++)for(int j=0;j<i;j++)assert(__builtin_popcount(A[i]&A[j])+int(A[i]>>j&1)+(i/8==j/8)<=2);}
  cnt[d]++;if(d>=4){P can=pi;for(auto gr:stab)can=min(can,compose(compose(gr.first,pi),gr.second));if(!gh.count(can)){int test=three(A);gh[can]=test?d:-d;if(test){printf("HIGH %d %d %07x %07x %07x\n",hi,d,code(a),code(b),code(can));fflush(stdout);}}if(gh[can]>0)ei3++;}}
 for(int i=0;i<25;i++)total[i]+=w*cnt[i];lab+=w*local;
 printf("BASE %d %d %lld %lld %d %d",hi,w,local,disc,(int)gh.size(),ei3);for(int d=0;d<=8;d++)printf(" %lld",cnt[d]);puts("");fflush(stdout);
 }printf("TOTALBASE %d %d %d %lld",first,last,h,lab);for(int d=0;d<=12;d++)printf(" %lld",total[d]);puts("");}
