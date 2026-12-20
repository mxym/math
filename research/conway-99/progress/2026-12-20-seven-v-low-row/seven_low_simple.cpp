#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
#include <map>
#include <string>
#include <cstring>
#include <cstdlib>
#include <iostream>
#include <fstream>
using M=unsigned;
int Vn,vd[32],F6[7][4],ord[7][4],nu[32][32];M A[32],G[32],D[32],P[32],ban[32];int lim=1696;
int pop(M t){return __builtin_popcount(t);}int low(M t){return __builtin_ctz(t);}
map<string,int>cost[7],flat[7];int w[7]={0,124,134,0,40,332,420};
int get(map<string,int>&d,const string&k){auto it=d.find(k);return it==d.end()?420:it->second;}
long long cand=0,pre=0,weak=0,cm=0,leaves=0,keep=0,steps=0,forms=0;bool keepone=false;
bool ok(){for(int i=0;i<Vn;i++)for(int j=0;j<i;j++)if(pop(G[i]&G[j])>2-int((G[i]>>j)&1))return false;return true;}
vector<pair<int,int>>opts;
M forcedC[32],forcedS[32];int localmin,localslack,slackmax=100,ax[32],cnt;char names[14][4];int head;
void group(int x,M rest,M C,M S){
 if(rest){int a=low(rest);rest^=1u<<a;M must=G[a]&A[x];
  if(!must){ax[a]=head;names[head][0]='0'+nu[x][a];names[head][1]=0;head++;
   group(x,rest,C|(nu[x][a]==2?1u<<a:0),S|(nu[x][a]==1?1u<<a:0));head--;}
  for(M t=rest&(must?must:P[a]);t;t&=t-1){int b=low(t);if((G[b]&A[x]) &~(1u<<a))continue;
   ax[a]=ax[b]=head;names[head][0]='0'+min(nu[x][a],nu[x][b]);names[head][1]='0'+max(nu[x][a],nu[x][b]);names[head][2]=0;head++;
   group(x,rest^(1u<<b),C,S);head--;}
  return;}
 bool pairs[14][14]={};for(int f=0;f<7;f++)for(int j=0;j<4;j++)if(ord[f][j]==x){int a=ax[ord[f][(j+1)%4]],b=ax[ord[f][(j+3)%4]];
  if(b<a)swap(a,b);if(a==b||pairs[a][b])return;pairs[a][b]=true;}
 vector<string>key;for(int j=0;j<head;j++)key.emplace_back(names[j]);sort(key.begin(),key.end());string k;for(auto&t:key){if(k.size())k+=',';k+=t;}
 int m=get(cost[vd[x]],k),K=0,N=0;for(int i=0;i<head;i++){if(strlen(names[i])==2)N+=(names[i][0]=='2')+(names[i][1]=='2');for(int j=0;j<i;j++)if(pairs[j][i]&&!strcmp(names[i],"2")&&!strcmp(names[j],"2"))K++;}localslack=min(localslack,max(vd[x]%3,m+57*(K-2*N-vd[x])));localmin=min(localmin,m);forcedC[x]&=C;forcedS[x]&=S;cnt++;
}
int price(){
 int c=0,T=0;for(int x=0;x<Vn;x++){forcedC[x]=forcedS[x]=A[x];localmin=localslack=10000;head=cnt=0;group(x,A[x],0,0);if(!cnt)return 9999;
  c+=localmin;T+=localslack;if(T>slackmax)return 9999;if(c>lim)return c;}
 int id[32][32]={},pi[32],pj[32],ng=0,pc[32],qc[32],np=0,mc[32],nc[32],nm=0;
 for(int x=0;x<Vn;x++)for(int y=0;y<x;y++)if((forcedC[x]>>y&1)&&(forcedC[y]>>x&1)){id[x][y]=id[y][x]=++ng;pi[ng-1]=x;pj[ng-1]=y;}
 else if((forcedS[x]>>y&1)&&(forcedS[y]>>x&1))id[x][y]=id[y][x]=-1;
 for(int f=0;f<7;f++)for(int j=0;j<4;j++){int x=ord[f][j],a=id[x][ord[f][(j+1)%4]],b=id[x][ord[f][(j+3)%4]];
  if(a>0&&b>0){pc[np]=a-1;qc[np++]=b-1;}else if(a&&b){mc[nm]=a-1;nc[nm++]=b-1;}}
 if(c+57*np+16*nm>lim)return c+57*np+16*nm;
 auto merge=[&](int q,int r){if(q==r)return true;int X[]={pi[q],pj[q]},Y[]={pi[r],pj[r]};for(int x:X)for(int y:Y)if(x==y)return false;
  if(P[X[0]]&P[X[1]]&P[Y[0]]&P[Y[1]])return true;for(int x:X)for(int y:Y)if(pop(G[x]&G[y])>=2-int(G[x]>>y&1))return false;return true;};
 M arc[32]={};for(int i=0;i<np;i++)for(int j=0;j<i;j++)if((merge(pc[i],pc[j])&&merge(qc[i],qc[j]))||(merge(pc[i],qc[j])&&merge(qc[i],pc[j]))){arc[i]|=1u<<j;arc[j]|=1u<<i;}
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
  for(int f=0;f<7;f++) {for(int x:ord[f])printf("%c",'A'+x);printf(" ");}printf("\n");fflush(stdout);}return;}
 if(k==0)cm++;auto [x,y]=opts[k];
 ban[x]^=1u<<y;ban[y]^=1u<<x;complete(k+1);ban[x]^=1u<<y;ban[y]^=1u<<x;
 G[x]^=1u<<y;G[y]^=1u<<x;complete(k+1);G[x]^=1u<<y;G[y]^=1u<<x;}
