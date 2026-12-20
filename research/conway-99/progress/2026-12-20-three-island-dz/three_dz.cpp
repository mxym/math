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
int main(){array<int,7> aa{0,1,2,3,4,5,6};int i=0;do{copy(aa.begin(),aa.end(),mats[i++]);}while(next_permutation(aa.begin(),aa.end()));int e,total=0,m=0,local=0,yes=0;
 while(cin>>p>>q>>e){for(int&z:mask)cin>>z;if(e!=3)continue;total++;bool ok=1;for(int z:mask)if(pc(z)>1)ok=0;if(!ok)continue;m++;if(!make())continue;local++;
 if(rec(0))yes++;else{cout<<"ZERO "<<p<<" "<<q;for(int n:mask)cout<<" "<<n;cout<<"\n";}}
 cerr<<total<<" "<<m<<" "<<local<<" "<<yes<<" nodes="<<recs<<"\n";}
