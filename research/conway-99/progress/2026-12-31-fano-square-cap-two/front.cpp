#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <array>
#include <cstdio>
#include <vector>
using U=uint64_t;
struct Pair{U g[34];};
Pair H[34],B[5184],C[5184];U orig[34];
bool bad(const U*g){for(int i=0;i<34;i++)for(int j=0;j<i;j++)if(__builtin_popcountll(g[i]&g[j])+int((g[i]>>j)&1)>2)return true;return false;}
void ed(Pair&p,int i,int j){p.g[i]|=1ull<<j;p.g[j]|=1ull<<i;}
void read(Pair&p,int*pm,int i,int j,int k){
 int x=4+10*i,y=4+10*j;for(int h=0;h<2;h++)for(int a=0;a<k;a++)ed(p,x+h*5+a,y+h*5+pm[k*h+a]);
 if(k==5){ed(p,x+4,y+9);ed(p,x+9,y+4);}
}
int main(int argc,char**argv){
 for(auto&u:orig){unsigned long long v;scanf("%llu",&v);u=v;}int n,m,v[10];scanf("%d",&n);for(int t=0;t<n;t++){for(int k=0;k<8;k++)scanf("%d",v+k);read(H[t],v,0,1,4);}
 scanf("%d",&m);for(int t=0;t<m;t++){for(int k=0;k<10;k++)scanf("%d",v+k);read(B[t],v,0,2,5);read(C[t],v,1,2,5);}
 static int mp[32][5184],wt[34];std::vector<std::array<int,3>> fix[34];
 FILE*kk=fopen("maps","r");if(!kk)abort();for(auto &r:mp)for(auto&v:r)if(fscanf(kk,"%d",&v)!=1)abort();
 for(int h=0;h<34;h++){int n;fscanf(kk,"%d%d",&wt[h],&n);for(int i=0;i<n;i++){std::array<int,3>x;fscanf(kk,"%d%d%d",&x[0],&x[1],&x[2]);fix[h].push_back(x);}}fclose(kk);
 long long tot=0,raw=0,rr=0;
 int l=argc>1?atoi(argv[1]):0,r=argc>2?atoi(argv[2]):n;
 for(int h=l;h<r;h++){
  U cur[34],g[34],h0[34];for(int j=0;j<34;j++)h0[j]=orig[j]|H[h].g[j];
  int bs[5184],cs[5184],bn=0,cn=0;
  for(int i=0;i<m;i++){
   for(int j=0;j<34;j++)cur[j]=h0[j]|B[i].g[j];if(!bad(cur))bs[bn++]=i;
   for(int j=0;j<34;j++)cur[j]=h0[j]|C[i].g[j];if(!bad(cur))cs[cn++]=i;
  }
  long long count=0;for(int bb=0;bb<bn;bb++){
   int i=bs[bb];for(int j=0;j<34;j++)cur[j]=h0[j]|B[i].g[j];
   for(int q=0;q<cn;q++){int k=cs[q];for(int j=0;j<34;j++)g[j]=cur[j]|C[k].g[j];if(bad(g))continue;
     count++;bool minimal=true;
   for(const auto &x:fix[h]){int y=mp[x[0]][i],z=mp[x[1]][k];if(x[2]){int a=y;y=z;z=a;}if(y<i||(y==i&&z<k)){minimal=false;break;}}
   if(minimal){rr++;printf("%d %d %d\n",h,i,k);}
   }}
  tot+=count;raw+=wt[h]*count;fflush(stdout);
 }
 fprintf(stderr,"mixed roots: %lld pair-fixed, %lld labeled, %lld orbits\n",tot,raw,rr);
 if(tot!=3074368||raw!=29992960||rr!=235448)return 3;
}
