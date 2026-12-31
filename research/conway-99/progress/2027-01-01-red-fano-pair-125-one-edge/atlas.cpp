#include <bits/stdc++.h>
using namespace std;
using u32=uint32_t;using G=array<u32,27>;int ix(int side,int vertex){return side&&vertex?vertex+13:vertex;}
int pc(u32 x){return __builtin_popcount(x);} int par(int x){return pc(x)&1;}
G init{};vector<int>bm;vector<array<int,7>>pg,ng;long long cnt[5],raw,outs;vector<array<int,27>>sch;
bool add(G&g,int a,int b){if(a==b||(g[a]>>b&1)||pc(g[a]&g[b])>1)return false;for(auto [u,v]:{pair<int,int>(a,b),pair<int,int>(b,a)}){for(u32 w=g[u];w;w&=w-1){int t=__builtin_ctz(w);if(pc(g[t]&g[v])>=2-int((g[t]>>v)&1))return false;}}g[a]|=1u<<b;g[b]|=1u<<a;return true;}
vector<array<int,27>> make(int a,int b){vector<array<int,27>>ans;for(int u=0;u<(int)pg.size();u++)for(int v=0;v<(int)pg.size();v++)for(int sw=0;sw<=(a==b);sw++){
int v1=0,v2=0;for(int j=0;j<7;j++){if(a>>j&1)v1|=1<<pg[u][j];if(b>>j&1)v2|=1<<pg[v][j];}if(v1!=a||v2!=b)continue;array<int,27>t{};for(int k=0;k<2;k++)for(int j=0;j<7;j++){int m=k?v:u;t[ix(k,j)]=ix(k^sw,pg[m][j]);t[ix(k,7+j)]=ix(k^sw,7+ng[m][j]);}ans.push_back(t);}return ans;}
// Canonicalize only edges off the two original roots. Compare the sorted list of all new edges.
using Key=array<int,16>;set<Key>seen;vector<pair<int,int>>newed;
Key label(const array<int,27>&t){Key k{};int p=0;for(auto [i,j]:newed){int a=t[i],b=t[j];if(a>b)swap(a,b);k[p++]=a*27+b;}assert(p==16);sort(k.begin(),k.end());return k;}
void scan(G&g,vector<pair<vector<int>,vector<int>>>&D,int k){cnt[k]++;if(k==4){raw++;auto best=label(sch[0]);for(auto&t:sch)best=min(best,label(t));if(seen.insert(best).second){outs++;for(int x:best)cout<<x<<" ";cout<<"\n";}return;}auto &a=D[k].first,&b=D[k].second;function<void(int,int)>rec=[&](int pos,int mask){if(pos==(int)a.size()){scan(g,D,k+1);return;}for(int y=0;y<(int)b.size();y++)if(!(mask>>y&1)&&add(g,a[pos],b[y])){newed.emplace_back(a[pos],b[y]);rec(pos+1,mask|(1<<y));newed.pop_back();g[a[pos]]^=1u<<b[y];g[b[y]]^=1u<<a[pos];}};rec(0,0);}
int main(){for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){int basis[]={a,b,c};array<int,7>p{},n{};int sz=0;for(int x=1;x<8;x++){int y=0;for(int j=0;j<3;j++)if(x>>j&1)y^=basis[j];p[x-1]=y-1;if(y)sz|=1<<y;}if(pc(sz)!=7||p[0]!=0)continue;for(int h=0;h<7;h++){int found=0;for(int j=0;j<7;j++){bool ok=true;for(int i=0;i<7;i++)ok&=par((i+1)&(h+1))==par((p[i]+1)&(j+1));if(ok){n[h]=j;found++;}}assert(found==1);}pg.push_back(p);ng.push_back(n);}assert(pg.size()==24);
for(int S=0;S<128;S++)if(!(S&1)&&pc(S)==3){int low=S;for(auto&p:pg){int m=0;for(int j=0;j<7;j++)if(S>>j&1)m|=1<<p[j];low=min(low,m);}if(low==S)bm.push_back(S);}
for(int k=0;k<2;k++)for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(par((i+1)&(j+1))){int u=ix(k,i),v=ix(k,j+7);init[u]|=1u<<v;init[v]|=1u<<u;}
for(auto a:bm)for(auto b:bm)if(a<=b){G g=init;vector<int>p[2],far[2],all[2];for(int j=1;j<7;j++)for(int k=0;k<2;k++)if(!((k?b:a)>>j&1))p[k].push_back(ix(k,j));for(int j=0;j<7;j++)for(int k=0;k<2;k++){all[k].push_back(ix(k,j+7));if(!par(1&(j+1)))far[k].push_back(ix(k,j+7));}
vector<pair<vector<int>,vector<int>>>D={{p[0],p[1]},{p[0],far[1]},{far[0],p[1]},{all[0],all[1]}};cerr<<a<<" "<<b<<"\n";seen.clear();memset(cnt,0,sizeof(cnt));raw=outs=0;sch=make(a,b);cout<<"B "<<a<<" "<<b<<"\n";scan(g,D,0);cerr<<"rows "<<a<<" "<<b<<" group "<<sch.size()<<" raw "<<raw<<" canon "<<outs<<" stages";for(int i=0;i<=4;i++)cerr<<" "<<cnt[i];cerr<<endl;}}
