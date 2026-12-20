#include<bits/stdc++.h>
using namespace std; using U=uint64_t; int pc(U x){return __builtin_popcountll(x);} int ct(U x){return __builtin_ctzll(x);} U bit(int a){return 1ull<<a;}
int H[]={18,34,12,68,40,80,96},p,q,ma[7],d,nS,oldn; U G[42],A[42],M;
vector<array<int,7>> perm;int rem[21],lim[21][21],start1[21];long long calls,mcalls;
struct Row{int x[3];U m;};vector<Row> cand; vector<int> at[21];
void edge(int i,int j){A[i]^=bit(j);A[j]^=bit(i);}
bool legal(int a,int b){
 if(A[a]&bit(b))return false;if(pc(A[a]&A[b])>1)return false;
 for(U f=A[a];f;f&=f-1){int x=ct(f);if(pc(A[x]&A[b])+bool(A[x]&bit(b))>=2)return false;}
 for(U f=A[b];f;f&=f-1){int x=ct(f);if(pc(A[x]&A[a])+bool(A[x]&bit(a))>=2)return false;}
 return true;
}
bool canpair(int a,int b){if(a>b)swap(a,b); // fixed pairs among old sites and single-island contacts
 if(a<21)return false;
 if(b<28)return false;
 return legal(a,b);
}
bool matching(U f){
 ++mcalls;if(!f)return true;U best=0;int bi=-1,m=18;
 for(U g=f;g;g&=g-1){int a=ct(g);U o=0;bool sawZ=0;
  for(U h=f&~bit(a);h;h&=h-1){int b=ct(h);if(b>=28+nS&&sawZ)continue;if(canpair(a,b)){o|=bit(b);if(b>=28+nS)sawZ=1;}}
  if(!o)return false;if(pc(o)<m){best=o;bi=a;m=pc(o);}
 }
 for(U g=best;g;g&=g-1){int b=ct(g);edge(bi,b);bool ok=matching(f&~bit(bi)&~bit(b));edge(bi,b);if(ok)return true;}return false;
}
bool finish(){U f=0;for(U g=M;g;g&=g-1){int a=ct(g),n=pc(A[a]&M);if(n>1)return false;if(!n)f|=bit(a);}
 return matching(f);}
bool canrow(int t){auto &v=cand[t];for(int i=0;i<3;i++)if(!rem[v.x[i]]||t<start1[v.x[i]])return false;
 for(int i=0;i<3;i++)for(int j=0;j<i;j++)if(!lim[v.x[i]][v.x[j]])return false;return true;}
bool rec(int dep){++calls;if(dep==nS)return finish();int choose=-1,score=INT_MAX;
 for(int a=0;a<21;a++)if(rem[a]){int n=0;for(int t:at[a])if(canrow(t)&&++n-rem[a]>=score)break;if(n<rem[a])return false;if(n-rem[a]<score){choose=a;score=n-rem[a];}}
 if(choose<0)abort();int old=start1[choose];int yy=28+dep;for(int t:at[choose])if(canrow(t)){
  auto &v=cand[t];bool ok=1;U z=v.m|bit(d);
  for(int i=28;i<yy;i++)if(pc(z&A[i])>2)ok=0;
  if(!ok)continue;
  start1[choose]=t+1;for(int a:v.x){--rem[a];edge(a,yy);}for(int i=0;i<3;i++)for(int j=0;j<i;j++){int a=v.x[i],b=v.x[j];--lim[a][b];--lim[b][a];}
  bool yes=rec(dep+1);
  for(int i=0;i<3;i++)for(int j=0;j<i;j++){int a=v.x[i],b=v.x[j];++lim[a][b];++lim[b][a];}for(int a:v.x){++rem[a];edge(a,yy);}
  if(yes){start1[choose]=old;return true;}
 }start1[choose]=old;return false;
}
bool go(int dd){d=dd;int degree=pc(ma[d-21]);nS=6-2*degree;int nZ=2+degree;copy(G,G+42,A);memset(start1,0,sizeof start1);
 for(int i=28;i<28+nS+nZ;i++)edge(i,d);M=A[d];assert(pc(M)==14);
 for(int i=0;i<21;i++){
  rem[i]=2-bool(G[i]&bit(d))-pc(G[i]&G[d]);if(rem[i]<0)return false;
  at[i].clear();for(int j=0;j<21;j++)lim[i][j]=2-bool(G[i]&bit(j))-pc(G[i]&G[j]);
 }cand.clear();for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){
  if(!rem[a]||!rem[b]||!rem[c]||!lim[a][b]||!lim[a][c]||!lim[b][c])continue;
  U z=bit(a)|bit(b)|bit(c)|bit(d);bool ok=true;for(int i=0;i<28;i++)if(pc(G[i]&z)+bool(z&bit(i))>2){ok=false;break;}if(!ok)continue;
  int t=cand.size();cand.push_back({{a,b,c},z^bit(d)});for(int v:{a,b,c})at[v].push_back(t);
 }return rec(0);
}
int main(){array<int,7>x{0,1,2,3,4,5,6};do{perm.push_back(x);}while(next_permutation(x.begin(),x.end()));int e,tot[4]{},low[4]{},yes[4]{};while(cin>>p>>q>>e){for(int&x:ma)cin>>x;++tot[e];memset(G,0,sizeof G);auto ad=[&](int i,int j){G[i]|=bit(j);G[j]|=bit(i);};for(int h=0;h<3;h++)
 for(auto z:vector<pair<int,int>>{{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}})ad(h*7+z.first,h*7+z.second);ad(0,7);ad(7,14);ad(14,0);vector<pair<int,int>> st;
 bool ok=true;for(int d=0;d<7;d++){int hh[]={H[d],H[perm[p][d]],H[perm[q][d]]};int k=0;for(int i=0;i<3;i++){k+=pc(hh[i]&96);for(int v=0;v<7;v++)if(hh[i]>>v&1)ad(d+21,7*i+v);}if(k>4)ok=false;for(int j=0;j<d;j++)if(ma[d]>>j&1)ad(21+d,21+j);st.emplace_back(-10*pc(ma[d])-k,d);}
 if(!ok)continue;++low[e];sort(st.begin(),st.end());for(auto [v,d]:st)if(!go(21+d)){ok=false;cout<<"NO "<<p<<" "<<q<<" "<<e;for(int u:ma)cout<<" "<<u;cout<<" "<<d<<"\n";break;}if(ok)++yes[e];
 if((tot[0]+tot[1]+tot[2]+tot[3])%1000==0)cerr<<"step "<<tot[0]+tot[1]+tot[2]+tot[3]<<"\n";
 }for(int i=0;i<4;i++)cerr<<i<<" "<<tot[i]<<" "<<low[i]<<" "<<yes[i]<<"\n";cerr<<"dfs "<<calls<<" match "<<mcalls<<"\n";}
