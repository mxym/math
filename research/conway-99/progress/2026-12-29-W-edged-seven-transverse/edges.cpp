#include <bits/stdc++.h>

using namespace std;using u=unsigned;int pc(u x){return __builtin_popcount(x);}int lo(u x){return __builtin_ctz(x);}const u ALL=(1u<<22)-1;int lab[22],G7[7][7]={{22,-6,-6,-6,-6,-6,-6},{-6,22,6,6,6,-6,-6},{-6,6,22,6,-6,6,-6},{-6,6,6,22,-6,-6,6},{-6,6,-6,-6,22,6,6},{-6,-6,6,-6,6,22,6},{-6,-6,-6,6,6,6,22}};u bits[7],good[22];int B(int w,int i){return i?(w>>(6-i))&1:1-(w>>6);}
bool clean(int x,int y){for(int i=0;i<7;++i)for(int j=0;j<i;++j)if(B(x,i)!=B(y,i)&&B(x,j)!=B(y,j)&&G7[i][j]*(2*B(x,i)-1)*(2*B(x,j)-1)<0)return 0;return 1;}
bool star(int i,u w,int k,u P){int sum=0;for(int j=0;j<7;j++){int d=pc(w&(B(lab[i],j)?~bits[j]:bits[j]))-k;if(d<0)return false;sum+=d;if(P){int z=pc(P&bits[j]);int avail=(((P>>i&1)==B(lab[i],j))?z-2:9-z);if(d>avail)return false;}}return sum<=10-2*k;}
struct Eq{int i,h;u ix;bool operator==(Eq const&x)const{return i==x.i&&h==x.h;}};
using Eset=vector<Eq>;
vector<u> opts[22];vector<pair<int,int>> ord;u extP[22];int deg[22],need[22];u adj[22],npos;long long runN,stN,gN;bool early=true;
bool solve(int d){if(d==11){for(int j=0;j<22;++j)if(!((npos>>j)&1)&&(!star(j,adj[j]&npos,deg[j],npos)))return false;unsigned a[22];for(int j=0;j<22;++j)a[j]=extP[j]|adj[j];for(int j=0;j<22;j++)for(int l=0;l<j;l++){int w=pc(a[j]&a[l]);if(w>2-!!(a[j]&(1u<<l)))return false;if((extP[j]&(1u<<l))&&w!=1)return false;} gN++;return early;}
int i=ord[d].second;for(u w:opts[i]){bool ok=true;u tmp=extP[i]|w;
 for(int j=0;j<22;j++)if(j!=i){int known=pc(tmp&(adj[j]|extP[j]));int cap=2-!!(tmp&(1u<<j));if(known>cap){ok=0;break;}if(!((npos>>j)&1)&&(need[j]<(int)(w>>j&1)||need[j]-(int)(w>>j&1)>10-d)){ok=0;break;}}
 if(!ok)continue;
 for(u s=w;s;s&=s-1){int j=lo(s);adj[j]|=1u<<i;need[j]--;}adj[i]=w;
 if(solve(d+1))return true;for(u s=w;s;s&=s-1){int j=lo(s);adj[j]^=1u<<i;need[j]++;}adj[i]=0;
}return false;}
bool check(u P,Eset const&ep,Eset const&en){u N=ALL^P;npos=P;memset(extP,0,sizeof extP);auto add=[](Eq e){extP[e.i]|=1u<<e.h;extP[e.h]|=1u<<e.i;};for(auto e:ep)add(e);for(auto e:en)add(e);
for(int j=0;j<7;j++){int n=pc(bits[j]&P);if(n<2||n>9)return 0;}
for(int i=0;i<22;++i){deg[i]=pc(extP[i]);need[i]=4+deg[i];if(pc(good[i]&((P>>i&1)?N:P))<need[i])return 0;}runN++;
ord.clear();for(int i=0;i<22;i++)if(P>>i&1){u cand=good[i]&N;opts[i].clear();for(u w=cand;w;w=(w-1)&cand)if(pc(w)==need[i]&&star(i,w,deg[i],P)){opts[i].push_back(w);}if(opts[i].empty())return 0;ord.push_back({opts[i].size(),i});}
for(int j=0;j<22;j++)if(N>>j&1){u cand=good[j]&P;bool ok=0;for(u w=cand;w;w=(w-1)&cand)if(pc(w)==need[j]&&star(j,w,deg[j],P)){ok=true;break;}if(!ok)return false;}
stN++;sort(ord.begin(),ord.end());memset(adj,0,sizeof adj);return solve(0);}
long long cnt[2][3];bool go(int nedge){vector<Eq> E;for(int i=0;i<22;i++)for(int j=0;j<i;j++)if((lab[i]^lab[j])==127){E.push_back({i,j,(1u<<i)|(1u<<j)});}
vector<Eset> rr;if(nedge==1){for(auto&e:E)rr.push_back({e});}else for(int i=0;i<(int)E.size();i++)for(int j=0;j<i;j++)rr.push_back({E[i],E[j]});
for(int ip=0;ip<(int)rr.size();ip++)for(int in=0;in<ip;in++){u ap=0,an=0;for(auto e:rr[ip])ap|=e.ix;for(auto e:rr[in])an|=e.ix;if(ap&an)continue;u free=ALL^(ap|an);bool possible=true;
 for(int i=0;i<22;i++){int k=0;u opp=0;if(ap>>i&1){opp=ALL^ap;for(auto e:rr[ip])k+=!!(e.ix&(1u<<i));}else if(an>>i&1){opp=ALL^an;for(auto e:rr[in])k+=!!(e.ix&(1u<<i));}else continue;if(pc(opp&good[i])<4+k){possible=0;break;}}if(!possible)continue;
 for(u s=free;s;s=(s-1)&free){u P=ap|s;if(pc(P)==11&&check(P,rr[ip],rr[in]))return true;}
}return false;}
int main(int argc,char**argv){int e=argc>=2?atoi(argv[1]):1;int row=0;while(cin>>lab[0]){for(int i=1;i<22;i++)cin>>lab[i];memset(bits,0,sizeof bits);memset(good,0,sizeof good);for(int i=0;i<22;i++){for(int k=0;k<7;k++)bits[k]|=B(lab[i],k)<<i;for(int j=0;j<i;j++)if(clean(lab[i],lab[j])){good[i]|=1u<<j;good[j]|=1u<<i;}}
runN=stN=gN=0;bool a=go(e);cout<<row++<<" "<<a<<" "<<runN<<" "<<stN<<" "<<gN<<endl;}}
