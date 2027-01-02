#include <bits/stdc++.h>
using namespace std;
int pc(int x){return __builtin_popcount(x);}using U=unsigned long long; struct V{U a,b;int w;bool operator<(V p)const{return tie(a,b,w)<tie(p.a,p.b,p.w);}};struct S{map<int,set<V>>vs;int q,r,s;set<int>v;};
vector<S> G;int Ma[14],cell[10],pos[7],T[7],oid[7],mask[7];long long N[9];bool fst=0;
bool ranker(int i,int j){return G[T[i]].v.size()<G[T[j]].v.size() || (G[T[i]].v.size()==G[T[j]].v.size() && i<j);}

U single=0;
long long psets=0,can=0,leaf=0;unsigned long long visits=0;
V vvchosen[7];ofstream rec("fit.dat");int mcase=-1;
bool follow(int m,U a,U b,int w){visits++;
 if(!m){leaf++;rec<<mcase;for(int i=0;i<7;i++)rec<<" "<<T[i]<<" "<<mask[i]<<" "<<vvchosen[i].a<<" "<<vvchosen[i].b<<" "<<vvchosen[i].w;rec<<endl;return true;}
 int best=0,ct=INT_MAX;vector<V>picks;
 for(int i=0;i<7;i++)if(m>>i&1){vector<V>vv;
 for(V v:G[T[i]].vs.at(mask[i])){if(((v.a&b)|(v.b&a)|(v.a&a&single))||w+v.w>15)continue;vv.push_back(v);if((int)vv.size()>=ct)break;}
 if(vv.empty())return false;
 if((int)vv.size()<ct){ct=vv.size();picks=move(vv);best=i;}}
 bool any=0;for(V v:picks){vvchosen[best]=v;if(follow(m^(1<<best),a|v.a,b|v.b|(a&v.a),w+v.w))any=1;}
 return any;
}
void go(int c){N[c]++;if(c==7){int bio[10]{};for(int i=0;i<7;i++)for(int x=0;x<10;x++)bio[x]+=mask[i]>>x&1;
 if(*min_element(bio,bio+10)<2||*max_element(bio,bio+10)>3)return;
 psets++;if(follow(127,0,0,0))can++;return;}
 int j=oid[c];for(int u:G[T[j]].v){bool ok=1;for(int k=0;k<c;k++){int i=oid[k];if(pc(mask[i]&u)!=1-(G[T[i]].q==G[T[j]].q)){ok=0;break;}if(T[i]==T[j]&&u<=mask[i]){ok=0;break;}}if(ok){mask[j]=u;go(c+1);if(fst&&N[7])return;}}}
int main(int argc,char**argv){
 int n,m;ifstream f("macro.in");f>>n>>m;G.resize(n);for(auto&g:G)f>>g.q>>g.r>>g.s;
 int adj[]={0,1,2,4},w=0;for(int j=0;j<7;j++){pos[j]=w;bool a=count(adj,adj+4,j);for(int l=0;l<2-a;l++)cell[w++]=j;}
 assert(w==10);int u0=3,u1=5,u2=6;vector<pair<int,int>>mate={{pos[u0],pos[u1]},{pos[u0]+1,pos[u2]},{pos[u1]+1,pos[u2]+1}};
 int t=0;for(int i=1;i<7;i++)for(int j=0;j<7;j++)if(count(adj,adj+4,(j-i+7)%7))single|=1ULL<<(7*(i-1)+j);for(int j:adj)mate.push_back({pos[j],10+t++});
 for(int z=0;z<7;z++)Ma[7+z]=-1;for(int j=0;j<4;j++)Ma[7+adj[j]]=10+j;
 ifstream ff("panels.txt");int k,u,v;while(ff>>k>>u>>v){int p[100];for(int&x:p)ff>>x;
 int q=31-__builtin_clz(v&127),r=k==2?14:31-__builtin_clz(u),s=k==2?14:31-__builtin_clz(v);
 auto i=find_if(G.begin(),G.end(),[&](S&a){return a.q==q&&a.r==r&&a.s==s;});assert(i!=G.end());
 for(int t=0;t<1024;t++)if(pc(t)==(k==2?4:3)){
  bool ok=1;for(int j=0;j<7;j++){int l=0;for(int x=0;x<10;x++)if(cell[x]==j)l+=t>>x&1;if(l!=p[2*j+1]){ok=0;break;}}
  int h=t|(k==2?0:1<<Ma[s]);for(auto [x,y]:mate)if(h>>x&h>>y&1)ok=0;
  if(ok){i->v.insert(t);V vv{0,0,p[98]+p[99]};for(int x=7;x<49;x++){int z=p[2*x]+p[2*x+1];assert(z<=2);
 if(z>0)vv.a|=1ULL<<(x-7);if(z==2)vv.b|=1ULL<<(x-7);}i->vs[t].insert(vv);}
 }}
 for(auto g:G)cerr<<g.q<<","<<g.r<<","<<g.s<<":"<<g.v.size()<<" ";cerr<<endl;
 for(int z=0;z<m;z++){for(int&x:T)f>>x;if(argc>1&&z<atoi(argv[1]))continue;if(argc>2&&z>=atoi(argv[2]))break;
 iota(oid,oid+7,0);sort(oid,oid+7,ranker);fill(N,N+9,0);mcase=z;psets=can=visits=leaf=0;go(0);cout<<z;for(int i=0;i<8;i++)cout<<" "<<N[i];cout<<" balanced "<<psets<<" fit "<<can<<" leaf "<<leaf<<" nodes "<<visits<<endl;
 }}
