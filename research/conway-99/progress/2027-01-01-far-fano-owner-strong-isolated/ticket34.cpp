#include <bits/stdc++.h>
using namespace std;using U=unsigned long long;using B=unsigned __int128;B bt(int i){return B(1)<<i;}int pc(B x){return __builtin_popcountll((U)x)+__builtin_popcountll((U)(x>>64));}
int main(int ac,char**av){int pp[84],nn[84];{ifstream in(av[1]);for(int i=0;i<84;i++)in>>pp[i]>>nn[i];}
 set<int>sel;{ifstream is(av[3]);set<int>classes;int t,cl;while(is>>t>>cl){string s;getline(is,s);if(classes.insert(cl).second)sel.insert(t);}}
 ifstream in(av[2]);string s;int T=-1;while(in>>s){if(s!="CASE"){getline(in,s);continue;}T++;int ii;in>>ii;vector<int>X[4];for(auto&v:X)for(int j=0,k;j<8;j++){in>>k;v.push_back(k);}B g[84]{},P[84]{};for(int i=0;i<84;i++){in>>s;for(int j=0;j<84;j++){if(s[j]=='1')g[i]|=bt(j);if(s[j]!='0'&&j!=i)P[i]|=bt(j);}}
 if(!sel.count(T))continue;
 vector<int>K;for(auto&a:X)for(int k:a)if(k>=14)K.push_back(k);sort(K.begin(),K.end());K.erase(unique(K.begin(),K.end()),K.end());assert(K.size()==20);for(int k=13;k>=0;k--)K.insert(K.begin(),k); B K0=0;for(int k:K)K0|=bt(k);
 U lab[4]{},NG[84]{},poss[84]{},N[34]{}; for(int i=0;i<34;i++)for(int a=0;a<4;a++)if(find(X[a].begin(),X[a].end(),K[i])!=X[a].end())lab[a]|=1ULL<<i;
 for(int j=0;j<84;j++)for(int i=0;i<34;i++){if(g[j]&bt(K[i]))NG[j]|=1ULL<<i;if(P[j]&bt(K[i]))poss[j]|=1ULL<<i;}
 for(int i=0;i<34;i++)N[i]=NG[K[i]],assert(N[i]==poss[K[i]]);
 cout<<"CASE "<<T;for(int k:K)cout<<" "<<k;cout<<"\nG";for(U n:N)cout<<" "<<n;cout<<"\n";long long count=0;
 for(int j=14;j<=84;j++){if(j<84&&(K0&bt(j)))continue;
 U root=j==84?0:NG[j]&16383;assert(!root||pc(root)==2);U lo=j==84?0:NG[j],hi=j==84?((1ULL<<34)-1)^16383:poss[j];
  // recursively include only allowed and not already saturated pairs; all including values satisfy both ordinary-gains.
 U ban[34]{};for(int a=0;a<34;a++)for(int b=0;b<a;b++)if(pc(g[K[a]]&g[K[b]]&~bt(j))+bool(N[a]>>b&1)>=2){ban[a]|=1ULL<<b;ban[b]|=1ULL<<a;}
 U forb=0;for(int i=0;i<34;i++)if(lo>>i&1)forb|=ban[i];assert(!(forb&lo));U free0=hi&~(forb|lo|16383);
 int ct=0;auto dfs=[&](auto&&dfs,U x,U can)->void{for(int a=0;a<2;a++){int n=pc(x&lab[2*a]),m=pc(x&lab[2*a+1]);if(max(n,m)>2||n>pc((x|can)&lab[2*a+1])||m>pc((x|can)&lab[2*a]))return;}
 for(int i=0;i<34;i++)if(pc(x&N[i])+((x>>i)&1)>2)return;
 if(!can){cout<<x<<"\n";ct++;return;}
 int k=__builtin_ctzll(can);U b=1ULL<<k;dfs(dfs,x,can^b);dfs(dfs,x|b,can&~(b|ban[k]));};
 cout<<"PORT "<<j<<"\n";dfs(dfs,lo,free0);count+=ct;
 }cerr<<T<<" cols "<<count<<endl;
 }}
