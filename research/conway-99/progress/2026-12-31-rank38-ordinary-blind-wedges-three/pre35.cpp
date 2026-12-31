#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;using V=vector<int>;
int pc(U v){return __builtin_popcountll(v);}
template<class F>void each(U m,F f){while(m){int i=__builtin_ctzll(m);f(i);m&=m-1;}}
U K[58],a[25],h[8],nat[16];int j,t,p,cnt;
#include "realgram.inc"
#include "precopy.inc"

int trial(){
 fill(K,K+58,0);U known=(1u<<19)-1,near[6];for(int i=0;i<16;i++)K[i]=nat[i];for(int i=0;i<19;i++)K[16+i]=(a[i]&known)<<16;
 for(int i=0;i<8;i++){K[16+i]|=h[i];each(h[i],[&](int s){K[s]|=1ull<<(16+i);});}
 RG g[2];for(int k=0;k<2;k++)if(!g[k].init(35,k))return 1;
 vector<array<CopyR,2>> v[6];
 for(int u=0;u<6;u++){
 near[u]=(a[19+u]&known)<<16;
 for(int x=0;x<8;x++)for(int y=8;y<16;y++){U m=near[u]|1ull<<x|1ull<<y;bool ok=1;
 for(int i=0;i<35;i++)if(pc(K[i]&m)>2-int(m>>i&1)){ok=0;break;}
 if(!ok||!g[0].allowed(m)||!g[1].allowed(m))continue;
 array<CopyR,2> z;if(z[0].prepare(g[0],m)&&z[1].prepare(g[1],m))v[u].push_back(z);}
 if(v[u].empty())return 2;}
 for(int it=0;it<5;it++){bool change=0;for(int u=0;u<6;u++){int n=0;for(auto&x:v[u]){bool all=1;for(int w=0;w<6;w++)if(w!=u){int ed=a[19+u]>>(19+w)&1;bool any=0;for(auto &y:v[w]){
 if(pc(x[0].m&y[0].m)>2-ed||((x[0].zero&y[0].m||y[0].zero&x[0].m)&&ed))continue;
 bool ok=1;for(int k=0;k<2;k++){auto&A=x[k];auto&B=y[k];
 long long q=A.q0(g[k],B)+ed*A.scale*g[k].delta,c=A.cross(B,q);
 if(Q(c)*c>Q(A.norm)*B.norm){ok=0;break;}}
 if(ok){any=1;break;}}if(!any){all=0;break;}}
 if(all)v[u][n++]=x;
 }if(!n)return 3;if(n<(int)v[u].size())change=1;v[u].resize(n);}if(!change)break;}return 0;
}
int main(int ac,char**av){ios::sync_with_stdio(0);ifstream f("blinddecks.dat");for(U &x:nat)f>>x;int start=ac>1?atoi(av[1]):0,stop=ac>2?atoi(av[2]):INT_MAX;
 while(cin>>j>>t>>p){for(U&x:a)cin>>x;for(U&x:h)cin>>x;if(cnt>=stop)break;int i=cnt++;if(i<start)continue;cout<<i<<" "<<j<<" "<<p<<" "<<trial()<<"\n";if(i%250==0)cout.flush();}}

