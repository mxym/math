#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using V=array<int,5>;vector<V>A;int g[250][250],s[26][26],lab[26];long long cnt[26][26];int best;
int dot(V a,V b){return (2*a[0]*b[0]+2*a[1]*b[1]+a[2]*b[2]+a[3]*b[3]+3*a[4]*b[4])%7;}
struct E{int a,b,sg;};
bool small(int x){x=abs(x);return x==0||x==2||x==4||x==8||x==32;} // twice a real scalar product
void walk(int n,const vector<int>&opts,const vector<E>&edges){
 cnt[n][edges.size()]++;if(n>best){best=n;cout<<"best "<<n<<" red "<<edges.size()<<endl;}
 for(int t=0;t<int(opts.size());t++){
  int z=opts[t];vector<int>red;lab[n]=z;s[n][n]=23;
  for(int i=0;i<n;i++){int d=g[z][lab[i]];assert(d==0||d==1||d==6);if(d==0)red.push_back(i);else s[n][i]=s[i][n]=d==1?1:-1;}
  if(red.size()>3)continue;
  vector<int>out;for(int j=t+1;j<int(opts.size());j++){int d=g[z][opts[j]];if(d==0||d==1||d==6)out.push_back(opts[j]);}
  for(int mask=0;mask<(1<<red.size());mask++){
   vector<E>ee=edges;for(int j=0;j<int(red.size());j++){int i=red[j],sg=(mask>>j&1)?1:-1;s[n][i]=s[i][n]=7*sg;ee.push_back({i,n,sg});}
   bool ok=true;
   for(int j=0;j<int(ee.size())&&ok;j++){E a=ee[j];
    for(int k=j<int(edges.size())?n:0;k<=n;k++)if(abs(s[a.a][k]-a.sg*s[a.b][k])==14){ok=false;break;} // a true 020 would result
    if(j<int(edges.size()))continue;
    for(int i=0;i<j;i++){E b=ee[i];int v=s[a.a][b.a]-a.sg*s[a.b][b.a]-b.sg*s[a.a][b.b]+a.sg*b.sg*s[a.b][b.b];if(!small(v)){ok=false;break;}}
   }
   if(ok)walk(n+1,out,ee);
  }
 }
}
int main(){
#ifdef NDEBUG
#error Assertions required
#endif
 V u={1,0,0,0,0},v={0,1,0,0,0};A={u,v};
 for(int i=0;i<16807;i++){int k=i;V x{},nx{};for(int j=4;j>=0;j--){x[j]=k%7;nx[j]=(7-x[j])%7;k/=7;}if(x>=nx||dot(x,x)!=2)continue;int y=dot(x,u),z=dot(x,v);if((y==0||y==1||y==6)&&(z==0||z==1||z==6))A.push_back(x);}
 assert(A.size()==226);for(int i=0;i<226;i++)for(int j=0;j<226;j++)g[i][j]=dot(A[i],A[j]);s[0][0]=s[1][1]=23;s[0][1]=s[1][0]=7;lab[0]=0;lab[1]=1;vector<int> opts;for(int i=2;i<226;i++)opts.push_back(i);
 walk(2,opts,{{0,1,1}});for(int i=2;i<=best;i++){cout<<i<<":";for(int b=0;b<=19;b++)if(cnt[i][b])cout<<" "<<b<<"="<<cnt[i][b];cout<<"\n";}static const long long expected[9][8]={{},{},{0,1},{0,112,84},{0,2128,4816,1050},{0,5712,53312,35280,2688,336},{0,672,57792,265888,88704,3360},{0,0,0,79968,287616,100800,4032},{0,0,0,0,10752,20160,52416}};
 assert(best==8);for(int n=2;n<=8;n++)for(int b=0;b<20;b++)assert(cnt[n][b]==(b<8?expected[n][b]:0));
 for(int n=0;n<=8;n++)for(int b=0;b<=8;b++)if((b==0&&n<=6)||cnt[n][b]){assert(n<=8&&b<=6&&b>=2*n-12&&n*(n-1)<=5*n+4*b);}
 cout<<"PASS no020: at most eight, red minima at 7,8 are three and four"<<endl;
}
