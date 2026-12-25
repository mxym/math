#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <vector>
#include <map>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}int ft(U x){return __builtin_ctzll(x);}
int cid(int a,int b){return ((a%3+3)%3)*3+(b%3+3)%3;}int plusk(int a,int b,int k){return cid(a/3+k*(b/3),a%3+k*(b%3));}int dvec[4]={1,3,4,5},dv[9][9];
struct S{int r,d,mask;};
struct F{int x[9],inv[9],dr[4];};vector<F>M;vector<S>O;int I,st[4];vector<int>allowed[10][10];int ch[4][4];int gp[4][4][9],Rv[10][9];
int bit(int a){return 1<<a;}int row(int v,int d){int x=v/3,y=v%3;return (d==0?x:d==1?y:d==2?(x-y+3)%3:(x+y)%3);}
void init(){
 for(int i=0;i<9;i++)for(int j=0;j<9;j++){dv[i][j]=4;if(i!=j)for(int d=0;d<4;d++)if(row(i,d)==row(j,d))dv[i][j]=d;}
 for(int a=1;a<9;a++)for(int b=1;b<9;b++)if(dv[0][a]!=dv[0][b])for(int c=0;c<9;c++){
  F f;for(int x=0;x<9;x++){f.x[x]=plusk(plusk(c,a,x/3),b,x%3);f.inv[f.x[x]]=x;}for(int d=0;d<4;d++)f.dr[d]=dv[c][f.x[dvec[d]]];
  if(a==3&&b==1&&!c)I=M.size();M.push_back(f);
 }
 for(int a=0;a<4;a++)for(int b=0;b<4;b++)if(a!=b&&(a==0?b==1:!(a==1&&b==0)))O.push_back({a,b,bit(a)|bit(b)});
 assert(O.size()==9&&M.size()==432);
 for(int i=0;i<9;i++)for(int j=0;j<9;j++)for(int m=0;m<432;m++){
  auto a=O[i],b=O[j];auto &p=M[m];
  if(p.dr[a.r]==b.r)continue;
  if(p.dr[a.r]==b.d&&p.dr[a.d]==b.r)continue;
  allowed[i][j].push_back(m);
 }
}
bool roi(int i,int j,int x,int y){return O[st[i]].mask & bit(dv[x][y]);}
void setf(int i,int j,int m){ch[i][j]=m;for(int x=0;x<9;x++){gp[i][j][x]=M[m].x[x];gp[j][i][x]=M[m].inv[x];}}
U A[36];int col[36],need[36][36];
int negsig(int u,int v,int k){int z=0;for(int t=0;t<k;t++){int a=u%3,b=v%3;u/=3;v/=3;z=z*3+(6-a-b)%3;}return z;}
bool check(int k,bool spread){
 for(int i=0;i<k;i++)for(int x=0;x<9;x++){U a=0;int z=0;for(int y=0;y<9;y++)if(roi(i,i,x,y))a|=1ull<<(9*i+y);for(int j=0;j<k;j++){int pos=gp[i][j][x];if(i!=j)a|=1ull<<(9*j+pos);z=z*3+row(pos,O[st[j]].r);}A[9*i+x]=a;col[9*i+x]=z;}
 for(int i=0;i<9*k;i++)for(int j=0;j<i/9*9;j++){int e=A[i]>>j&1;U c=A[i]&A[j];int n=pc(c);int w=2-e-n;if(w<0)return 0;need[i][j]=need[j][i]=w;
  if(e&&n){int s=ft(c),aligned=0;for(int h=0;h<k;h++){int a=i/9,b=j/9,c=s/9;int l0=row(gp[a][h][i%9],O[st[h]].r),l1=row(gp[b][h][j%9],O[st[h]].r),l2=row(gp[c][h][s%9],O[st[h]].r);if((l0+l1+l2)%3)return 0;}}
 }
 return true;
}

