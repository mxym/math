#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
#include <string>
using namespace std;using U=unsigned;using Rows=array<U,30>;constexpr int R[]={53,77,83,106,154,166,169,212};int pc(U x){return __builtin_popcount(x);}U bit(int i){return 1u<<i;}
struct Q{Rows A{}; int f[16],g[16],rs[8],cs[8],hf[30]={},hg[30]={};int p=0,q=3,e;};long long nbase,nt,nraw,naccept,nblind,nbad; int want=4;
void edge(Rows&a,int x,int y){a[x]|=bit(y);a[y]|=bit(x);}
bool valid(Rows&a){for(int i=0;i<30;i++)for(int j=0;j<i;j++)if(pc(a[i]&a[j])>2-int((a[i]>>j)&1))return false;return true;}
bool btest(Q&z,bool fs){
 U high=0,low=0,blind=0;int*d=fs?z.hf:z.hg;for(int i=0;i<30;i++)if(d[i]>=0){if(d[i]==0)blind|=bit(i);else if(d[i]==1)low|=bit(i);else if(d[i]==2)high|=bit(i);else return false;}
 int hdeg=0,zdeg=0,trix=0,ti=0,hf=0;for(int i=0;i<30;i++)if(d[i]>=0){int H=pc(z.A[i]&high),Z=pc(z.A[i]&blind);
  if(d[i]==0){int val=max(Z,H-2);if(val>3)return false;zdeg+=val;trix+=val*(val-1)/2;}
  if(d[i]==1){int val=max(H,Z-1);trix+=val*(val-1)/2;}
  if(d[i]==2){int val=max(H,Z-4);hdeg+=val;if(val>1)return false;trix+=val*(val-1)/2;}
 }
 for(int eh=0;eh<2;eh++)if(hdeg<=2*eh && zdeg<=10+2*eh && trix<=9-5*eh)return true;
 return false;

}
void rec(Q&z,int i){
 if(i==8){for(int j=0;j<8;j++)if(z.cs[j])return;nraw++;
  if(!valid(z.A))return;naccept++;
  nblind++;
  cout<<"B";for(U a:z.A)cout<<" "<<a;cout<<"\n";return;}
 int x=z.f[i+8];int n=z.rs[i];assert(n<=2&&n>=0);
 for(U mask=0;mask<256;mask++)if(pc(mask)==n){
  bool good=true;for(int h=0;h<8;h++)if(mask>>h&1){int y=z.g[8+h];if(z.cs[h]<=0||pc(z.A[x]&z.A[y])>=2){good=false;break;} // pair would become adjacent
    for(int v=0;v<30;v++){if((z.A[x]>>v&1)&&pc(z.A[y]&z.A[v])>=2-int(z.A[y]>>v&1)){good=false;break;}
     if((z.A[y]>>v&1)&&pc(z.A[x]&z.A[v])>=2-int(z.A[x]>>v&1)){good=false;break;}}
    if(!good)break;}
  if(!good)continue;
  for(int h=0;h<8;h++)if(mask>>h&1){edge(z.A,x,z.g[8+h]);z.cs[h]--;}
  rec(z,i+1);
  for(int h=0;h<8;h++)if(mask>>h&1){z.A[x]^=bit(z.g[8+h]);z.A[z.g[8+h]]^=bit(x);z.cs[h]++;}
 }}
