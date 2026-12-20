#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <set>
#include <algorithm>
#include <cstdint>
#include <chrono>
using namespace std;
static vector<int>tag[7],masks,m;
static int sz[6],pairs[36],limit=1824;
static long long ntable=0,nhi=0,nvisited=0,ncanon=0;
static array<int,64> mapP[720]; static int dist=0;
struct Q{int t,n;}; static int hist[64];
bool can(int x){for(int i=0;i<6;i++)if(x>>i&1){if(sz[i]==4)return false;for(int j=0;j<i;j++)if((x>>j&1)&&pairs[i*6+j]>=2)return false;}return true;}
void put(int x,int dt){hist[x]+=dt;for(int i=0;i<6;i++)if(x>>i&1){sz[i]+=dt;for(int j=0;j<i;j++)if(x>>j&1)pairs[i*6+j]+=dt;}}
bool canon(int floor=3){
 for(auto &p:mapP){for(auto x:masks){if(__builtin_popcount(x)<floor)break;int a=hist[x],b=hist[p[x]];if(a>b)break;if(a<b)return false;}}
 return true;
}

#include <map>
#include <string>
#include <cstring>
#include <cstdlib>
#include <iostream>
#include <fstream>
using M=unsigned;
int Vn,vd[24],F6[6][4],ord[6][4],nu[24][24];M A[24],G[24],D[24],P[24],ban[24];int lim=1824;
int pop(M t){return __builtin_popcount(t);}int low(M t){return __builtin_ctz(t);}
map<string,int>cost[7],flat[7];int w[7]={0,124,134,0,40,332,420};
int get(map<string,int>&d,const string&k){auto it=d.find(k);return it==d.end()?420:it->second;}
long long cand=0,pre=0,weak=0,cm=0,leaves=0,keep=0,steps=0,forms=0;bool keepone=false;
bool ok(){for(int i=0;i<Vn;i++)for(int j=0;j<i;j++)if(pop(G[i]&G[j])>2-int((G[i]>>j)&1))return false;return true;}
vector<pair<int,int>>opts;
M forcedC[24],forcedS[24];int localmin,ax[24],cnt;char names[14][4];int head;
void group(int x,M rest,M C,M S){
 if(rest){int a=low(rest);rest^=1u<<a;M must=G[a]&A[x];
  if(!must){ax[a]=head;names[head][0]='0'+nu[x][a];names[head][1]=0;head++;
   group(x,rest,C|(nu[x][a]==2?1u<<a:0),S|(nu[x][a]==1?1u<<a:0));head--;}
  for(M t=rest&(must?must:P[a]);t;t&=t-1){int b=low(t);if((G[b]&A[x]) &~(1u<<a))continue;
   ax[a]=ax[b]=head;names[head][0]='0'+min(nu[x][a],nu[x][b]);names[head][1]='0'+max(nu[x][a],nu[x][b]);names[head][2]=0;head++;
   group(x,rest^(1u<<b),C,S);head--;}
  return;}
 bool pairs[14][14]={};for(int f=0;f<6;f++)for(int j=0;j<4;j++)if(ord[f][j]==x){int a=ax[ord[f][(j+1)%4]],b=ax[ord[f][(j+3)%4]];
  if(b<a)swap(a,b);if(a==b||pairs[a][b])return;pairs[a][b]=true;}
 vector<string>key;for(int j=0;j<head;j++)key.emplace_back(names[j]);sort(key.begin(),key.end());string k;for(auto&t:key){if(k.size())k+=',';k+=t;}
 localmin=min(localmin,get(cost[vd[x]],k));forcedC[x]&=C;forcedS[x]&=S;cnt++;
}
int price(){
 int c=0;for(int x=0;x<Vn;x++){forcedC[x]=forcedS[x]=A[x];localmin=10000;head=cnt=0;group(x,A[x],0,0);if(!cnt)return 9999;
  c+=localmin;if(c>lim)return c;}
 int id[24][24]={},pi[24],pj[24],ng=0,pc[24],qc[24],np=0,mc[24],nc[24],nm=0;
 for(int x=0;x<Vn;x++)for(int y=0;y<x;y++)if((forcedC[x]>>y&1)&&(forcedC[y]>>x&1)){id[x][y]=id[y][x]=++ng;pi[ng-1]=x;pj[ng-1]=y;}
 else if((forcedS[x]>>y&1)&&(forcedS[y]>>x&1))id[x][y]=id[y][x]=-1;
 for(int f=0;f<6;f++)for(int j=0;j<4;j++){int x=ord[f][j],a=id[x][ord[f][(j+1)%4]],b=id[x][ord[f][(j+3)%4]];
  if(a>0&&b>0){pc[np]=a-1;qc[np++]=b-1;}else if(a&&b){mc[nm]=a-1;nc[nm++]=b-1;}}
 if(c+57*np+16*nm>lim)return c+57*np+16*nm;
 auto merge=[&](int q,int r){if(q==r)return true;int X[]={pi[q],pj[q]},Y[]={pi[r],pj[r]};for(int x:X)for(int y:Y)if(x==y)return false;
  if(P[X[0]]&P[X[1]]&P[Y[0]]&P[Y[1]])return true;for(int x:X)for(int y:Y)if(pop(G[x]&G[y])>=2-int(G[x]>>y&1))return false;return true;};
 M arc[24]={};for(int i=0;i<np;i++)for(int j=0;j<i;j++)if((merge(pc[i],pc[j])&&merge(qc[i],qc[j]))||(merge(pc[i],qc[j])&&merge(qc[i],pc[j]))){arc[i]|=1u<<j;arc[j]|=1u<<i;}
 int best=9999;auto hit=[](M m,int v){return v>=0&&(m>>v&1);};for(M bad=0;bad<(1u<<ng);bad++){int b=228*pop(bad);
  if(c+b>lim||c+b>=best)continue;M good=0;for(int j=0;j<np;j++)if(!hit(bad,pc[j])&&!hit(bad,qc[j]))good|=1u<<j;
  int ma=0;for(int j=0;j<nm;j++)if(!hit(bad,mc[j])&&!hit(bad,nc[j]))ma++;
  int isol=0;for(M a=good;a;a&=a-1)isol+=!(arc[low(a)]&good);
  int pcnt=pop(good),mixcost=9999;for(int a=0;a<=ma;a++){int d=max((pcnt+a+1)/2,(pcnt+isol+1)/2);
   mixcost=min(mixcost,32*((ma-a+1)/2)+114*d);} 
  best=min(best,c+b+mixcost);}
 return best;}
