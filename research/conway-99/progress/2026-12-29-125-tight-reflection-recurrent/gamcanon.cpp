#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U m){return __builtin_popcountll(m);}const int hx[10]={3,12,5,5,10,10,9,9,6,6};struct Mom{int id,mode,hp[3],exc,l[8],dest[8];};
struct Perm{array<int,4>x;array<int,10>h;};
vector<Perm>perms(int mode){vector<Perm>gg;array<int,4>x={0,1,2,3};do{bool good=true;for(int i=0;i<4;i++)if(x[i^1]!=(x[i]^1))good=false;if(!good)continue;
 for(int s=0;s<16;s++){Perm z;z.x=x;for(int h=0;h<10;h++){int u=0;for(int i=0;i<4;i++)if(hx[h]>>i&1)u|=1<<x[i];int i=find(hx,hx+10,u)-hx;z.h[h]=i+(h<2?0:((h%2)^(s>>(i/2-1)&1)));}
  if(mode==1&&min(z.h[0],z.h[1])!=0)continue;
  if(mode==2&&!(min(z.h[2],z.h[4])==2&&max(z.h[2],z.h[4])==4))continue;gg.push_back(z);
 }}while(next_permutation(x.begin(),x.end()));return gg;}
int main(){vector<array<int,25>> G;for(auto z:perms(0)){array<int,3>p={0,1,2};do{array<int,25> g;for(int i=0;i<4;i++){
 g[i]=z.x[i];g[17+i]=17+z.x[i];g[21+i]=21+z.x[i];}for(int i=0;i<10;i++)g[4+i]=4+z.h[i];for(int j=0;j<3;j++)g[14+j]=14+p[j];G.push_back(g);}while(next_permutation(p.begin(),p.end()));}string l;set<array<unsigned,25>> reps;
 while(getline(cin,l)){if(l.empty()||l[0]!='A')continue;istringstream is(l.substr(1));int ix;is>>ix;array<unsigned,25>a;for(auto&u:a)is>>hex>>u;array<unsigned,25>best;best.fill(~0u);
  for(auto&g:G){array<unsigned,25>b;for(int i=0;i<25;i++){unsigned x=0;for(unsigned w=a[i];w;w&=w-1)x|=1u<<g[__builtin_ctz(w)];b[g[i]]=x;}best=min(best,b);}reps.insert(best);
 }int k=0;for(auto &a:reps){cout<<k++;for(auto u:a)cout<<" "<<u;cout<<endl;}cerr<<"canonical representatives "<<reps.size()<<endl;}
