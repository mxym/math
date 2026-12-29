#include <bits/stdc++.h>
using namespace std; using U=uint64_t;using G27=array<int,27>;using G39=array<U,39>;int pc(U x){return __builtin_popcountll(x);}int bit(U x){return __builtin_ctzll(x);}int e8[3]={3,12,48};long long nodes=0,good=0,openN=0;int lev=0,lim=0;vector<G27>bank;set<array<int,4>>edges;long long misses[24]={};
bool basic(G39&g){for(int z=0;z<39;z++){if(pc(g[z])>14)return false;for(int v=0;v<z;v++)if(pc(g[z]&g[v])>2-int(g[z]>>v&1))return false;}return true;}
bool addgood(G39&g,int u,int v){if(pc(g[u]&g[v])>1||pc(g[u])>=14||pc(g[v])>=14)return false;
 for(U t=g[u];t;t&=t-1){int x=bit(t);if(pc(g[x]&g[v])>=2-int(g[x]>>v&1))return false;}
 for(U t=g[v];t;t&=t-1){int x=bit(t);if(pc(g[x]&g[u])>=2-int(g[x]>>u&1))return false;}return true;}
long long completions=0;bool limit=false;G39 finalG;
#include "quickext39.inc"
int main(int ac,char**av){if(ac>1)maxrank=stoi(av[1]);G39 g;int n=0,k=0;while(cin>>g[0]){for(int i=1;i<39;i++)cin>>g[i];auto w=hatnodes;bool ok=ext(g);cout<<n++<<" "<<ok<<" "<<hatnodes-w<<" "<<hatfills<<" "<<hatboards<<endl;k+=ok;}cerr<<"end "<<n<<" "<<k<<endl;}