#include<bits/stdc++.h>
using namespace std;using u=uint64_t;using G=array<u,33>;int pc(u x){return __builtin_popcountll(x);}int ix(u x){return __builtin_ctzll(x);}int lim;int tIndex;ofstream out;
struct Base{G g{};u P[2]={3|(31<<4),3|(31<<14)},N[2]={12|(31<<9),12|(31<<19)},S[2],W[2]{};vector<u> ls;
void start(){u can[24]{};vector<u>v[2];for(int t=0;t<2;t++){S[t]=P[t]|N[t];for(int i=0;i<24;i++)if(!(S[t]>>i&1)&&!(g[i]&S[t]))W[t]|=1ull<<i;v[t]={0};for(u a=P[t];a;a&=a-1)for(u b=N[t];b;b&=b-1)v[t].push_back((a&-a)|(b&-b));}
 for(int i=0;i<24;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])>=2-int(g[i]>>j&1))can[i]|=1ull<<j,can[j]|=1ull<<i;
 int vW=5*pc(W[0]&S[1])/2;
 for(u a:v[0])for(u b:v[1]){if((a^b)&15)continue;u x=a|b;if((!a&&!b&&pc(W[0]&W[1])>=vW)||pc(W[0]&x)>(a?3:0)||pc(W[1]&x)>(b?3:0))continue;bool ok=true;for(u y=x;y;y&=y-1)if(can[ix(y)]&x)ok=false;for(int i=0;i<24;i++)if(pc(x&g[i])>2-int(x>>i&1))ok=false;if(ok)ls.push_back(x);}
}};
struct T{Base*b;int k,j,np,m;long long nodes=0,found=0,goal;u p,n,xx[10]{},adj[10]{},HP,HN,H;G g;vector<u> cand[10];int ord[10];bool hard;
void prep(){HP=p|(((1ull<<np)-1)<<24);HN=n|((((1ull<<m)-1)^((1ull<<np)-1))<<24);H=HP|HN;g=b->g;
 for(int z=0;z<m;z++){g[24+z]=(adj[z]<<24)|xx[z];for(u y=xx[z];y;y&=y-1)g[ix(y)]|=1ull<<(24+z);ord[z]=z;for(u mask:b->ls)if((mask&(p|n))==xx[z])cand[z].push_back(mask&~(p|n));}
 sort(ord,ord+m,[&](int x,int y){return cand[x].size()<cand[y].size();});}
bool valid(bool final){int sz=24+m;for(int i=0;i<sz;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])>2-int(g[i]>>j&1))return false;
 for(int i=0;i<24;i++)if(!((p|n)>>i&1)){int x=pc(g[i]&HP),y=pc(g[i]&HN);if(max(x,y)>1||(final&&x!=y))return false;}
 if(final){u S[3]={b->S[0],b->S[1],H},P[3]={b->P[0],b->P[1],HP},W[3]={};for(int k=0;k<3;k++)for(int i=0;i<sz;i++)if(!(S[k]>>i&1)&&!(g[i]&S[k]))W[k]|=1ull<<i;for(int k=0;k<3;k++){for(int i=0;i<sz;i++)if(pc(g[i]&W[k])>(((W[k]|S[k])>>i&1)?0:3))return false;for(int j=0;j<k;j++){int u=pc(W[k]&S[j]);if(u!=pc(W[j]&S[k])||u!=2*pc(W[k]&P[j])||u!=2*pc(W[j]&P[k])||u>2||2*pc(W[k]&W[j])>5*u)return false;}}}return true;}
void go(int idx){nodes++;if(idx==m){if(valid(true)){found++;int sz=24+m;uint32_t hd[10]={(uint32_t)k,(uint32_t)j,(uint32_t)tIndex,(uint32_t)sz,(uint32_t)b->P[0],(uint32_t)b->N[0],(uint32_t)b->P[1],(uint32_t)b->N[1],(uint32_t)HP,(uint32_t)HN};out.write((char*)hd,sizeof(hd));for(int r=0;r<sz;r++){uint32_t row=g[r];out.write((char*)&row,4);}}return;}int z=ord[idx];for(u y:cand[z]){g[24+z]|=y;for(u v=y;v;v&=v-1)g[ix(v)]|=1ull<<(24+z);if(valid(false))go(idx+1);g[24+z]&=~y;for(u v=y;v;v&=v-1)g[ix(v)]&=~(1ull<<(24+z));}}
};
int main(int ac,char**av){lim=ac>1?atoi(av[1]):188;int start=ac>2?atoi(av[2]):0;int goal=INT_MAX;out.open("fn6positri.raw",ios::binary);
 ifstream fg("fn6ff.boards");vector<Base>B;int q;while(fg>>q){Base b;for(int i=0;i<24;i++)fg>>b.g[i];b.start();B.push_back(b);}
 ifstream tint("fn6ptraces.bin.txt");int k,j;u p,n;int np,m;map<pair<int,int>,int>alive;long long vis=0,cnt=0;
 while(tint>>k>>j>>p>>n>>np>>m){T s;s.k=k;s.j=j;s.p=p;s.n=n;s.np=np;s.m=m;s.goal=goal;for(int i=0;i<m;i++)tint>>s.xx[i];for(int i=0;i<m;i++)tint>>s.adj[i];if(k<start||k>=lim)continue;s.b=&B[k];auto ky=make_pair(k,j);cnt++;tIndex=cnt;s.prep();if(s.valid(false))s.go(0);alive[ky]+=s.found;vis+=s.nodes;}
 int ok=0;for(auto&[k,g]:alive){if(g)ok++;cout<<k.first<<" "<<k.second<<" "<<g<<"\n";}
 cerr<<"templates "<<cnt<<" marked cases "<<alive.size()<<" surviving "<<ok<<" nodes "<<vis<<"\n";}