using E=pair<int,int>;using ES=vector<E>;
const vector<int> priv={1,2,4,5,6,7};
vector<ES> crossing(int e){int rb[2],cap=-1,blind=-1;
 vector<int> singles[2];for(int j=0;j<8;j++){
  bool p=R[0]>>j&1,q=R[3]>>j&1;if(p&&q)cap=j;else if(!p&&!q)blind=j;else singles[q].push_back(j);}
 assert(cap>=0&&blind>=0);
 vector<ES> opts;for(int i=0;i<2;i++){int root=i?3:0;for(int j:priv)if(pc(R[root]&R[j])==1)rb[i]=j;}
 // Every single high attached to shared root x necessarily contains its OTHER deficient positive neighbor.
 for(int x=-1;x<3;x++)for(int y=-1;y<3;y++){
  ES f;if(x>=0)f.emplace_back(rb[0],8+singles[0][x]);if(y>=0)f.emplace_back(rb[1],8+singles[1][y]);
  for(int M=0;M<64;M++){
   int k=pc(M);if(k>2||int(f.size())+k!=e)continue;vector<int> inds;for(int i=0;i<6;i++)if((M>>i)&1)inds.push_back(priv[i]);
   if(k==2&&pc(R[inds[0]]&R[inds[1]])!=1)continue;
   ES h=f;for(int i:inds)h.emplace_back(i,8+blind);opts.push_back(h);
  }
 }
 return opts;
}
int main(int argc,char**argv){assert(argc>=2);want=atoi(argv[1]);long long raw=0,capped=0,good=0;
 auto opt=crossing(want);vector<int> rev(16);for(int i=0;i<16;i++)rev[i]=i;
 for(int flip=0;flip<2;flip++)for(auto &f:opt)for(auto &g:opt){
  // Core g has root orientation flip relative to f. Crossing construction records
  // the opposite-source root 0/3 for the source-private endpoint; reflected roles
  // use the other root's private neighbor when flip=1.
  auto adjust=[&](ES a){if(!flip)return a;int rp=-1,rq=-1;for(int s:priv){if(pc(R[0]&R[s])==1)rp=s;if(pc(R[3]&R[s])==1)rq=s;}
   for(auto &ed:a){int k=ed.second-8;if(((R[0]>>k)&1)+((R[3]>>k)&1)==1)ed.first=(ed.first==rp?rq:rp);}return a;};
  ES ff=adjust(f),gg=adjust(g);vector<int> deg[2];for(auto x:ff)deg[0].push_back(x.first);for(auto x:gg)deg[1].push_back(x.first);
  sort(deg[0].begin(),deg[0].end());sort(deg[1].begin(),deg[1].end());
  vector<U> uniq; // avoid double counting permutations with repeated row endpoints
  do{array<U,8> mat{};bool dup=false;for(int k=0;k<want;k++){
    int r=deg[0][k],c=deg[1][k];if(mat[r]>>c&1)dup=true;mat[r]|=1u<<c;}
   if(dup)continue;
   bool ordered=true;for(int k=1;k<want;k++)if(deg[0][k]==deg[0][k-1]&&deg[1][k]<deg[1][k-1])ordered=false;if(!ordered)continue;
   raw++;
   Q z;for(int i=0;i<16;i++)z.f[i]=i;int o=16;for(int j=0;j<16;j++)z.g[j]=(j==0?flip*3:j==3?(1-flip)*3:o++);
   for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(R[i]>>j&1){edge(z.A,z.f[i],z.f[j+8]);edge(z.A,z.g[i],z.g[j+8]);}
   for(int i:priv)for(int j:priv)if(mat[i]>>j&1)edge(z.A,z.f[i],z.g[j]);
   for(auto [i,j]:ff)edge(z.A,z.f[i],z.g[j]);for(auto [i,j]:gg)edge(z.A,z.g[i],z.f[j]);
   for(int j=0;j<8;j++){int k=(R[0]>>j&1)+(R[3]>>j&1);z.rs[j]=z.cs[j]=k;}
   for(auto [i,j]:ff)++z.cs[j-8];for(auto [i,j]:gg)++z.rs[j-8];
   for(int i=0;i<16;i++){z.hf[z.f[i]]=-1;z.hg[z.g[i]]=-1;}for(int i=0;i<8;i++){
    if(i!=0&&i!=3){z.hg[z.f[i]]=pc(mat[i]);z.hf[z.g[i]]=0;for(int j:priv)z.hf[z.g[i]]+=mat[j]>>i&1;}
    z.hf[z.g[8+i]]=z.cs[i];z.hg[z.f[8+i]]=z.rs[i];}
   if(!valid(z.A)||!btest(z,true)||!btest(z,false))continue;
   if(want==4){
    int a=0;for(int i:priv)a+=(z.hg[z.f[i]]==2)+(z.hf[z.g[i]]==2);if(a>1)continue;}
   capped++;
   if(argc>2&&string(argv[2])=="solve")rec(z,0);
   else{cout<<"B";for(U row:z.A)cout<<" "<<row;cout<<"\n";}
  }while(next_permutation(deg[1].begin(),deg[1].end()));
 }
 cerr<<"e "<<want<<" opts "<<opt.size()<<" product "<<raw<<" prefixes "<<capped<<" filled "<<nraw<<" accepted "<<naccept<<" shadows "<<nblind<<"\n";
}

