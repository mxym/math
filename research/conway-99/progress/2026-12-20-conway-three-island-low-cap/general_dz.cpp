#include<bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}
int mats[5040][7],H[]={18,34,12,68,40,80,96}; // 14,15,23,26,35,46,56
U G[39],dd[7],C[11];int rz[11],c[11],deg[7],p,q,mask[7];long long recs,hits;
void edge(int a,int b){G[a]^=1ULL<<b;G[b]^=1ULL<<a;}
bool add(int a,int b){if(G[a]>>b&1)return false;if(pc(G[a]&G[b])>1)return false;
 for(U w=G[b];w;w&=w-1){int h=__builtin_ctzll(w);if(pc(G[a]&G[h])+int(G[a]>>h&1)>=2)return false;}
 for(U w=G[a];w;w&=w-1){int h=__builtin_ctzll(w);if(pc(G[b]&G[h])+int(G[b]>>h&1)>=2)return false;}return true;}
bool rec(int at){++recs;while(at<11&&rz[at]==0)at++;if(at==11){hits++;return true;}
 int u=28+at,n=rz[at];for(int b=at+1;b<11;b++)if(rz[b]&&add(u,28+b)){edge(u,28+b);rz[b]--;rz[at]--;
 bool sol=0;if(n==1)sol=rec(at+1);else{assert(n==2);for(int t=b+1;t<11&&!sol;t++)if(rz[t]&&add(u,28+t)){edge(u,28+t);rz[t]--;rz[at]--;sol=rec(at+1);rz[t]++;rz[at]++;edge(u,28+t);}}
 edge(u,28+b);rz[b]++;rz[at]++;if(sol)return true;}return false;}
bool make(){memset(G,0,sizeof G);int pairs[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}};
 for(int a=0;a<3;a++)for(auto&x:pairs)edge(a*7+x[0],a*7+x[1]);edge(0,7);edge(7,14);edge(0,14);
 for(int x=0;x<7;x++){for(int j=0;j<x;j++)if(mask[x]>>j&1)edge(21+x,21+j);
 int h[]{H[x],H[mats[p][x]],H[mats[q][x]]};for(int k=0;k<3;k++)for(int j=0;j<7;j++)if(h[k]>>j&1)edge(21+x,7*k+j);}
 vector<int> ss;int ct[7]{};for(int i=0;i<7;i++)for(int j=0;j<i;j++){int n=2-int(mask[i]>>j&1)-pc(G[21+i]&G[21+j]);if(n<0)return 0;for(int u=0;u<n;u++){ss.push_back((1<<i)|(1<<j));ct[i]++;ct[j]++;}}
 if(ss.size()!=9)return 0;for(int i=0;i<7;i++){int n=2+pc(mask[i])-ct[i];if(n<0)return 0;for(int h=0;h<n;h++)ss.push_back(1<<i);}if(ss.size()!=11)return 0;
 for(int b=0;b<11;b++){C[b]=ss[b];rz[b]=c[b]=pc(ss[b]);for(int a=0;a<7;a++)if(ss[b]>>a&1)edge(28+b,21+a);}
 for(int a=0;a<39;a++)for(int b=0;b<a;b++)if(pc(G[a]&G[b])+int(G[a]>>b&1)>2)return false;return true;}
int remR[7][7], maxR[7][7],exZ,needEx,remEdges,nS[7],nZ[7];int ng[2][128];vector<int> opts[7][7];long long gn;bool Zallow[128];
bool zrec(){
 ++gn;if(exZ+remEdges<needEx)return false;
 if(!remEdges)return exZ>=needEx;
 int aa=-1,bb=-1,best=99999;for(int a=0;a<7;a++)for(int b=0;b<a;b++)if(remR[b][a]){
  int c=0;for(auto u:opts[b][a]){bool ok=1;for(int i=0;i<7;i++)if(u>>i&1)for(int j=0;j<i;j++)if((u>>j&1)&&!remR[j][i])ok=0;if(ok)c++;}
  if(c<best){aa=b;bb=a;best=c;}
 }
 for(int m:opts[aa][bb]){bool ok=1;int f=pc(m);for(int i=0;i<7;i++)if(m>>i&1)for(int j=0;j<i;j++)if((m>>j&1)&&!remR[j][i])ok=0;if(!ok)continue;
 for(int z:{1,0}){if(z&&!Zallow[m])continue;if(!z&&exZ+remEdges-f*(f-1)/2<needEx)continue;
  int *n=z?nZ:nS;bool poss=1;for(int i=0;i<7;i++)if((m>>i&1)&&n[i]<=0)poss=0;if(!poss)continue;
  for(int i=0;i<7;i++)if(m>>i&1){--n[i];for(int j=0;j<i;j++)if(m>>j&1)--remR[j][i];}
  remEdges-=f*(f-1)/2;exZ+=z*(f-1);ng[z][m]++;
  if(zrec())return true;ng[z][m]--;exZ-=z*(f-1);remEdges+=f*(f-1)/2;
  for(int i=0;i<7;i++)if(m>>i&1){++n[i];for(int j=0;j<i;j++)if(m>>j&1)++remR[j][i];}
 }}
 return false;}
bool general(int e){
 memset(G,0,sizeof G);int e2[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}};
 for(int a=0;a<3;a++)for(auto &v:e2)edge(7*a+v[0],7*a+v[1]);edge(0,7);edge(0,14);edge(7,14);
 for(int i=0;i<7;i++){for(int j=0;j<i;j++)if(mask[i]>>j&1)edge(21+i,21+j);int h[]={H[i],H[mats[p][i]],H[mats[q][i]]};for(int a=0;a<3;a++)for(int j=0;j<7;j++)if(h[a]>>j&1)edge(21+i,7*a+j);}
 remEdges=0;int wedge=0;for(int i=0;i<7;i++){int a=pc(mask[i]);nZ[i]=2+a;nS[i]=6-2*a;if(nS[i]<0)return false;wedge+=a*(a-1)/2;
  for(int j=0;j<i;j++){opts[j][i].clear();remR[j][i]=maxR[j][i]=2-int(mask[i]>>j&1)-pc(G[21+j]&G[21+i]);assert(remR[j][i]>=0);remEdges+=remR[j][i];}}
 assert(remEdges==12-e-wedge);needEx=3+2*e;exZ=0;memset(ng,0,sizeof ng);
 for(int m=1;m<128;m++)if(pc(m)>=2){bool ok=1;for(int i=0;i<7;i++)if(m>>i&1)for(int j=0;j<i;j++)if((m>>j&1)&&!maxR[j][i])ok=0;if(!ok)continue;
  Zallow[m]=true;U f=(U)m<<21;for(int i=0;i<28;i++)if(pc(G[i]&f)+int(f>>i&1)>2)Zallow[m]=false;
  for(int i=0;i<7;i++)if(m>>i&1)for(int j=0;j<i;j++)if(m>>j&1)opts[j][i].push_back(m);}
 return zrec();}

int main(){array<int,7>aa{0,1,2,3,4,5,6};int it=0;do{copy(aa.begin(),aa.end(),mats[it++]);}while(next_permutation(aa.begin(),aa.end()));int e,tot[4]{},keep[4]{};
while(cin>>p>>q>>e){for(int&k:mask)cin>>k;tot[e]++;if(general(e))keep[e]++;else{cout<<"NO "<<p<<" "<<q<<" "<<e;for(int k:mask)cout<<" "<<k;cout<<"\n";}}
for(int i=0;i<4;i++)cerr<<i<<" "<<tot[i]<<" "<<keep[i]<<"\n";cerr<<"nodes "<<gn<<"\n";}