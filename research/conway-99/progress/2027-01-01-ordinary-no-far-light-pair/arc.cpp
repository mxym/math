#include <bits/stdc++.h>
using namespace std;using U=unsigned long long;using B=unsigned __int128;int pc(B x){return __builtin_popcountll((U)x)+__builtin_popcountll((U)(x>>64));}B bt(int i){return B(1)<<i;}
struct Opt{U m,ban;array<int,35>r;int port;bool rm=false;};int main(int ac,char**av){ifstream a(av[1]),b(av[2]);int tt=-1;string ln;vector<vector<string>>world;while(getline(b,ln))if(ln.substr(0,4)=="CASE"){string temp;getline(b,temp);getline(b,temp);world.emplace_back();for(int j=0;j<84;j++){getline(b,temp);world.back().push_back(temp);}}
 vector<int>K;vector<U>G;vector<Opt>O;map<int,vector<int>>P;int t=-1,port;
 auto run=[&](){
 if(t<0)return; B outside=(bt(84)-1);for(int k:K)outside&=~bt(k);B A[85]{},E[85]{};const U full=(1ULL<<34)-1;
 for(int i=0;i<84;i++)for(int j=0;j<84;j++){if(world[t][i][j]=='1')E[i]|=bt(j);if(world[t][i][j]!='0')A[i]|=bt(j);}int known[85][85]{},elo[85][85]{},ehi[85][85]{};
 for(auto&[u,d]:P)for(auto&[v,c]:P){known[u][v]=pc(E[u]&E[v]&outside);elo[u][v]=(E[u]&bt(v))!=0;ehi[u][v]=(v==84||u==84)?u!=v:(A[u]&bt(v))!=0;}
 map<int,int>lost;int stage=0;for(;;){vector<int>bad;for(int j=0;j<O.size();j++){auto &m=O[j];if(m.rm)continue;auto u=m.port;array<int,35>l{},r{};bool ok=true;
  for(auto&[v,grp]:P){if(u==v&&v!=84)continue;U a0=full,a1=0;int N=0,S=0,S1=0;for(int k:grp){auto&n=O[k];if(n.rm)continue;
    int c=pc(n.m&m.m)+known[u][v];if(c>2-elo[u][v])continue;
    bool yes=ehi[u][v]&&c<2&&!(n.m&m.ban)&&!(m.m&n.ban);
    bool no=!elo[u][v];if(!no&&!yes)continue;
    N++;if(no)a0=0;else a0&=n.m;
    if(yes)a1|=n.m,S++;
    S1+=no;
   }
   if(!N){ok=false;break;}
   int nm=v==84?15-(u==84):1; // availability in anonymous port is deliberately relaxed
   for(int k=0;k<34;k++){l[k]+=(a0>>k&1)*nm;r[k]+=(a1>>k&1)*nm;}
   l[34]+=(!S1)*nm;r[34]+=(S>0)*nm;
  }
  if(ok)for(int k=0;k<35;k++)if(l[k]>m.r[k]||r[k]<m.r[k])ok=false;
  if(!ok)bad.push_back(j);
 }
 for(int j:bad)O[j].rm=true;lost[stage++]=bad.size();
 if(bad.empty())break;
 }cout<<"CASE "<<t;for(int k:K)cout<<" "<<k;cout<<"\nG";for(U n:G)cout<<" "<<n;cout<<"\n";int miss=0,count=0;
 for(auto&[u,grp]:P){cout<<"PORT "<<u<<"\n";int n=0;for(int j:grp)if(!O[j].rm){cout<<O[j].m<<"\n";n++;}if(!n)miss++;count+=n;}
 cerr<<t<<" columns "<<count<<" empty groups "<<miss<<" iterations:";for(auto[k,y]:lost)cerr<<" "<<y;cerr<<endl;};
 while(getline(a,ln)){istringstream ss(ln);string h;ss>>h;if(h=="CASE"){run();ss>>t;K.clear();G.clear();O.clear();P.clear();int k;while(ss>>k)K.push_back(k);}else if(h=="G"){U x;while(ss>>x)G.push_back(x);}else if(h=="PORT"){ss>>port;P[port];}else{U x=stoull(h);Opt o;o.port=port;o.m=x;o.ban=0;bool ok=true;for(int j=0;j<34;j++){int r=2-(x>>j&1)-pc(G[j]&x);o.r[j]=r;if(!r)o.ban|=1ULL<<j;if(r<0)ok=false;}
 o.r[34]=14-pc(x);if(ok&&o.r[34]>=0){P[port].push_back(O.size());O.push_back(o);}}}
 run();}
