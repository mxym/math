#include <iostream>
#include <vector>
#include <cstdint>
using namespace std;int w(int x){return __builtin_popcount(x);}
int main(){int c[20],sg=0;while(cin>>c[0]){for(int i=1;i<20;i++)cin>>c[i];sg=0;for(int i=0;i<4;i++){if(i%2)sg|=1<<i|1<<(4+i);else sg|=7<<(8+3*i);} int forbid[20]{};for(int i=0;i<20;i++)for(int j=i+1;j<20;j++)if(w(c[i]&c[j])==2-((c[i]>>j)&1)){forbid[i]|=1<<j;forbid[j]|=1<<i;}vector<int> keep;for(int m=0;m<(1<<20);m++){if(w(m&sg)*2!=w(m))continue;bool ok=true;for(int i=0;i<20;i++){if((m>>i&1)&&(m&forbid[i])){ok=false;break;}if(w(c[i]&m)>2-((m>>i)&1)){ok=false;break;}}if(ok)keep.push_back(m);}cout<<keep.size();for(int m:keep)cout<<" "<<m;cout<<"\n";}}
