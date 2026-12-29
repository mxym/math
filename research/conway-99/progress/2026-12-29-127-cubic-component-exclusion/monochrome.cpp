#include <bits/stdc++.h>
using namespace std; using U=uint64_t;using G27=array<int,27>;using G39=array<U,39>;int pc(U x){return __builtin_popcountll(x);}int bit(U x){return __builtin_ctzll(x);}int e8[3]={3,12,48};long long nodes=0,good=0,openN=0;int lev=0,lim=0;vector<G27>bank;set<array<int,4>>edges;long long misses[24]={};
bool basic(G39&g){for(int z=0;z<39;z++){if(pc(g[z])>14)return false;for(int v=0;v<z;v++)if(pc(g[z]&g[v])>2-int(g[z]>>v&1))return false;}return true;}
bool addgood(G39&g,int u,int v){if(pc(g[u]&g[v])>1||pc(g[u])>=14||pc(g[v])>=14)return false;
 for(U t=g[u];t;t&=t-1){int x=bit(t);if(pc(g[x]&g[v])>=2-int(g[x]>>v&1))return false;}
 for(U t=g[v];t;t&=t-1){int x=bit(t);if(pc(g[x]&g[u])>=2-int(g[x]>>u&1))return false;}return true;}
long long completions=0;bool limit=false;G39 finalG;
#include "extemb39.inc"
#include "canon39.inc"
bool shift(G39 &g,array<int,4>key){
 U by[2][2]={};for(int j=0;j<24;j++){int z=15+j,t=j/12;int p=(int)(g[z]&3)-1;if(p<0||p>1)return false;by[t][p]|=1ULL<<z;}
 int need[39][2]={};for(int j=15;j<39;j++){for(int k=0;k<2;k++){int n=2-int(g[j]>>k&1)-pc(g[k]&g[j]);if(n<0||n>1)return false;need[j][k]=n;}
 // every distinct negative from the other parent is zero on this parent: verify exact required sum after adding the two cross matchings
 int exclusive=(j<27?1:0);U pos=exclusive?(3|(((1ULL<<6)-1)<<8)):(3|(((1ULL<<6)-1)<<2)); // see oriented forward: old6 indices2..7; new6 indices8..13
 U neg=exclusive?((((1ULL<<6)-1)<<2)|(1ULL<<14)|(((1ULL<<12)-1)<<27)):((((1ULL<<6)-1)<<8)|(1ULL<<14)|(((1ULL<<12)-1)<<15));
 if(pc(g[j]&pos)!=1||pc(g[j]&neg)+need[j][0]+need[j][1]!=3)return false;
 }
 vector<pair<vector<int>,vector<int>>> blocks;
 for(int a=0;a<2;a++)for(int b=0;b<2;b++){
  vector<int>L,R;for(U w=by[0][a];w;w&=w-1)if(need[bit(w)][b])L.push_back(bit(w));for(U w=by[1][b];w;w&=w-1)if(need[bit(w)][a])R.push_back(bit(w));if(L.size()!=R.size())return false; if(!L.empty())blocks.push_back({L,R});
 }
 if(!basic(g))return false;sort(blocks.begin(),blocks.end(),[](auto&a,auto&b){return a.first.size()<b.first.size();});
 auto rec=[&](auto&&self,int k,int ri,int mask)->bool{
 if(k==(int)blocks.size()){completions++;if(!ext(g))return false;
 static ofstream idx("monochrome-index.txt"),bank("monochrome-graphs.txt");static map<G39,int> seen;static set<pair<array<int,4>,int>> pairseen;
 auto b=canon39(g);auto [it,nw]=seen.emplace(b,seen.size());int id=it->second;if(nw){for(U h:b)bank<<h<<" ";bank<<endl;}
 if(pairseen.emplace(key,id).second){for(int x:key)idx<<x<<" ";idx<<id<<endl;}return false;}
 auto &L=blocks[k].first,&R=blocks[k].second;int sz=L.size();if(ri==sz)return self(self,k+1,0,0);
 int u=L[ri];for(int j=0;j<sz;j++)if(!(mask>>j&1)){int v=R[j];if(!addgood(g,u,v))continue;
  U a=1ULL<<u,b=1ULL<<v;g[u]|=b;g[v]|=a;nodes++;bool ok=self(self,k,ri+1,mask|(1<<j));g[u]^=b;g[v]^=a;if(ok)return true;
 }return false;};
 return rec(rec,0,0,0);
}
bool make(int x,int y,array<int,15> u,array<int,15>v,array<int,4>key){
 G39 g{};int F[27],H[27];fill(F,F+27,-1);fill(H,H+27,-1);for(int i=0;i<15;i++){F[u[i]]=H[v[i]]=i;}int a=15,b=27;for(int i=0;i<27;i++){if(F[i]<0)F[i]=a++;if(H[i]<0)H[i]=b++;}
 for(int i=0;i<27;i++){for(int j=0;j<i;j++){
 if(bank[x][i]>>j&1){g[F[i]]|=1ULL<<F[j];g[F[j]]|=1ULL<<F[i];}
 if(bank[y][i]>>j&1){g[H[i]]|=1ULL<<H[j];g[H[j]]|=1ULL<<H[i];}
 }}return shift(g,key);
}
int main(int ac,char**av){ios::sync_with_stdio(false);ifstream f("g27.dat");G27 a;while(f>>a[0]){for(int k=1;k<27;k++)f>>a[k];bank.push_back(a);}ifstream in("outside15.dat");int x,e,y,h,k=0; array<int,15>u,v;
 set<int> allowed;{ifstream a("live9.dat");int i;while(a>>i)allowed.insert(i);}
 initEmb(allowed);while(in>>x>>e>>y>>h){for(int &s:u)in>>s;for(int &s:v)in>>s;if(!allowed.count(x)||!allowed.count(y)||x>=300||y>=300||e||h)continue;k++;if(k%1000==0)cerr<<k<<" "<<edges.size()<<" nodes "<<nodes<<endl;array<int,4>key={x,e,y,h};if(edges.count(key))continue;if(make(x,y,u,v,key)){edges.insert(key);edges.insert({y,h,x,e});}}
 int count=0;for(auto key:edges){for(int i:key)cout<<i<<" ";cout<<"\n";}set<int>live;for(auto[x,e,y,h]:edges){live.insert(x);live.insert(y);}do{count++;set<int>nw;for(int i:live){int ma=0; for(int e=0;e<3;e++){auto it=edges.lower_bound({i,e,0,0});while(it!=edges.end()&&(*it)[0]==i&&(*it)[1]==e){if(live.count((*it)[2])){ma|=1<<e;break;}it++;}}if(ma==7)nw.insert(i);}cerr<<"iter "<<count<<" "<<live.size()<<" -> "<<nw.size()<<endl;if(nw==live)break;live=nw;}while(true);cerr<<"TOTAL "<<k<<" maps "<<edges.size()<<" edges "<<nodes<<" nodes; ext "<<nChk<<" tried, "<<nExt<<" minmax, "<<nOk<<" match"<<endl;}