void output(){weak++;memset(nu,0,sizeof(nu));for(int f=0;f<7;f++)for(int j=0;j<4;j++){int x=ord[f][j],y=ord[f][(j+1)%4];nu[x][y]++;nu[y][x]++;}
 int c=0;for(int i=0;i<Vn;i++){string k;for(M t=G[i];t;t&=t-1)k+=char(48+nu[i][low(t)]);sort(k.begin(),k.end());c+=get(flat[vd[i]],k);
 if(c>lim)return;}pre++;memcpy(A,G,sizeof(G));memset(ban,0,sizeof(ban));possibilities();opts.clear();
 for(int i=0;i<Vn;i++)for(int j=0;j<i;j++)if((P[i]>>j&1)&&!(G[i]>>j&1)&&(G[i]&G[j]))opts.emplace_back(i,j);
 keepone=false;complete(0);}
void order(int f){if(f==7){output();return;}
 static const int pos[3][4]={{0,1,2,3},{0,1,3,2},{0,2,1,3}};for(auto &pr:pos){
 M old[4],d[4];bool valid=true;for(int j=0;j<4;j++){int x=F6[f][pr[j]];ord[f][j]=x;old[j]=G[x];d[j]=D[x];}
 for(int j=0;j<4;j++){int x=ord[f][j],y=ord[f][(j+1)%4],z=ord[f][(j+2)%4];if((D[x]>>y&1)||(G[x]>>z&1)){valid=false;break;}G[x]|=1u<<y;G[y]|=1u<<x;D[x]|=1u<<z;D[z]|=1u<<x;}
 if(valid&&ok())order(f+1);for(int j=0;j<4;j++){G[ord[f][j]]=old[j];D[ord[f][j]]=d[j];}}}

int candidate[8][128],cn[8],pm[5040][128],pp[7],sig[32],vperdegree[8],need[32],hcnt,pointN,fd[7],overlap[7][7];
vector<int>maps0[128][128];long long canlevels[32]={},trycnt[32]={},npart=0;bool full; 
int RANK(int x){return 128*(7-pop(x))+x;}
bool canonical(int len){int a=sig[0],mapcnt=0;if(a!=((1<<pop(a))-1))return false;
 int o[32];for(int i=0;i<len;i++)o[i]=RANK(sig[i]);int b[32];
 for(int j=0;j<len&&pop(sig[j])==pop(a);j++){if(j&&sig[j]==sig[j-1])continue;for(int k:maps0[sig[j]][a]){
  for(int i=0;i<len;i++)b[i]=RANK(pm[k][sig[i]]);sort(b,b+len);if(lexicographical_compare(b,b+len,o,o+len))return false;}}
 return true;}
