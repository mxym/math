#include "rows.hpp"
#include <map>
#include <set>
#include <iostream>
#include <utility>
using Enc=uint64_t;using Perm=array<int,4>; using Triple=array<Enc,3>;
int pc(int x){return __builtin_popcount((unsigned)x);}int lb(int x){return __builtin_ctz((unsigned)x);}
Enc Eadd(int p,int q){return (Enc)1<<(4*(4*p+q));}
int digit(Enc x,int k){return (x>>(4*k))&15;}int ix(int c,int s,int x){return 8*c+4*s+x;}
struct Bag {array<int,8>w;Enc shore[2]={};Enc cross[2]={};};
struct Solver{
 int A[24],rem[24][24];bool allow[2][4][4][4];
 map<Triple,vector<array<int,16>>> memo[2];
 vector<Bag>B[3];Enc aim[3]={};vector<Perm> G;
 long long joint=0,proj=0,tables=0,unclosed=0,hist[104]={};
 bool legal(int w)const{
  for(int x=w;x;x&=x-1){int i=lb(x);for(int z=x&(x-1);z;z&=z-1)if(rem[i][lb(z)]<=0)return false;}
  for(int i=0;i<24;i++)if(pc(w&A[i])+((w>>i)&1)>2)return false;return true;
 }
 void bags(int k){
  int i=k,j=(i+1)%3;vector<int>P,N;
  for(int s:{0,1})for(int x=0;x<4;x++)for(int y=0;y<4;y++){
   int a=ix(i,s,x),b=ix(j,1-s,y);assert(rem[a][b]>=0&&rem[a][b]<=1);
   if(rem[a][b]) (s?N:P).push_back((1<<a)|(1<<b));
  }
  assert(P.size()==8&&N.size()==8);sort(N.begin(),N.end());
  do{
   Bag b={};int f[24][24]={};bool ok=true;
   for(int h=0;h<8&&ok;h++){
    int w=P[h]|N[h];b.w[h]=w;if(!legal(w)){ok=false;break;}
    for(int x=w;x;x&=x-1)for(int z=x&(x-1);z;z&=z-1){
     int a=lb(x),d=lb(z);if(++f[a][d]>rem[a][d])ok=false;
    }
    for(int t=0;t<h;t++)if(pc(w&b.w[t])>2)ok=false;
   }
   if(!ok)continue;
   for(int z=0;z<2;z++)for(int x=0;x<4;x++)for(int y=0;y<4;y++){
    int q=z?j:i;b.shore[z]+=Eadd(x,y)*f[ix(q,0,x)][ix(q,1,y)];
    int a=ix(i,z,x),d=ix(j,z,y);b.cross[z]+=Eadd(x,y)*(rem[a][d]-f[min(a,d)][max(a,d)]);
   }
   B[k].push_back(b);
  }while(next_permutation(N.begin(),N.end()));
 }
 vector<Enc> comps(Enc c,int cube){
  vector<Enc>out;
  for(auto &p:G){Enc h=0;bool ok=true;
   for(int x=0;x<4;x++)for(int y=0;y<4;y++){int n=digit(aim[cube],4*x+y)-digit(c,4*x+y)-int(p[x]==y);if(n<0)ok=false;else h+=Eadd(x,y)*n;}
   if(ok)out.push_back(h);
  }return out;
 }
 const vector<array<int,16>>& get(int s,Triple key){
  auto [it,ins]=memo[s].try_emplace(key);if(!ins)return it->second;
  auto &out=it->second;vector<int>ca[4];array<int,4>ord={0,1,2,3};array<int,16>y;for(int t=0;t<16;t++)y[t]=digit(key[1],t);
  for(int i=0;i<4;i++){
   int avail=0,target[8];
   for(int j=0;j<4;j++){target[j]=digit(key[0],4*i+j);target[4+j]=digit(key[2],4*j+i);}
   for(int j=0;j<4;j++)for(int k=0;k<4;k++)if(target[j]&&target[4+k]&&y[4*j+k]&&allow[s][i][j][k])avail|=1<<(4*j+k);
   for(int sub=avail;sub;sub=(sub-1)&avail)if(pc(sub)==4){
    bool ok=true;for(int j=0;j<4;j++)if(pc(sub&(15<<(4*j)))!=target[j]||pc(sub&(0x1111<<j))!=target[4+j])ok=false;
    if(ok)ca[i].push_back(sub);
   }
   if(ca[i].empty())return out;
  }
  sort(ord.begin(),ord.end(),[&](int u,int v){return ca[u].size()<ca[v].size();});
  array<int,16>tab;auto rec=[&](auto &self,int k)->void{
   if(k==4){out.push_back(tab);return;}
   int i=ord[k];for(auto sub:ca[i]){
    bool ok=true;for(int p=sub;p;p&=p-1)if(y[lb(p)]<=0)ok=false;
    if(!ok)continue;int v=0;for(int p=sub;p;p&=p-1){int l=lb(p);--y[l];tab[4*i+v++]=(1<<ix(0,s,i))|(1<<ix(1,s,l/4))|(1<<ix(2,s,l%4));}
    self(self,k+1);for(int p=sub;p;p&=p-1)y[lb(p)]++;
   }
  };rec(rec,0);return out;
 }
 void solve(const Bag&a,const Bag&b,const Bag&c){
  joint++;auto &pl=get(0,{a.cross[0],b.cross[0],c.cross[0]});if(pl.empty())return;
  auto &mi=get(1,{a.cross[1],b.cross[1],c.cross[1]});if(mi.empty())return;proj++;
  int ws[68],n=0;for(auto p:{&a,&b,&c})for(int w:p->w)ws[n++]=w;assert(n==24);
  for(int i=0;i<3;i++)for(int x=0;x<4;x++)for(int y=0;y<4;y++){
   int u=ix(i,0,x),v=ix(i,1,y),z=rem[u][v];for(int l=0;l<24;l++)if((ws[l]>>u&1)&&(ws[l]>>v&1))z--;
   assert(z==0||z==1);if(z)ws[n++]=(1<<u)|(1<<v);
  }
  assert(n==36);
  for(auto &p:pl)for(auto &m:mi){
   copy(p.begin(),p.end(),ws+36);copy(m.begin(),m.end(),ws+52);tables++;
   Model M;int ans=M.test(A,ws,20000);
   if(ans<=0||ans==100){if(ans!=-2&&ans!=-3){unclosed++;if(unclosed<4){cerr<<"INCONCLUSIVE rectangle: "<<ans<<"\n";}}}
   hist[ans+3]++;
  }
 }
 void mainrun(int i){
  Perm p={0,1,2,3};do{G.push_back(p);}while(next_permutation(p.begin(),p.end()));
  for(int x=0;x<24;x++)for(int y=0;y<24;y++)rem[x][y]=(x==y)?14-pc(A[x]):2-((A[x]>>y)&1)-pc(A[x]&A[y]);
  for(int c=0;c<3;c++)for(int x=0;x<4;x++)for(int y=0;y<4;y++)aim[c]+=Eadd(x,y)*rem[ix(c,0,x)][ix(c,1,y)];
  for(int s=0;s<2;s++)for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int z=0;z<4;z++)allow[s][x][y][z]=legal((1<<ix(0,s,x))|(1<<ix(1,s,y))|(1<<ix(2,s,z)));
  for(int k=0;k<3;k++)bags(k);
  map<Enc,vector<int>>byB;map<pair<Enc,Enc>,vector<int>>byC;
  for(int j=0;j<(int)B[1].size();j++)byB[B[1][j].shore[0]].push_back(j);
  for(int j=0;j<(int)B[2].size();j++)byC[{B[2][j].shore[0],B[2][j].shore[1]}].push_back(j);
  map<Enc,vector<Enc>>c0,c2;map<Enc,vector<int>>c1;
  for(auto&a:B[0]){auto x=a.shore[0],y=a.shore[1];if(!c0.count(x))c0[x]=comps(x,0);if(!c1.count(y)){auto &z=c1[y];for(auto c:comps(y,1)){auto it=byB.find(c);if(it!=byB.end())z.insert(z.end(),it->second.begin(),it->second.end());}}}
  for(auto&b:B[1]){auto x=b.shore[1];if(!c2.count(x))c2[x]=comps(x,2);}
  for(auto&a:B[0])for(auto j:c1[a.shore[1]]){auto&b=B[1][j];for(auto l:c2[b.shore[1]])for(auto r:c0[a.shore[0]]){auto it=byC.find({l,r});if(it!=byC.end())for(auto k:it->second)solve(a,b,B[2][k]);}}
  long long overlap=hist[1]+hist[0]; cout<<i<<" | "<<B[0].size()<<" "<<B[1].size()<<" "<<B[2].size()<<" | "<<joint<<" "<<proj<<" "<<tables<<" "<<unclosed<<" "<<overlap<<endl; if(unclosed) exit(3);
 }
};
int main(){int i;while(cin>>i){Solver s;for(int&v:s.A)cin>>v;s.mainrun(i);}return 0;}
