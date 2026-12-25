#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
using namespace std;
int b[10],h[4],O[10],r[10],degree0[10],blockHit[4][10],cap[4][4],cntPair[10][10],use[4][4];vector<int> opts[10],per[144];int permuteBits[144][1024];long long nodes[11],total=0,lim;bool dump;
inline int pc(int i){return __builtin_popcount(i);}
void gen(int i,vector<int>&grp){
 ++nodes[i];if(i==10){if(!all_of(degree0,degree0+10,[](int d){return d==4;}))abort();++total;if(dump){for(int k:r)cout<<k<<" ";cout<<"\n";}return;}
 for(int m:opts[i]){
  if(i&&b[i-1]==b[i]&&m<=r[i-1])continue;
  bool ok=true;
  for(int q:grp)if(permuteBits[q][m]<m){ok=false;break;}
  if(!ok)continue;
  for(int k=0;k<i;k++)if(pc(m&r[k])>2-(b[k]==b[i])){ok=false;break;}if(!ok)continue;
  for(int j=0;j<10;j++){
   if(m>>j&1){
    if(degree0[j]==4||blockHit[b[i]][j]>=cap[b[i]][b[j]]){ok=false;break;}
    for(int k=j+1;k<10;k++)if((m>>k&1)&&cntPair[j][k]>=2-(b[k]==b[j])){ok=false;break;}
   }
   if(!ok)break;
   int slots=0,capcol=degree0[j]+((m>>j)&1);
   for(int bb=0;bb<4;bb++){int n=0;for(int k=i+1;k<10;k++)n+=(b[k]==bb);
    slots+=min(n,cap[bb][b[j]]-blockHit[bb][j]-(bb==b[i]&&(m>>j&1)));}
   if(4-capcol>slots){ok=false;break;}
  }
  if(!ok)continue;
  for(int k=0;k<10;k++)if(m>>k&1){++degree0[k];++blockHit[b[i]][k];for(int j=k+1;j<10;j++)if(m>>j&1)++cntPair[k][j];}
  r[i]=m;vector<int>sg;for(int q:grp)if(permuteBits[q][m]==m)sg.push_back(q);
  gen(i+1,sg);
  for(int k=0;k<10;k++)if(m>>k&1){--degree0[k];--blockHit[b[i]][k];for(int j=k+1;j<10;j++)if(m>>j&1)--cntPair[k][j];}
  if(total>=lim)return;
 }
}
int main(int ac,char**av){
 int layout=atoi(av[1]);lim=atoll(av[2]);dump=ac>3;
 // use consecutive enumeration groups A,B,C,D, with first two groups heaviest
 int label[4]={0,layout?2:1,layout?1:2,3};int z=0;
 for(int c=0;c<4;c++){h[label[c]]=c<2?3:2;for(int j=0;j<(c<2?3:2);j++)b[z++]=label[c];}
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)cap[i][j]=1+((i^j)==2);
 for(int i=0;i<10;i++)for(int m=0;m<1024;m++)if(pc(m)==4){
  int cnt[4]{};for(int j=0;j<10;j++)if(m>>j&1)++cnt[b[j]];
  bool ok=true;for(int j=0;j<4;j++)if(cnt[j]>cap[b[i]][j])ok=false;if(ok)opts[i].push_back(m);
 }
 vector<int>p(10);iota(p.begin(),p.end(),0);vector<int>grp;do{
  bool ok=true;for(int k=0;k<10;k++)if(b[k]!=b[p[k]]){ok=false;break;}if(!ok)continue;
  int x=grp.size();grp.push_back(x);for(int m=1;m<1024;m++)permuteBits[x][m]=permuteBits[x][m&(m-1)]|(1<<p[__builtin_ctz(m)]);
 }while(next_permutation(p.begin(),p.end()));
 if(grp.size()!=144)abort();gen(0,grp);
 cerr<<total<<" leaves, ";for(int i=0;i<=10;i++)cerr<<nodes[i]<<" ";cerr<<"\n";
}
