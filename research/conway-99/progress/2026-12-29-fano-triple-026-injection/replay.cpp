#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <set>
#include <cmath>
#include <climits>
using namespace std; using U=uint64_t;
using G=array<U,42>;int bit(U x){return __builtin_popcountll(x);} U tag(int i){return 1ULL<<i;}
using Mat=array<unsigned char,7>;
vector<Mat> all; int pts[9][2][7];U shore[9][2],ban[42];int ss[42][9],owned[42];G mandatory; long long nodes,leaves;
vector<Mat> opts[9]; long long nprice=0,ntest=0,minneg=LLONG_MAX;
int M0[42][42],h6[5][5]={{42,21,21,-21,-21},{21,49,28,-28,-21},{21,28,49,-28,-21},{-21,-28,-28,49,21},{-21,-21,-21,21,42}};
void prep(){
 for(int i=0;i<5;i++)for(int j=0;j<5;j++){long long t=0;
 for(int p=0;p<42;p++)for(int k=0;k<5;k++)t+=ss[p][i]*ss[p][k]*h6[k][j];assert(t==(i==j?378:0));}
 for(int a=0;a<42;a++)for(int b=0;b<42;b++){int v=6+162*(a==b);for(int i=0;i<5;i++)for(int j=0;j<5;j++)v-=ss[a][i]*h6[i][j]*ss[b][j];assert(v>=-2000&&v<=2000);M0[a][b]=v;}
}
bool negative(const G&g){
 ntest++;int M[42][42];for(int i=0;i<42;i++)for(int j=0;j<42;j++)M[i][j]=M0[i][j]-54*int(g[i]>>j&1);
 for(int seed=0;seed<3;seed++){
  double x[42],z[42];for(int i=0;i<42;i++)x[i]=seed==0?1:1+(i*(1+seed)%7);
  for(int it=0;it<110;it++){
   double mx=0;for(int i=0;i<42;i++){double t=480*x[i];for(int j=0;j<42;j++)t-=M[i][j]*x[j];z[i]=max(0.,t);mx=max(mx,z[i]);}if(!isfinite(mx)||mx<=0)break;
   for(int i=0;i<42;i++)x[i]=z[i]/mx;
   if(it==7||it==18||it==48||it==109){
    int v[42];bool good=true;for(int i=0;i<42;i++){if(!isfinite(x[i])||x[i]<0||x[i]>1){good=false;break;}v[i]=int(64*x[i]+0.5);assert(v[i]>=0&&v[i]<=64);}if(!good)break;
    long long q=0;for(int i=0;i<42;i++)for(int j=0;j<42;j++)q+=1LL*v[i]*M[i][j]*v[j];
    if(q<0){nprice++;minneg=min(minneg,-q);return true;}
   }
  }
 }return false;
}