void possibilities(){memcpy(P,G,sizeof(P));for(int x=0;x<Vn;x++)for(int y=0;y<x;y++)if(!((G[x]|D[x]|ban[x])>>y&1)){
 G[x]^=1u<<y;G[y]^=1u<<x;if(ok())P[x]|=1u<<y,P[y]|=1u<<x;G[x]^=1u<<y;G[y]^=1u<<x;}}
void complete(int k){
 steps++;possibilities();int l=price();if(l>lim)return;
 while(k<(int)opts.size()&&!(P[opts[k].first]>>opts[k].second&1))k++;
 if(k==(int)opts.size()){leaves++;if(!keepone){keep++;keepone=true;printf("survivor %d %d ",l,Vn);
  for(int f=0;f<6;f++) {for(int x:ord[f])printf("%c",'A'+x);printf(" ");}printf("\n");fflush(stdout);}return;}
 if(k==0)cm++;auto [x,y]=opts[k];
 ban[x]^=1u<<y;ban[y]^=1u<<x;complete(k+1);ban[x]^=1u<<y;ban[y]^=1u<<x;
 G[x]^=1u<<y;G[y]^=1u<<x;complete(k+1);G[x]^=1u<<y;G[y]^=1u<<x;}
void output(){weak++;memset(nu,0,sizeof(nu));for(int f=0;f<6;f++)for(int j=0;j<4;j++){int x=ord[f][j],y=ord[f][(j+1)%4];nu[x][y]++;nu[y][x]++;}
 int c=0;for(int i=0;i<Vn;i++){string k;for(M t=G[i];t;t&=t-1)k+=char(48+nu[i][low(t)]);sort(k.begin(),k.end());c+=get(flat[vd[i]],k);
 if(c>lim)return;}pre++;memcpy(A,G,sizeof(G));memset(ban,0,sizeof(ban));possibilities();opts.clear();
 for(int i=0;i<Vn;i++)for(int j=0;j<i;j++)if((P[i]>>j&1)&&!(G[i]>>j&1)&&(G[i]&G[j]))opts.emplace_back(i,j);
 keepone=false;complete(0);}
