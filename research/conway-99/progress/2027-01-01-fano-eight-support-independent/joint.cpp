#include <bits/stdc++.h>
using namespace std;
using M=uint64_t; using R=array<int,8>;using G=array<M,56>;
// Bits denote the 56 actual shared sites, in successive opposite pairs.

int rt[8][8],own[8][8],f[56][8],pts[2][16],idx2[2][56],Fpts[8][14],Nst,Fld[8][56],heads[2][8];
M F[8][2],S[8],Uset[2],vbit[56]; 
vector<R>CAN,ALL,DES; G base,Ban; struct O {G adr;M points;}; 
inline M bit(int i){return 1ULL<<i;}int pc(M x){return __builtin_popcountll(x);}int top(M x){return __builtin_ctzll(x);}
void edge(G& g,int i,int j){g[i]|=bit(j);g[j]|=bit(i);}
void init(){
 int n=0;for(int i=0;i<8;i++)for(int j=0;j<i;j++){rt[i][j]=rt[j][i]=n;for(int h:{1,-1}) {f[n][i]=h;f[n][j]=((i-j)==1||(i-j)==7)?h:-h;for(int l:{i,j}){F[l][f[n][l]<0]|=bit(n);S[l]|=bit(n);}n++;}}
 for(int t=0;t<2;t++){
  int st=t?3:1;
  for(int i=0;i<8;i++){int a=(i*st)%8,b=((i+1)*st)%8;int x=rt[a][b];int s=t&&a%2?-1:1;
   if(f[x][a]!=s)x^=1;
   pts[t][i]=x;pts[t][8+i]=x^1;Uset[t]|=bit(x)|bit(x^1);idx2[t][x]=i;idx2[t][x^1]=8+i;
  }
 }
 for(int j=0;j<8;j++){int i=0;for(int k=0;k<8;k++)if(k!=j){int x=rt[k][j];if(f[x][j]<0)x^=1;Fpts[j][i]=x;Fpts[j][7+i]=x^1;i++;}}
 for(int i=0;i<56;i++)for(int j=i+1;j<56;j++)for(int k=0;k<8;k++)if(f[i][k]&&f[i][k]==f[j][k])edge(Ban,i,j);
}
void core(G& g,G&ban,int t,R const&r){
 for(int i=0;i<16;i++)for(int j=0;j<i;j++){int x=pts[t][i],y=pts[t][j];if(i>=8&&j<8&&(r[i-8]>>j&1))edge(g,x,y);else edge(ban,x,y);}
}
struct Sol{ G g{}; };
vector<Sol> opts[8];G antic;
bool check(G const&g,G const&ban,int done){
 for(int x=0;x<56;x++){
  M n=g[x];
  if(n&ban[x]||pc(n)>14)return false;
  // Exterior to F_j: at most one neighbor in each shore.

  for(int j=0;j<8;j++)if(!f[x][j]&&(pc(n&F[j][0])>1||pc(n&F[j][1])>1))return false;
  for(int t=0;t<2;t++)if(!(Uset[t]&bit(x))) {
   M n0=0,n1=0; for(int i=0;i<8;i++){n0|=bit(pts[t][i]);n1|=bit(pts[t][i+8]);}
   int a=pc(n&n0),b=pc(n&n1);
   if(a>2||b>2||a>pc(n1&~ban[x])||b>pc(n0&~ban[x]))return false;
  }
  for(int y=0;y<x;y++){int c=pc(n&g[y]);if(c>2||(c>1&&(n&bit(y))))return false;}
 }
 // Every target F_i has exactly one positive and one negative site blind to F_j. Those sites form a physical nonedge.
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(i!=j){
  M pos=F[i][0]&~S[j],neg=F[i][1]&~S[j],a=0,b=0;
  while(pos){int x=top(pos);pos&=pos-1;if(!(g[x]&S[j]))a|=bit(x);}
  while(neg){int x=top(neg);neg&=neg-1;if(!(g[x]&S[j]))b|=bit(x);}
  bool ok=false;while(a){int x=top(a);a&=a-1;if(b&~g[x]){ok=true;break;}}if(!ok)return false;
 }
 return true;
}
long tests[10],ok[10];long long coarse;
bool board(int l,int v,int depth){
 base={};for(int x=0;x<56;x+=2)edge(base,x,x+1);antic=Ban;core(base,antic,0,CAN[l]);core(base,antic,1,ALL[v]);
 for(int i=0;i<8;i++){
  opts[i].clear();for(auto&r:DES){
   bool ok1=true;G allg=base,allb=antic,delta{};
   for(int a=0;a<7&&ok1;a++)for(int b=0;b<7;b++){
    int x=Fpts[i][b],y=Fpts[i][a+7];bool flag=r[a]>>b&1;
    if(flag){if(allb[x]&bit(y)){ok1=false;break;}edge(allg,x,y);edge(delta,x,y);}
    else{if(allg[x]&bit(y)){ok1=false;break;}edge(allb,x,y);}
   }
   if(!ok1)continue;
   if(check(allg,allb,1<<i))opts[i].push_back({delta});
  }
  if(opts[i].empty())return false;
 }
 
 vector<int> order{0,1,2,3,4,5,6,7};sort(order.begin(),order.end(),[](int a,int b){return opts[a].size()<opts[b].size();});
 function<bool(int,G const&,G const&,int)> rec=[&](int j,G const&old,G const&oldb,int used){
  if(j>=depth)return true;int i=order[j];
  for(auto&o:opts[i]){
   G g=old,b=oldb;for(int x=0;x<56;x++)if(f[x][i]){g[x]|=o.g[x];b[x]|=S[i]&~(o.g[x]|bit(x));}
   if(check(g,b,used|1<<i)&&rec(j+1,g,b,used|1<<i))return true;
  }return false;
 };
 return rec(0,base,antic,0);
}
int main(int argc,char**argv){ifstream in("boards.txt");int nr,na,nd;in>>nr>>na>>nd;assert(nr==15&&na==170&&nd==4320);
 for(auto t:{make_pair(&CAN,nr),make_pair(&ALL,na),make_pair(&DES,nd)})for(int i=0;i<t.second;i++){R a{};for(int j=0;j<(t.first==&DES?7:8);j++)in>>a[j];t.first->push_back(a);}init();
 long long total=0,yes=0;
 for(int l=0;l<nr;l++){long long y=0;for(int v=0;v<na;v++){
    total++;if(board(l,v,8)) y++;
 }yes+=y;cout<<"core "<<l<<" second "<<na<<" compatible "<<y<<endl;}
 cout<<"complete "<<total<<" "<<yes<<endl; if(total!=2550||yes!=0)return 1;
}
