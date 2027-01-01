#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;U b(int n){return 1ull<<n;}U rem(U x,const int*p){U v=0;for(;x;x&=x-1)v|=b(p[__builtin_ctzll(x)]);return v;}struct C{int id;vector<array<int,39>> MAP;};
int main(){vector<C> M;ifstream I("near26canon.raw");string line;while(getline(I,line)){C s;int t;istringstream z(line);z>>s.id>>t;s.MAP.resize(t);for(auto&q:s.MAP)for(int i=0;i<26;i++)z>>q[i];assert(z);M.push_back(move(s));}
 set<pair<int,vector<U>>> seen;int nx=0,nt=0;U K[39],lo=(b(26)-1);
 while(getline(cin,line)){istringstream z(line);int id,h,j,ee;z>>id>>h>>j>>ee;for(auto&a:K)z>>a;assert(z);
 vector<U> best(18,~U(0));for(auto &p:M[id].MAP){
 vector<pair<U,int>> vv;for(int i=26;i<39;i++)vv.emplace_back(rem(K[i]&lo,p.data()),i);sort(vv.begin(),vv.end());
 for(int i=0;i<13;i++){assert(i==0||vv[i-1].first!=vv[i].first);p[vv[i].second]=i+26;}
 vector<U> key;for(auto [m,idx]:vv)key.push_back(m);
 U a=0;int n=0;for(int x=0;x<13;x++)for(int y=0;y<x;y++){if(K[vv[x].second]&b(vv[y].second))a|=b(n);if(++n==64){key.push_back(a);a=0;n=0;}}key.push_back(a);best=min(best,key);}
 if(seen.emplace(M[id].id,best).second){nt++;cout<<line<<"\n";}if(++nx%100000==0)cerr<<nx<<" "<<nt<<endl;}cerr<<"TOTAL "<<nx<<" "<<nt<<endl;}
