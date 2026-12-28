#define main wiresmain
#include "wires.cpp"
#undef main
using Tup=array<int,12>;using W=list<int>;using G=array<int,36>;
vector<G> group(){vector<G>gs;array<int,3>p={0,1,2};do{array<int,3>q={0,1,2};do{for(int w=0;w<2;w++)for(int a=0;a<2;a++)for(int b=0;b<2;b++){G x;for(int i=0;i<6;i++)for(int j=0;j<6;j++){int u=3*(a^(i/3))+p[i%3],v=3*(b^(j/3))+q[j%3];x[6*i+j]=w?6*v+u:6*u+v;}gs.push_back(x);}}while(next_permutation(q.begin(),q.end()));}while(next_permutation(p.begin(),p.end()));return gs;}
int E0[1296][12],E1[1296][12];
void load(){for(int t=0;t<1296;t++){int m=t/216,n=t/36%6,e=t/6%6,f=t%6;for(int i=0;i<3;i++){int l=E0[t][i]=3+par[m][i];E0[t][l]=i;l=E0[t][6+i]=9+par[n][i];E0[t][l]=6+i;l=E1[t][i]=9+par[e][i];E1[t][l]=i;l=E1[t][3+i]=6+par[f][i];E1[t][l]=3+i;}}}
int encode(const Tup&p,int t){int w[4][3];for(int i=0;i<12;i++){int x=p[i],y=p[E0[t][i]],z=p[E1[t][i]];if(x<3){w[0][x]=y-3;w[2][x]=z-9;}if(x>=6&&x<9)w[1][x-6]=y-9;if(x>=3&&x<6)w[3][x-3]=z-6;}int res=0;for(auto&v:w){int k=0;while(k<6&&!equal(v,v+3,par[k]))k++;assert(k<6);res=res*6+k;}return res;}
int main(int ac,char**av){ini();load();auto gs=group();ll u,v,intot=0,tot=0;int key,n0,n1,ct=0,mi=0;map<int,int>dist,orbs;
while(cin>>key>>u>>v>>n0){vector<int>W[2],lmap[2];W[0].resize(n0);for(auto&x:W[0])cin>>x;cin>>n1;W[1].resize(n1);for(auto&x:W[1])cin>>x;
 int role[2][36],side[2][36];int tip[2][12],ord[2][4]{};for(int s=0;s<2;s++)for(int i=0;i<36;i++)if((s?v:u)>>i&1){int q=2*(i/18)+(i%6)/3,k=min(q,3-q),r=6*s+(q>1?3:0)+ord[s][q]++;role[s][i]=r;side[s][i]=k;tip[k][r]=i;}
 for(int k=0;k<2;k++){lmap[k].resize(1296,-1);for(int i=0;i<(int)W[k].size();i++)lmap[k][W[k][i]]=i;}
 struct A{bool sw;array<vector<int>,2> h;};vector<A> autos;
 for(auto&g:gs){ll uu=0,vv=0;for(int i=0;i<36;i++){if(u>>i&1)uu|=1ULL<<g[i];if(v>>i&1)vv|=1ULL<<g[i];}for(int ex=0;ex<2;ex++){if((ex?vv:uu)!=u||(ex?uu:vv)!=v)continue;
 A a;bool sw=0;for(int k=0;k<2;k++){Tup pm;int d=-1;for(int i=0;i<12;i++){int h=g[tip[k][i]],s=(i/6)^ex;pm[i]=role[s][h];if(i==0)d=side[s][h];assert(d==side[s][h]);}if(!k)sw=d;else assert(d==!sw);for(int t:W[k]){int s=encode(pm,t);assert(lmap[d][s]>=0);a.h[k].push_back(lmap[d][s]);}}
 a.sw=sw;autos.push_back(a);
 }}
 dist[autos.size()]++;vector<unsigned char>seen(n0*n1);int local=0;
 for(int i=0;i<n0;i++)for(int j=0;j<n1;j++){int z=i*n1+j;if(seen[z])continue;int m=0;for(auto&a:autos){int x=a.h[0][i],y=a.h[1][j];if(a.sw)swap(x,y);if(!seen[x*n1+y]){seen[x*n1+y]=1;m++;}}orbs[m]++;assert(m);local++;if(ac>1)cout<<key<<" "<<u<<" "<<v<<" "<<W[0][i]<<" "<<W[1][j]<<" "<<m<<"\n";}ct++;intot+=ll(n0)*n1;tot+=local;if(key==0)mi+=local;
}
cerr<<"exact colored physical orbit normal forms "<<intot<<" -> "<<tot<<" on "<<ct<<" charts; key0 "<<mi<<"\n";for(auto [t,x]:dist)cerr<<t<<":"<<x<<" ";cerr<<"\n";for(auto[t,x]:orbs)cerr<<t<<":"<<x<<" ";cerr<<"\n";}
