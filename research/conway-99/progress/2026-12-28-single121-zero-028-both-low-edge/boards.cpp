#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <vector>
#include <cstdint>
#include <map>
using namespace std;using U=uint32_t;
int pc(U a){return __builtin_popcount(a);}int bt(U m,int i){return (m>>i)&1;}
using T=array<U,3>;int b[23],R[10][10]{},sigs[]={0,0,0,1,-1,1,-1,2,-2,0};U oldH[23],H[23],pos[2],neg[2],refPos[2],refNeg[2],tips[2],dark[2];int p,q;
int own[16][2][2],RB[10][10];int value(int eps,int i){int t=b[i],f=i<8?1:i<16?-1:0;int a=(i==p?3:-bt(H[i],p))-(i==q?3:-bt(H[i],q));return(eps*sigs[t]+a)/2-f;}
struct opt{int u,v,a,b,c,d;}; // positive and negative own neighbor sums (two per transfer)
int qual(){
 int mask=0;
 // full projected shore neighbor counts differ from fixed role indicators only on the native sixteen.
 for(int j=0;j<2;j++){pos[j]=neg[j]=refPos[j]=refNeg[j]=0;for(int i=0;i<23;i++){int y=value(j?-1:1,i);if(y==1)pos[j]|=1u<<i;else if(y==-1)neg[j]|=1u<<i;else if(y)return 0;
  if(b[i]==0||b[i]==(j?6:5)||b[i]==(j?8:7))refPos[j]|=1u<<i;if(b[i]==1||b[i]==(j?3:4)||b[i]==(j?7:8))refNeg[j]|=1u<<i;}}
 vector<array<int,4>>op[23];int mins[2]={2,2};
 for(int i=0;i<23;i++){int r=b[i],hist[10]{};for(U t=H[i];t;t&=t-1)hist[b[__builtin_ctz(t)]]++;int off[2][2]{};
  for(int j=0;j<2;j++){off[j][0]=pc(H[i]&pos[j])-pc(H[i]&refPos[j]);off[j][1]=pc(H[i]&neg[j])-pc(H[i]&refNeg[j]);}
  auto row=[&](int *d){for(int a=0;a<10;a++)if(hist[a]>d[a])return;
   array<int,4>nn{};for(int j=0;j<2;j++){int a=d[0]+d[j?6:5]+d[j?8:7]+off[j][0],n=d[1]+d[j?3:4]+d[j?7:8]+off[j][1];
    int y=bt(pos[j],i)-bt(neg[j],i);if(min(a,n)<0||a-n!=-4*y||(!y&&a>5)||(y&&min(a,n)>5)||pc(H[i]&pos[j])>a||pc(H[i]&neg[j])>n)return;
    nn[2*j]=a;nn[2*j+1]=n;}
   if(find(op[i].begin(),op[i].end(),nn)==op[i].end())op[i].push_back(nn);
  };
  if(r!=9)row(R[r]);else {int c=hist[2],h=2-c,e=hist[7],d=hist[8];for(int u=0;u<=h;u++){int v=h+d-e-u;if(v<0||v>h)continue;int rr[10]={0,0,c,u,h-u,v,h-v,e,d,10+c-e-d};row(rr);}}
  if(op[i].empty())return 0;
 }
 for(int e=2;e<=5;e++)for(int f=2;f<=5;f++){
  bool valid=true;for(int sg:{1,-1}){uint64_t bit=1;for(int i=0;i<23;i++){
   bool c1=sg>0?bt(pos[0],i):bt(neg[0],i),c2=sg>0?bt(pos[1],i):bt(neg[1],i);
   bool share=c1&&c2; // dark points on opposite signs do not count, exclusive signs may not be common.
   int step=0;bool ok=false;unsigned long long nw=0;
   for(auto &vv:op[i]){int one=vv[sg<0],two=vv[2+(sg<0)];if((c1&&one>e)||(c2&&two>f))continue;ok=true;if(share){int sh=one+8*two; if(sh<=63)nw|=((bit & (0x010101010101ULL*((1ULL<<(6-one))-1)))<<sh);}}
   if(!ok){valid=false;break;}if(share){bit=nw&0x3f3f3f3f3f3fULL;if(!bit){valid=false;break;}}
  }if(!valid||!(bit>>(e+8*f)&1)){valid=false;break;}}
  if(valid)mask|=1<<((e-2)*4+(f-2));
 }
 return mask;
}
int main(){string s;cin>>s;int nc;cin>>nc;vector<U>cap(nc);for(auto&c:cap)cin>>c;for(int i=0;i<16;i++){cin>>oldH[i];b[i]=s[i]-'0';if(b[i]==0)p=i;if(b[i]==1)q=i;}
 for(int i=16;i<19;i++)b[i]=7;for(int i=19;i<22;i++)b[i]=8;b[22]=2;
 int role[9][10]={{0,1,1,6,6,0,0,0,0,0},{1,0,1,0,0,6,6,0,0,0},{1,1,0,0,0,0,0,0,0,12},{1,0,0,0,1,0,1,0,1,10},{1,0,0,1,0,1,0,1,0,10},{0,1,0,0,1,0,1,0,1,10},{0,1,0,1,0,1,0,1,0,10},{0,0,0,0,2,0,2,0,2,8},{0,0,0,2,0,2,0,2,0,8}};for(int i=0;i<9;i++)copy(role[i],role[i]+10,R[i]);
 vector<T>L[2];for(int j=0;j<2;j++){int n;cin>>n;L[j].resize(n);for(auto&z:L[j])cin>>z[0]>>z[1]>>z[2];}
 long long raw=0,phys=0,live=0;long long lv[16]{};int used=0;
 for(auto &P:L[0])for(auto &N:L[1]){bool ok=true;for(auto x:P)for(auto y:N)if(pc(x&y)>2)ok=false;if(!ok)continue;
  int perm[]={0,1,2};do{for(U cm:cap){
   copy(oldH,oldH+16,H);for(int i=0;i<3;i++)H[16+i]=P[i],H[19+i]=N[i];H[22]=cm;
   for(int i=16;i<23;i++)for(U t=H[i];t;t&=t-1)H[__builtin_ctz(t)]|=1u<<i;
   for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(j!=perm[i])H[16+i]|=1u<<(19+j),H[19+j]|=1u<<(16+i);
   ++raw;bool admiss=true;for(int i=0;i<23&&admiss;i++)for(int j=0;j<i;j++)if(pc(H[i]&H[j])>2-bt(H[i],j)){admiss=false;break;}if(!admiss)continue;++phys;
   int m=qual();if(!m)continue;++live;for(int i=0;i<16;i++)lv[i]+=(m>>i)&1;
   if(m&63624) {cout<<s<<" "<<(m&63624);for(auto h:H)cout<<" "<<h;cout<<"\n";}
  }}while(next_permutation(perm,perm+3));}
 cerr<<s<<" raw "<<raw<<" physical "<<phys<<" positive "<<live<<" domain";for(auto v:lv)cerr<<" "<<v;cerr<<"\n";
}