vector<int> good[9][9];int canon[432];
bool inside(int i,int j){return (A[i]>>j)&1;}
int maxd[4][36],sig[9][9][9][9];int rule[81][81];
bool actual(U* stats,int mode){
 int rem[36][36]={},feas[36][36]={};bool T[4][9][81]={};int fl[36][81]={};int triang=0;
 for(int a=0;a<9;a++)for(int b=0;b<9;b++)if(need[a][9+b])for(int c=0;c<9;c++)if(need[a][18+c]&&need[9+b][18+c])for(int d=0;d<9;d++){
  int u[4]={a,b+9,c+18,d+27};if(!need[a][u[3]]||!need[9+b][u[3]]||!need[18+c][u[3]])continue;
  U P=0;for(int x:u)P|=1ull<<x;bool ok=1;
  for(int i=0;i<36;i++)if(pc(A[i]&P)>2-int(P>>i&1)){ok=0;break;}
  if(!ok)continue;
  int z=sig[a][b][c][d];
  // Actual triangles whose two known points are adjacent in U and whose third site would be this tuple.
  for(int i=0;i<4&&ok;i++)for(int j=0;j<i;j++)if(inside(u[i],u[j])&&rule[col[u[i]]][col[u[j]]]!=z){ok=0;break;}
  if(!ok)continue;
  for(int i=0;i<4;i++){T[i][u[i]%9][z]=true;fl[u[i]][z]++;for(int j=0;j<i;j++)feas[u[j]][u[i]]++;}
 }
 for(int i=0;i<36;i++)for(int j=0;j<i/9*9;j++)if(need[j][i]&&!feas[j][i])return 0;
 stats[1]++;
 for(int i=0;i<36;i++){
  int n[81]={};for(U m=A[i];m;m&=m-1)n[col[ft(m)]]++;
  int deficit=0;for(int z=0;z<81;z++){int w=rule[col[i]][z];if(n[z]>n[w]){if(!fl[i][w])return false;deficit+=n[z]-n[w];}}
  if(deficit>7)return false;
 }
 stats[2]++;return true;
}
int main(int ac,char**av){init();st[0]=0;for(int i=0;i<4;i++){setf(i,i,I);if(i)setf(0,i,I);}
 for(int i=0;i<81;i++)for(int j=0;j<81;j++){int u=i,v=j,z=0,k=1;for(int q=0;q<4;q++){z+=((6-u%3-v%3)%3)*k;k*=3;u/=3;v/=3;}rule[i][j]=z;}
 for(int i=0;i<432;i++){canon[i]=i;for(int a=1;a<3;a++)for(int t=0;t<9;t++){
  int p[9],q[9];for(int x=0;x<9;x++){p[x]=plusk(t,x,a);q[p[x]]=x;}
  for(int m=0;m<canon[i];m++){bool eq=1;for(int x=0;x<9;x++)if(M[m].x[x]!=p[M[i].x[q[x]]]){eq=0;break;}if(eq){canon[i]=m;break;}}
 }}
 for(st[1]=1;st[1]<=8;st[1]++)for(st[2]=1;st[2]<=8;st[2]++){
  for(int a:allowed[st[1]][st[2]]){setf(1,2,a);if(check(3,0))good[st[1]][st[2]].push_back(a);}
 }
 int start=ac>1?atoi(av[1]):1,end=ac>2?atoi(av[2]):8,mode=ac>3?atoi(av[3]):1;
 U cnt[8]={};for(st[1]=start;st[1]<=end;st[1]++)for(st[2]=st[1];st[2]<=8;st[2]++)for(st[3]=st[2];st[3]<=8;st[3]++){
  int l=st[1],m=st[2],n=st[3];
  for(int a=0;a<9;a++)for(int b=0;b<9;b++)for(int c=0;c<9;c++)for(int d=0;d<9;d++)sig[a][b][c][d]=27*row(a,O[0].r)+9*row(b,O[l].r)+3*row(c,O[m].r)+row(d,O[n].r);
  for(int x:good[l][m])if(canon[x]==x){setf(1,2,x);for(int y:good[l][n]){setf(1,3,y);for(int z:good[m][n]){setf(2,3,z);cnt[3]++;
   if(!check(4,1))continue;cnt[0]++;
   if(mode&&!actual(cnt,mode))continue;
   if(mode)cout<<"live "<<l<<" "<<m<<" "<<n<<" "<<x<<" "<<y<<" "<<z<<"\n";
  }}}
  
 }
cerr<<"COVER "<<cnt[3]<<" "<<cnt[0]<<" "<<cnt[1]<<" "<<cnt[2]<<endl;
}
