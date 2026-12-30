#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
const int p=65521,n=27;using vct=array<int,n>;using mat=array<vct,n>;using LL=long long;
int norm(LL x){x%=p;return x<0?x+p:x;}
int pw(int x,int s){int y=1;while(s){if(s&1)y=norm(LL(y)*x);x=norm(LL(x)*x);s/=2;}return y;}
int bits(unsigned x){return __builtin_popcount(x);}
mat inverse(mat a){
 mat b{};for(int i=0;i<n;i++)b[i][i]=1;
 for(int j=0;j<n;j++){int k=j;while(k<n&&!norm(a[k][j]))k++;assert(k<n);swap(a[k],a[j]);swap(b[k],b[j]);int t=pw(norm(a[j][j]),p-2);assert(norm(LL(t)*a[j][j])==1);
 for(int i=0;i<n;i++){a[j][i]=norm(LL(a[j][i])*t);b[j][i]=norm(LL(b[j][i])*t);}
 for(int h=0;h<n;h++)if(h!=j){t=a[h][j];for(int i=0;i<n;i++){a[h][i]=norm(a[h][i]-LL(t)*a[j][i]);b[h][i]=norm(b[h][i]-LL(t)*b[j][i]);}}
 }return b;
}
struct row{int h,mask,f,g;vct v,w;};
LL dot(const vct&a,const vct&b){LL r=0;for(int i=0;i<n;i++)r+=LL(a[i])*b[i];return r;}
int main(){
 set<int>mass;int nm;cin>>nm;for(int j=0,m;j<nm;j++){cin>>m;mass.insert(m);}assert(mass.size()==517);
 for(int i=2;i*i<=p;i++)assert(p%i);
 uint64_t label;int diagrams=0,free0=0,raw=0,allowed=0,candidates=0,sumPairs=0,globMax=0;
 while(cin>>label){++diagrams;int a[8]{},b[8]{};mat B{};for(int i=0;i<25;i++)for(int j=0;j<25;j++)B[i][j]=(i==j?28:1);
 for(int i=0;i<8;i++){a[i]=label>>(8*(7-i))&255;assert(bits(a[i])==3);for(int j=0;j<8;j++)if(a[i]>>j&1){B[i][8+j]=B[8+j][i]=-8;b[j]|=1<<i;}}
 for(int j=0;j<8;j++)assert(bits(b[j])==3);
 B[23][25]=B[25][23]=B[21][26]=B[26][21]=63;
 B[24][25]=B[25][24]=B[22][26]=B[26][22]=-63;
 B[25][25]=B[26][26]=882;B[25][26]=B[26][25]=252;
 mat Q=inverse(B);int inf[7]{};for(int h=1;h<=6;h++)inf[h]=pw(9*h*h,p-2);
 bool nogr[256]{},nogc[256]{};
 for(int m=0;m<256;m++)for(int i=0;i<8;i++)for(int j=0;j<i;j++)if((m>>i&1)&&(m>>j&1)){
  if(bits(a[i]&a[j])>=2)nogr[m]=true;if(bits(b[i]&b[j])>=2)nogc[m]=true;
 }
 map<int,vector<row>> by;int one=0,active=0,all=0;
 for(int iso=0;iso<512;iso++)for(int f=-1;f<=1;f++)for(int g=-1;g<=1;g++){
  int er=(f?0:3)-bits(iso&127),ec=(g?0:3)-bits(iso&415);
  if(er<0||ec<0)continue;
  for(int r=0;r<256;r++)if(bits(r)==er)for(int c=0;c<256;c++)if(bits(c)==ec){
   all++;if(nogr[r]||nogc[c])continue;int ok=1;for(int i=0;i<8;i++)
   if(bits(a[i]&c)>2-(r>>i&1)||bits(b[i]&r)>2-(c>>i&1))ok=0;
   if(!ok)continue;active++;
   row x{};x.h=er+ec;x.mask=r|(c<<8)|(iso<<16);x.f=f;x.g=g;for(int i=0;i<25;i++)x.v[i]=1-9*(x.mask>>i&1);x.v[25]=63*f;x.v[26]=63*g;
   for(int i=0;i<n;i++)x.w[i]=norm(dot(Q[i],x.v));
   int z=norm(28-dot(x.v,x.w));
   if(!x.h){assert(z);continue;}
   int m=norm(128LL*z*inf[x.h]);if(mass.count(m)){by[m].push_back(x);one++;}
  }
 }assert(all==26019);
 int pair=0,lmax=one?1:0;
 for(auto& e:by){int m=e.first;auto& v=e.second;int k=v.size();vector<vector<int>> nb(k,vector<int>(k));
  for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(bits(v[i].mask&v[j].mask)<=2&&norm(128*(1-dot(v[i].v,v[j].w))-9LL*m*v[i].h*v[j].h)==0){nb[i][j]=1;pair++;}
  auto dfs=[&](auto&&self,int d,vector<int> cur)->void{
   lmax=max(lmax,d);assert(d<5);while(!cur.empty()){int i=cur.back();cur.pop_back();vector<int> z;for(int j:cur)if(nb[i][j])z.push_back(j);if(nb[i][i])z.push_back(i);self(self,d+1,z);}
  };vector<int> cur;for(int i=0;i<k;i++)cur.push_back(i);dfs(dfs,0,cur);
 }
 raw+=all;allowed+=active;candidates+=one;sumPairs+=pair;globMax=max(globMax,lmax);
 cout<<diagrams<<" "<<label<<" "<<active<<" "<<one<<" "<<pair<<" "<<lmax<<"\n";
 }
 assert(diagrams==25);
 cout<<"PASS connected: "<<raw<<" raw, "<<allowed<<" necessary, "<<candidates<<" single, "<<sumPairs<<" ordered pair, max "<<globMax<<"\n";
}
