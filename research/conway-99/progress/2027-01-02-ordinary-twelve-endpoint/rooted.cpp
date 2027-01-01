#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std;using A=array<int,12>;using V=vector<int>;using Perm=array<unsigned char,12>;using G=vector<Perm>;
int pc(int x){return __builtin_popcount((unsigned)x);}int lo(int x){return __builtin_ctz((unsigned)x);}
int norm[12],maxd;A L{},R{},ban{};V blocks;long long rows=0,withM=0,frames=0,nodes=0,orb=0,branches=0;
bool pm(int u){if(!u)return true;int k=lo(u);u^=1<<k;for(int v=u&~ban[k];v;v&=v-1)if(pm(u^(v&-v)))return true;return false;}
int lift(int b,const Perm&p){int r=0;for(;b;b&=b-1)r|=1<<p[lo(b)];return r;}
void label(int z,int used,Perm&p,G&out){if(z==12){out.push_back(p);return;}for(int i=0;i<12;i++)if(!(used>>i&1)&&L[i]==L[z]&&bool(z)==bool(i)){
 bool ok=true;for(int j=0;j<z;++j)if(bool(ban[z]>>j&1)!=bool(ban[i]>>p[j]&1)){ok=false;break;}
 if(ok){p[z]=i;label(z+1,used|1<<i,p,out);}
}}
void solve(const G&g);
void pack(int v,int left,int k,V&propose,const G&g){
 if(!k){branches++;
  V b=propose;sort(b.begin(),b.end());G h;
  if(g.size()>1){for(auto&p:g){V x;for(int w:b)x.push_back(lift(w,p));sort(x.begin(),x.end());if(x<b)return;if(x==b)h.push_back(p);}}
  else h=g;
  for(int w:b){int full=w|1<<v;blocks.push_back(full);for(int f=full;f;f&=f-1){int x=lo(f);ban[x]|=full^(1<<x);R[x]--;}}
  solve(h);
  for(int w:b){int full=w|1<<v;blocks.pop_back();for(int f=full;f;f&=f-1){int x=lo(f);ban[x]^=full^(1<<x);R[x]++;}}
  return;
 }
 if(pc(left)<2*k)return;
 int a=lo(left);int rem=left^(1<<a);pack(v,rem,k,propose,g);
 for(int z=rem&~ban[a];z;z&=z-1){int low=z&-z;propose.push_back(low|1<<a);pack(v,rem^low,k-1,propose,g);propose.pop_back();}
}
void solve(const G&g){
 nodes++;int on=0;for(int i=1;i<12;i++)if(R[i])on|=1<<i;
 if(!on){rows++;if(pm(4095)){withM++;for(int b:blocks)printf("%d ",b);puts("");}return;}
 int best=999999,chosen=-1,cand=0;
 for(int vv=on;vv;vv&=vv-1){int v=lo(vv),w=(on^(1<<v))&~ban[v],n=pc(w),k=R[v];if(n<2*k)return;int ways=1;
 for(int j=0;j<k;j++)ways*=((n-2*j)*(n-2*j-1))/2;for(int j=2;j<=k;j++)ways/=j;
 if(ways<best){best=ways;chosen=v;cand=w;}}
 G h;for(auto&p:g)if(p[chosen]==chosen)h.push_back(p);V p;pack(chosen,cand,R[chosen],p,h);
}
void go(){frames++;R=L;ban.fill(0);blocks.clear();
 for(int k=0;k<maxd;k++){int a=1+2*k,b=a+1,W=1|(1<<a)|(1<<b);blocks.push_back(W);for(int x:{0,a,b}){R[x]--;ban[x]|=W^(1<<x);}}
 assert(R[0]==0);
 G g;Perm p{};label(0,0,p,g);assert(!g.empty());solve(g);
}
void setdeg(int x){if(x==12){go();return;}
 for(int d=1;d<=4;d++)if(norm[d]){
  if(x<=2*maxd&&x%2==0&&d<L[x-1])continue;
  if(x<=2*maxd&&x>2&&x%2&&d<L[x-2])continue;
  if(x<=2*maxd&&x>2&&x%2==0&&L[x-1]==L[x-3]&&d<L[x-2])continue;
  if(x>2*maxd+1&&d<L[x-1])continue;
  L[x]=d;norm[d]--;setdeg(x+1);norm[d]++;
 }}
int main(int argc,char**argv){assert(argc==5);for(int j=1;j<=4;j++){norm[j]=atoi(argv[j]);if(norm[j])maxd=j;}assert(norm[1]+norm[2]+norm[3]+norm[4]==12&&norm[1]+2*norm[2]+3*norm[3]+4*norm[4]==36);
 L[0]=maxd;norm[maxd]--;setdeg(1);
 fprintf(stderr,"frames %lld nodes %lld branches %lld rows %lld permitted %lld\n",frames,nodes,branches,rows,withM);
}