bool valid(const G&g){
 int total=0;for(U row:g)total+=bit(row);if(9*total>2898)return false;
 for(int i=0;i<42;i++){
   if(bit(g[i])>14|| (g[i]&ban[i]))return false;
   for(int k=0;k<6;k++)if(!ss[i][k]&&(bit(g[i]&shore[k][0])>1||bit(g[i]&shore[k][1])>1))return false;
   for(int j=i+1;j<42;j++){U z=g[i]&g[j]; if(bit(z)>2-!!(g[i]&tag(j)))return false;}
 }
 return true;
}
void add(G&g,const Mat&m,int k){
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(m[i]>>j&1){int a=pts[k][0][i],b=pts[k][1][j];g[a]|=tag(b);g[b]|=tag(a);}
}
bool close(G&g, int used) {
 G nope{};for(int a=0;a<42;a++){nope[a]=ban[a]|tag(a);for(int k=0;k<6;k++)if(used>>k&1&&ss[a][k])nope[a]|=shore[k][ss[a][k]>0?1:0]&~g[a];}
 bool change=true;
 while(change){change=false;
   for(int a=0;a<42;a++)for(int b=a+1;b<42;b++){
    U st=g[a]&g[b];int c=bit(st),adj=(g[a]>>b)&1;
    if(c>2-adj)return false;
    if(c==2&&!adj){nope[a]|=tag(b);nope[b]|=tag(a);}
    if(c==2-adj){nope[a]|=g[b]&~st;nope[b]|=g[a]&~st;}
   }
   for(int a=0;a<42;a++){
     for(int k=0;k<6;k++)if(!ss[a][k]){
      int ca[2]={bit(g[a]&shore[k][0]),bit(g[a]&shore[k][1])};if(ca[0]>1||ca[1]>1)return false;
      for(int t=0;t<2;t++)if(ca[t])nope[a]|=shore[k][t]&~g[a];
     }
   }
   for(int a=0;a<42;a++){U z=nope[a];while(z){int b=__builtin_ctzll(z);z&=z-1;nope[b]|=tag(a);}}
   for(int a=0;a<42;a++){
    if(g[a]&nope[a])return false;
    for(int k=0;k<6;k++)for(int t=0;t<2;t++){
     int curr=bit(g[a]&shore[k][t]),need=ss[a][k]?(ss[a][k]==(t?-1:1)?0:4):(g[a]&shore[k][1-t]?1:0);
     if(curr>=need)continue;
     U good=shore[k][t]&~(g[a]|nope[a]);
     if(bit(good)<need-curr)return false;
     if(bit(good)==need-curr)while(good){int b=__builtin_ctzll(good);good&=good-1;g[a]|=tag(b);g[b]|=tag(a);change=true;}
    }
   }
 }
 return valid(g);
}
vector<Mat> allm(){
 array<int,7> p={1,2,3,4,5,6,7},q;
 set<array<unsigned char,7>> orbit;vector<Mat> ans;
 do{
  array<unsigned char,7> cols;for(int j=0;j<7;j++){int x=0;for(int i=0;i<7;i++)if(bit(p[i]&(j+1))&1)x|=1<<i;cols[j]=x;}sort(cols.begin(),cols.end());if(!orbit.insert(cols).second)continue;
  do{Mat m={};for(int i=0;i<7;i++)for(int j=0;j<7;j++)m[i]|=(cols[j]>>i&1)<<j;ans.push_back(m);}while(next_permutation(cols.begin(),cols.end()));
 }while(next_permutation(p.begin(),p.end()));
 assert(orbit.size()==30&&ans.size()==151200);return ans;
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);all=allm();int id;
 while(cin>>id){
  for(auto& row:ss)fill(begin(row),end(row),0);fill(begin(owned),end(owned),0);fill(begin(ban),end(ban),0);mandatory={};
  for(int k=0;k<6;k++)for(int t=0;t<2;t++){shore[k][t]=0;opts[k].clear();for(int i=0;i<7;i++){int a;cin>>a;assert(a>=0&&a<42);pts[k][t][i]=a;ss[a][k]=t?-1:1;owned[a]|=1<<k;shore[k][t]|=tag(a);}}
  for(int i=0;i<42;i++)for(int j=i+1;j<42;j++){bool same=false;for(int k=0;k<6;k++)if(ss[i][k]*ss[j][k]==1)same=true;bool edge=!same&&bit(owned[i]&owned[j])>=2;
    if(same){ban[i]|=tag(j);ban[j]|=tag(i);}if(edge){mandatory[i]|=tag(j);mandatory[j]|=tag(i);}
  }
  assert(id==0||id==4);nprice=ntest=0;minneg=LLONG_MAX;if(id==4)prep();if(!close(mandatory,0)){cout<<id<<" base-zero\n";continue;}
  for(int k=0;k<6;k++){Mat demand{},block{};for(int i=0;i<7;i++)for(int j=0;j<7;j++){
    int a=pts[k][0][i],b=pts[k][1][j];
    if(mandatory[a]&tag(b))demand[i]|=1<<j; if(ban[a]&tag(b))block[i]|=1<<j;
  }
  for(const auto&m:all){bool ok=true;for(int i=0;i<7;i++)if((m[i]&demand[i])!=demand[i]||(m[i]&block[i])){ok=false;break;} if(!ok)continue;auto v=mandatory;add(v,m,k);if(close(v,1<<k))opts[k].push_back(m);}
  }
  int usedPrefix[10]={};vector<int> order={0,1,2,3,4,5};sort(order.begin(),order.end(),[&](int a,int b){return opts[a].size()<opts[b].size();});
  // First-core only: any two sites with the same six signed roles can be
  // interchanged in this labelled mother; extend a row/column transposition
  // by the identity on the other 40 sites. Select one orbit representative.
  int k0=order[0];set<Mat> keep,seen;
  for(const auto &m:opts[k0])if(!seen.count(m)){
    keep.insert(m);seen.insert(m);vector<Mat> work={m};
    for(size_t it=0;it<work.size();it++){const Mat cur=work[it];
     for(int t=0;t<2;t++)for(int i=0;i<7;i++)for(int j=0;j<i;j++){
       int a=pts[k0][t][i],b=pts[k0][t][j];
       if(!equal(ss[a],ss[a]+6,ss[b]))continue;
       Mat u=cur;if(!t)swap(u[i],u[j]);else for(auto &v:u){int z=((v>>i)^(v>>j))&1;v^=(z<<i)|(z<<j);}
       if(seen.insert(u).second)work.push_back(u);
     }
    }
  }
  assert(seen.size()==opts[k0].size());opts[k0].assign(keep.begin(),keep.end());
  for(int v=0;v<6;v++)usedPrefix[v+1]=usedPrefix[v]|(1<<order[v]);nodes=leaves=0;
  auto dfs=[&](auto&& self,int d,const G&g)->void{
   nodes++;if(id==4&&d>=5&&negative(g))return;if(d==6){leaves++;for(U v:g)cout<<v<<' ';cout<<endl;return;}
   const int k=order[d];for(const auto&m:opts[k]){
    bool compat=true;for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(!(m[a]>>b&1)&&(g[pts[k][0][a]]&tag(pts[k][1][b])))compat=false;if(!compat)continue;auto h=g;add(h,m,k);if(close(h,usedPrefix[d+1])) self(self,d+1,h);if(leaves)break;
   }
  };
  dfs(dfs,0,mandatory);cout<<id<<" daughters";for(int k:order)cout<<" "<<opts[k].size();cout<<" dfs "<<nodes<<" "<<leaves<<" prices "<<nprice<<"/"<<ntest<<" mingap "<<minneg<<endl;
 }
}
