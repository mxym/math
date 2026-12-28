#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <iostream>
#include <vector>
using namespace std;using U=unsigned;using B=array<U,30>;using W=long long;
U bit(int i){return 1u<<i;}int pc(U x){return __builtin_popcount(x);}int low(U x){return __builtin_ctz(x);}
vector<U> masks(const B&b,U P,U M){
 vector<U> p,m,v{0};for(U a=P;a;a&=a-1)for(U d=M;d;d&=d-1)v.push_back((a&-a)|(d&-d));
 for(U a=P;a;a&=a-1)for(U d=a&(a-1);d;d&=d-1)if(pc(b[low(a)]&b[low(d)]&M)==1)p.push_back((a&-a)|(d&-d));
 for(U a=M;a;a&=a-1)for(U d=a&(a-1);d;d&=d-1)if(pc(b[low(a)]&b[low(d)]&P)==1)m.push_back((a&-a)|(d&-d));
 for(U a:p)for(U d:m)v.push_back(a|d);assert(v.size()==129);return v;}
int main(){int n;long long leaves=0,boards=0,cols=0;W global_column=LLONG_MAX,global_opposite=LLONG_MAX;
 while(cin>>n){assert(n>0);leaves++;boards+=n;W c;cin>>c;W q[30][30]={};for(int i=0;i<30;i++)for(int j=0;j<=i;j++)cin>>q[i][j];
  assert(llabs(c)<=10000000000LL);for(int i=0;i<30;i++)for(int j=0;j<=i;j++)assert(llabs(q[i][j])<=10000000000LL); // all following totals fit int64
  B partial,can{};partial.fill(~0u);
  for(int h=0;h<n;h++){B b;for(auto&u:b)cin>>u;W val=69*c;
   for(int i=0;i<30;i++){partial[i]&=b[i];for(int j=0;j<=i;j++){int g=i==j?14-pc(b[i]):2-int(b[i]>>j&1)-pc(b[i]&b[j]);assert(g>=0);
    val+=q[i][j]*g;if(g){can[i]|=bit(j);can[j]|=bit(i);}}}
   assert(val<0);global_opposite=min(global_opposite,-val);
  }
  auto f=masks(partial,255,255<<8),g=masks(partial,9|(63<<16),255<<22);int nc=0;
  for(U a:f)if((a&9)!=9)for(U d:g)if(((a^d)&9)==0){U z=a|d;bool good=true;
   for(U u=z;u;u&=u-1)if(z&~can[low(u)]){good=false;break;}if(!good)continue;
   for(int i=0;i<30;i++)if(pc(z&partial[i])>2-int(z>>i&1)){good=false;break;}if(!good)continue;
   W v=c;for(U u=z;u;u&=u-1){int i=low(u);for(U d=z&(bit(i+1)-1);d;d&=d-1)v+=q[i][low(d)];}
   nc++;assert(v>0);global_column=min(global_column,v);
  }assert(nc>0);cols+=nc;
 }
 cout<<leaves<<" "<<boards<<" "<<cols<<" "<<global_column<<" "<<global_opposite<<"\n";
}

