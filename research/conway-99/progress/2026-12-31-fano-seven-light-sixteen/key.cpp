#include <bits/stdc++.h>
using namespace std;using Z=__uint128_t;int p(int x){return __builtin_popcount((unsigned)x);}using key=array<int,7>;struct Hasher{size_t operator()(key const &a)const{size_t z=1469598103934665603ull;for(auto h:a)z=(z^(unsigned)h)*1099511628211ull;return z;}};int pairs[7][2],S[8],ma[14],idx[14][14],ends[84][2],ng=0;bool Out=false;long long rows=0,fin=0,marks=0,nonempty=0,leaves=0;
int main(int ac,char**av){if(ac>1)Out=true;unordered_set<key,Hasher> seen;int g,ix,im;while(cin>>g>>ix>>im){for(int i=0;i<14;i++)cin>>ma[i];for(int i=0;i<7;i++)cin>>S[i];rows++;
 int t=0;for(int i=0;i<14;i++)if(ma[i]>i){pairs[t][0]=i;pairs[t++][1]=ma[i];}
 int tm[14]={};for(int j=0;j<7;j++)for(int i=0;i<14;i++)if(S[j]>>i&1)tm[i]|=1<<j;
 array<int,8>C{};vector<vector<int>>groups;
 for(int l=0;l<7;l++){vector<int> tip[14];for(int i=0;i<14;i++){for(int j=0;j<7;j++)if(tm[i]>>j&1)tip[i].push_back(C[j]);sort(tip[i].begin(),tip[i].end());}
  vector<vector<int>>src(tip,tip+14);sort(src.begin(),src.end());src.erase(unique(src.begin(),src.end()),src.end());int tx[14];for(int i=0;i<14;i++)tx[i]=lower_bound(src.begin(),src.end(),tip[i])-src.begin();map<array<int,8>,vector<int>>parts;
 for(int j=0;j<7;j++){array<int,8> sig;sig[0]=C[j];for(int i=0;i<7;i++){int x=pairs[i][0],y=pairs[i][1],a=tx[x]+16*(tm[x]>>j&1),b=tx[y]+16*(tm[y]>>j&1);sig[i+1]=32*min(a,b)+max(a,b);}sort(sig.begin()+1,sig.end());parts[sig].push_back(j);}
 groups.clear();int n=0;for(auto &[_,v]:parts){groups.push_back(v);for(int j:v)C[j]=n;n++;}if(n==8||n==1||l==7)break;static int last; if(l&&last==n)break;last=n;
 }
 key best;best.fill(1000000);int pi[8];auto walk=[&](auto&&walk,int d,int q)->void{if(d==(int)groups.size()){int m[14]={};for(int i=0;i<14;i++)for(int z=tm[i];z;z&=z-1)m[i]|=1<<pi[__builtin_ctz(z)];key K;for(int i=0;i<7;i++){int a=m[pairs[i][0]],b=m[pairs[i][1]];K[i]=min(a,b)*256+max(a,b);}sort(K.begin(),K.end());if(K<best)best=K;return;}auto&v=groups[d];do{for(int j=0;j<(int)v.size();j++)pi[v[j]]=q+j;walk(walk,d+1,q+v.size());}while(next_permutation(v.begin(),v.end()));};walk(walk,0,0);
 if(!seen.insert(best).second)continue;fin++;
 if(!Out){for(int i:best)cout<<i<<' ';cout<<'\n';continue;}
 }cerr<<"ROWS "<<rows<<" CANON "<<fin<<endl;}
