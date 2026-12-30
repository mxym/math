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
struct row{int h,mask,f,g,z;vct v,w;};
LL dot(const vct&a,const vct&b){LL r=0;for(int i=0;i<n;i++)r+=LL(a[i])*b[i];return r;}
int main(){
 set<int>mass;int nm;cin>>nm;for(int j=0,m;j<nm;j++){cin>>m;mass.insert(m);}assert(mass.size()==nm && nm==415 && *mass.begin()>0 && *mass.rbegin()<p);vector<int> ms(mass.begin(),mass.end()); int idx[p];fill(idx,idx+p,-1);for(int i=0;i<nm;i++)idx[ms[i]]=i; static int iv[p];iv[1]=1;for(int a=2;a<p;a++)iv[a]=norm(p-LL(p/a)*iv[p%a]);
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
 vector<row> vv;int one=0,active=0,all=0;
 for(int iso=0;iso<512;iso++)for(int f=-1;f<=1;f++)for(int g=-1;g<=1;g++){
  int er=(f?0:3)-bits(iso&127),ec=(g?0:3)-bits(iso&415);
  if(er<0||ec<0)continue;
  for(int r=0;r<256;r++)if(bits(r)==er)for(int c=0;c<256;c++)if(bits(c)==ec){
   all++;if(nogr[r]||nogc[c])continue;int ok=1;for(int i=0;i<8;i++)
   if(bits(a[i]&c)>2-(r>>i&1)||bits(b[i]&r)>2-(c>>i&1))ok=0;
   if(!ok)continue;active++;
   row x{};x.h=er+ec;x.mask=r|(c<<8)|(iso<<16);x.f=f;x.g=g;for(int i=0;i<25;i++)x.v[i]=1-9*(x.mask>>i&1);x.v[25]=63*f;x.v[26]=63*g;
   for(int i=0;i<n;i++)x.w[i]=norm(dot(Q[i],x.v));
   x.z=norm(28-dot(x.v,x.w));vv.push_back(x);
  }
 }assert(all==26019);

 long long tests=0,pair=0,nodes=0,cliques=0;int lmax=0,k=vv.size();vector<int> probes;int pin[256];for(int i=0;i<256;i++)pin[i]=bits(i);
 for(int i=0;i<k;i++){int t=(vv[i].mask>>16)&31;if((t&(t+1))==0)probes.push_back(i);}
 auto cross=[&](const row&x,const row&y){return norm(1-dot(x.v,y.w));};
 auto match=[&](const row&x,const row&y,int m){if(bits(x.mask&y.mask)>2)return false;int z=cross(x,y);return norm(128*(LL(x.z)*y.z-LL(z)*z)-9LL*m*(LL(x.h)*x.h*y.z+LL(y.h)*y.h*x.z-2LL*x.h*y.h*z))==0;};
 for(int ii:probes){const row&x=vv[ii];vector<vector<int>> by(nm);vector<int> uni;
  int l1[256]{},l2[256]{},l3[512]{};
  for(int m=1;m<512;m++){int l=__builtin_ctz(m);if(m<256){l1[m]=norm(l1[m&(m-1)]+x.w[l]);l2[m]=norm(l2[m&(m-1)]+x.w[l+8]);}l3[m]=norm(l3[m&(m-1)]+x.w[l+16]);}
  int base=1;for(int j=0;j<25;j++)base-=x.w[j];
  for(int j=0;j<k;j++){const row&y=vv[j];if(bits(x.mask&y.mask)>2)continue;
   int z=norm(base+9LL*(l1[y.mask&255]+l2[(y.mask>>8)&255]+l3[y.mask>>16])-63LL*y.f*x.w[25]-63LL*y.g*x.w[26]);
   int a=norm(128*(LL(x.z)*y.z-LL(z)*z)), b=norm(9LL*(LL(x.h)*x.h*y.z+LL(y.h)*y.h*x.z-2LL*x.h*y.h*z));++tests;
   if(!b){if(!a)uni.push_back(j);continue;}int id=idx[norm(LL(a)*iv[b])];if(id>=0)by[id].push_back(j);}
  for(int id=0;id<nm;id++){if(by[id].empty()&&uni.empty())continue;int m=ms[id];vector<int> cur=by[id];cur.insert(cur.end(),uni.begin(),uni.end());pair+=cur.size();
   auto dfs=[&](auto&&self,int depth,vector<int>& z)->bool{
    ++nodes;lmax=max(lmax,depth);if(depth==5){++cliques;return true;}while(!z.empty()){int j=z.back();z.pop_back();const row&y=vv[j];vector<int> nxt;for(int t:z)if(match(y,vv[t],m))nxt.push_back(t);if(match(y,y,m))nxt.push_back(j);
    if(self(self,depth+1,nxt))return true;}return false;};
   if(dfs(dfs,1,cur)){cout<<"surviving "<<diagrams<<" "<<m<<" "<<ii<<" "<<x.mask<<"\n"<<flush;goto nextdiagram;}
  }
 }
 nextdiagram: cout<<"d "<<diagrams<<" "<<label<<" "<<k<<" probes "<<probes.size()<<" tests "<<tests<<" pair "<<pair<<" nodes "<<nodes<<" max "<<lmax<<" cl "<<cliques<<"\n"<<flush;
 } }