void order(int f){if(f==6){output();return;}
 static const int pos[3][4]={{0,1,2,3},{0,1,3,2},{0,2,1,3}};for(auto &pr:pos){
 M old[4],d[4];bool valid=true;for(int j=0;j<4;j++){int x=F6[f][pr[j]];ord[f][j]=x;old[j]=G[x];d[j]=D[x];}
 for(int j=0;j<4;j++){int x=ord[f][j],y=ord[f][(j+1)%4],z=ord[f][(j+2)%4];if((D[x]>>y&1)||(G[x]>>z&1)){valid=false;break;}G[x]|=1u<<y;G[y]|=1u<<x;D[x]|=1u<<z;D[z]|=1u<<x;}
 if(valid&&ok())order(f+1);for(int j=0;j<4;j++){G[ord[f][j]]=old[j];D[ord[f][j]]=d[j];}}}
void countTable(){cand++;if(!canon(2))return;forms++;int wi[6]={};Vn=0;
 for(auto e:masks)for(int k=0;k<hist[e];k++){vd[Vn]=pop(e);for(int i=0;i<6;i++)if(e>>i&1)F6[i][wi[i]++]=Vn;Vn++;}
 for(int i=0;i<6;i++)while(wi[i]<4){vd[Vn]=1;F6[i][wi[i]++]=Vn++;}
 memset(G,0,sizeof(G));memset(D,0,sizeof(D));order(0);}
void run(int k,int cost){
 nvisited++;
 int rem=0;for(int s:sz)rem+=4-s;
 if(k>=dist && cost+67*rem>limit)return;
 if(k<dist && __builtin_popcount(masks[k])==3 && !can(masks[k])){} // no effect
 if(k==dist){nhi++;if(!canon(3))return;ncanon++;}
 if(k==int(masks.size())){
  if(cost+124*rem<=limit)ntable++,countTable();
  return;
 }
 int x=masks[k];run(k+1,cost);int a=0;
 while(can(x)){put(x,1);a++;int c=cost+a*w[__builtin_popcount(x)];if(c<=limit)run(k+1,c);else break;}
 while(a--)put(x,-1);
}
int main(int argc,char**argv){
 if(argc!=2)return 2;ifstream F(argv[1]);int a,val;string k;while(F>>a>>k>>val){if(!a){if(val!=0)return 3;continue;}cost[a][k]=val;k.erase(remove(k.begin(),k.end(),','),k.end());sort(k.begin(),k.end());int t=get(flat[a],k);flat[a][k]=min(t,val);}for(int i=1;i<=6;i++){int n=420;for(auto &p:cost[i])n=min(n,p.second);if(n!=w[i])return 4;}
 for(int k=6;k>=2;k--){for(int x=1;x<64;x++)if(__builtin_popcount(x)==k)masks.push_back(x);if(k==3)dist=masks.size();}
 array<int,6>pp={0,1,2,3,4,5};int z=0;do{for(int x=0;x<64;x++){int a=0;for(int i=0;i<6;i++)if(x>>i&1)a|=1<<pp[i];mapP[z][x]=a;}z++;}while(next_permutation(pp.begin(),pp.end()));
 run(0,0);printf("tables=%lld oriented=%lld signed=%lld branch_nodes=%lld leaves=%lld cases=%lld\n",forms,weak,pre,steps,leaves,keep);
 printf("hi=%lld canonical_hi=%lld low_tables=%lld visited=%lld\n",nhi,ncanon,ntable,nvisited);
}