void start(){forms++;if(!full)return;Vn=pointN;int wj[7]={};for(int j=0;j<Vn;j++){int m=sig[j];vd[j]=pop(m);for(int i=0;i<7;i++)if(m>>i&1)F6[i][wj[i]++]=j;}
 memset(G,0,sizeof(G));memset(D,0,sizeof(D));order(0);}
void extendp(int q){
 if(q==hcnt){int j=q;for(int i=0;i<7;i++)for(int z=fd[i];z<4;z++)sig[j++]=1<<i;if(j==pointN)start();return;}
 int sz=need[q],mn=(q&&need[q-1]==sz)?sig[q-1]:0;
 // Remaining point-support sizes imply a lower bound on every unfinished face.
 for(int i=0;i<7;i++)if(4-fd[i]>pointN-q)return;
 auto &ls=candidate[sz];for(int k=0;k<cn[sz];k++){int m=ls[k];if(m<mn)continue;bool ok=true;
 for(int i=0;i<7&&ok;i++)if(m>>i&1){if(fd[i]>=4){ok=false;break;}for(int j=0;j<i;j++)if((m>>j&1)&&overlap[i][j]>=2){ok=false;break;}}if(!ok)continue;
 sig[q]=m;trycnt[q]++;if(!canonical(q+1))continue;canlevels[q]++;
 for(int i=0;i<7;i++)if(m>>i&1){fd[i]++;for(int j=0;j<i;j++)if(m>>j&1)overlap[i][j]++;}
 extendp(q+1);
 for(int i=0;i<7;i++)if(m>>i&1){fd[i]--;for(int j=0;j<i;j++)if(m>>j&1)overlap[i][j]--;}
 }}
void partitions(int d,int rem,int cost){if(d==0){if(rem||cost>slackmax)return;pointN=hcnt=0;for(int j=5;j>=1;j--){for(int k=0;k<vperdegree[j];k++)need[pointN++]=j;if(j>=2)hcnt=pointN;}
 npart++;fprintf(stderr,"profile (%d,%d,%d,%d,%d)\n",vperdegree[1],vperdegree[2],vperdegree[3],vperdegree[4],vperdegree[5]);extendp(0);return;}
 int prices[]={0,67,20,0,1,2};for(int a=0;a<=rem/d&&cost+a*prices[d]<=slackmax;a++){vperdegree[d]=a;partitions(d-1,rem-a*d,cost+a*prices[d]);}}
int main(int argc,char**argv){if(argc<2)return 2; ifstream F(argv[1]);int a,val;string k;while(F>>a>>k>>val){if(!a){if(val!=0)return 3;continue;}cost[a][k]=val;k.erase(remove(k.begin(),k.end(),','),k.end());sort(k.begin(),k.end());flat[a][k]=min(get(flat[a],k),val);}
 full=argc>=3;for(int i=0;i<7;i++)pp[i]=i;int z=0;do{for(int m=0;m<128;m++){int n=0;for(int i=0;i<7;i++)if(m>>i&1)n|=1<<pp[i];pm[z][m]=n;if(n==((1<<pop(m))-1))maps0[m][n].push_back(z);}z++;}while(next_permutation(pp,pp+7));
 for(int m=1;m<128;m++)candidate[pop(m)][cn[pop(m)]++]=m;
 partitions(5,28,0);printf("profiles=%lld tables=%lld oriented=%lld signed=%lld searchnodes=%lld leaves=%lld survivors=%lld\n",npart,forms,weak,pre,steps,leaves,keep);
 for(int i=0;i<16;i++)printf("level %d tries %lld canonical %lld\n",i,trycnt[i],canlevels[i]);}

