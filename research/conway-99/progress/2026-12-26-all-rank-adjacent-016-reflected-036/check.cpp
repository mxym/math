#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <iostream>
#include <cassert>
using namespace std;using W=unsigned long long;
const int N=42; W B(int x){return 1ULL<<x;} int pc(W x){return __builtin_popcountll(x);} int bit(W x,int i){return (x>>i)&1;}
int row0[8]={53,77,83,106,154,166,169,212}, a[4][16],typ[16],key[5];W G[N],U[4],C[N];
vector<int>loc;vector<W>L[4];using D=array<vector<W>,N>;
void setup(){for(int i=0;i<8;i++){typ[i]=row0[i]<<8;for(int j=0;j<8;j++)typ[8+j]|=((row0[i]>>j)&1)<<i;}
 for(int b=0;b<65536;b++){int x=b&255,y=b>>8; if(!b ||(pc(x)==1&&pc(y)==1)){loc.push_back(b);continue;} if(pc(x)!=2||pc(y)!=2)continue;int p=__builtin_ctz(x),q=__builtin_ctz(x^(1<<p)),r=__builtin_ctz(y)+8,s=__builtin_ctz(y&(y-1))+8;if(pc(typ[p]&typ[q])==1&&pc(typ[r]&typ[s])==1)loc.push_back(b);}assert(loc.size()==129);}
W lift(int k,int x){W y=0;for(;x;x&=x-1)y|=B(a[k][__builtin_ctz(x)]);return y;}
bool domains(D &v){fill(G,G+N,0);fill(C,C+N,0);for(int k=0;k<4;k++){U[k]=lift(k,65535);L[k].clear();for(int m:loc)L[k].push_back(lift(k,m));for(int j=0;j<16;j++){int i=a[k][j];G[i]|=lift(k,typ[j]);C[i]|=B(k);}}
 assert(pc(G[0])==13&&pc(G[1])==13&&!(G[0]&G[1]));
 for(int i=0;i<N;i++){if(i<2){v[i]={G[i]|B(42)};continue;}
 W known=3;for(int k=0;k<4;k++)if(bit(C[i],k))known|=U[k];
 for(int j=0;j<N;j++)if(j!=i&&pc(G[i]&G[j])>=2)known|=B(j);
 vector<W> tmp={G[i]};W done=known;for(int k=0;k<4;k++)if(!bit(C[i],k)){vector<W>g;for(W y:L[k])if((known&y)==(G[i]&U[k]))g.push_back(y);vector<W>n;for(W x:tmp)for(W y:g)if(!((x^y)&done&U[k]))n.push_back(x|y);done|=U[k];tmp.swap(n);if(tmp.empty())return false;}
 for(W x:tmp){int r=2-bit(x,0)-pc(x&G[0]);if(r<0||r>1||r!=2-bit(x,1)-pc(x&G[1])||pc(x)+r>14)continue;
  if(r)x|=B(42);bool ok=true;for(int j=0;j<N&&ok;j++)if(j!=i&&bit(x,j)+pc(x&G[j])>2)ok=false;
  if(ok)v[i].push_back(x);}
 if(v[i].empty())return false;}
 return true;}
long long nodes=0,fulls=0;long long psd=0,weak=0; int worst=0;
bool negative(const D&d, W c){
 W g[43];for(int i=0;i<N;i++)g[i]=d[i][0];g[42]=c;
 for(int seed=0;seed<43;seed++){
  long long x[43]={},y[43];x[seed]=10000;
  for(int st=0;st<=800;st++){
   if((st%8)==0&&st>0){long long sum=0,n2=0,edge=0;
    for(int i=0;i<43;i++){sum+=x[i];n2+=x[i]*x[i];for(W m=g[i];m;m&=m-1)edge+=x[i]*x[__builtin_ctzll(m)];}
    if(27*n2+sum*sum-9*edge<0){psd++;worst=max(worst,st);return true;}}
   long long tot=0,mx=0;for(auto v:x)tot+=v;
   for(int i=0;i<43;i++){long long v=54*x[i]-tot;for(W m=g[i];m;m&=m-1)v+=9*x[__builtin_ctzll(m)];y[i]=v;mx=max(mx,llabs(v));}
   if(!mx)break;for(int i=0;i<43;i++){auto z=(llabs(y[i])*10000+mx/2)/mx;x[i]=(y[i]<0)?-z:z;}
  }
 }weak++;return false;
}
bool cap_ok(const D&d){W c=0;for(int i=0;i<N;i++)if(bit(d[i][0],42))c|=B(i);if(pc(c)>14)return false;for(int i=0;i<N;i++)if(bit(c,i)+pc(c&d[i][0])>2)return false;for(int k=0;k<4;k++)if(find(L[k].begin(),L[k].end(),c&U[k])==L[k].end())return false;return !negative(d,c);}
bool ac(D&d){bool ch=true;while(ch){ch=false;for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j){auto &q=d[i];int was=q.size();q.erase(remove_if(q.begin(),q.end(),[&](W x){int e=bit(x,j);for(auto y:d[j])if(bit(y,i)==e&&pc(x&y)+e<=2)return false;return true;}),q.end());if(q.empty())return false;if(q.size()!=was)ch=true;}}return true;}
bool dfs(D d){nodes++;if(!ac(d))return false;int i=-1;for(int j=0;j<N;j++)if(d[j].size()>1&&(i<0||d[j].size()<d[i].size()))i=j;if(i<0){fulls++;return cap_ok(d);}for(W x:d[i]){auto v=d;v[i]={x};if(dfs(v))return true;}return false;}
int main(int argc,char**argv){setup();int n=0,do0=0,ac0=0,on=0;while(cin>>key[0]){for(int i=1;i<5;i++)if(!(cin>>key[i]))return 2;for(auto&v:a)for(int&x:v)if(!(cin>>x)||x<0||x>=42)return 2;n++;D d;if(!domains(d)){do0++;continue;}if(!ac(d)){ac0++;continue;}
 if(dfs(d)){on++;if(on<10){cout<<"yes";for(int j:key)cout<<" "<<j;cout<<endl;}}
 if(n%1000==0)cerr<<n<<" "<<do0<<" "<<ac0<<" "<<on<<" "<<nodes<<endl;}
 cout<<"total,empty,AC,solution,nodes,finished "<<n<<" "<<do0<<" "<<ac0<<" "<<on<<" "<<nodes<<" "<<fulls<<" PSD "<<psd<<" unclosed "<<weak<<" iter "<<worst<<endl;assert(n==8996&&do0==0&&ac0==8566&&on==0&&nodes==10374&&fulls==4616&&psd==4616&&weak==0);}
