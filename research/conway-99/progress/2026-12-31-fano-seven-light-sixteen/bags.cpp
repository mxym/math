#include <bits/stdc++.h>
using namespace std;int k,b,h,used[8],idx[8][8],cnt[28],pc[256],tval[28],n=0,blocks[14],sizes[256],e[256][15];vector<int> opts[28];string S;int nb=0;long long nodes=0,cap=250000;
set<vector<int>> good;bool dfs(int m,int rem){
 if(++nodes>cap)abort();
 if(!rem){int singles=4*k-m; // m counts incidences already consumed
 if(nb+singles<=14){vector<int> v(blocks,blocks+nb);for(int i=0;i<k;i++)for(int j=used[i];j<4;j++)v.push_back(1<<i);v.resize(14,0);sort(v.begin(),v.end());good.insert(v);}return false;}
 if(nb>=14)return false;
 vector<int> best;int limit=999;
 for(int u=0;u<n;u++)if(cnt[u]){
  vector<int> v;for(int s:opts[u]){bool ok=true;for(int z=s;z;z&=z-1)if(used[__builtin_ctz(z)]>=4){ok=false;break;}if(ok)for(int i=0;i<sizes[s];i++)if(!cnt[e[s][i]]){ok=false;break;}if(ok&&pc[s]>=3)for(int j=0;j<nb;j++)if(pc[s&blocks[j]]>=3){ok=false;break;}if(ok)v.push_back(s);}
  if(v.empty())return false;if((int)v.size()<limit){best.swap(v);limit=best.size();}
 }
 for(int s:best){for(int i=0;i<sizes[s];i++)cnt[e[s][i]]--;for(int z=s;z;z&=z-1)used[__builtin_ctz(z)]++;blocks[nb++]=s;bool v=dfs(m+pc[s],rem-sizes[s]);nb--;for(int z=s;z;z&=z-1)used[__builtin_ctz(z)]--;for(int i=0;i<sizes[s];i++)cnt[e[s][i]]++;if(v)return true;}return false;}
int main(int ac,char**av){if(ac>1)cap=atoll(av[1]);map<pair<int,int>,pair<int,int>> tab;int timeout=0;for(int s=0;s<256;s++)pc[s]=__builtin_popcount((unsigned)s);while(cin>>k>>b>>h>>S){n=0;int s=-1;for(int i=0;i<k;i++)for(int j=i+1;j<k;j++){int t=S[++s]-'0';idx[i][j]=idx[j][i]=n;cnt[n]=t==4?2:t==2?1:0;tval[n]=t;opts[n++].clear();}
 for(int s=(1<<k)-1;s>=0;s--){if(pc[s]<2||pc[s]>6)continue;sizes[s]=0;bool ok=true;for(int i=0;i<k;i++)if(s>>i&1){int deg=0;for(int j=0;j<k;j++)if(i!=j&&(s>>j&1)){int y=idx[i][j];if(!cnt[y])ok=false;if(cnt[y]==2)deg++;if(i<j)e[s][sizes[s]++]=y;}
 if(deg>3)ok=false;for(int j=0;j<i;j++)if((s>>j&1)&&cnt[idx[i][j]]==1)for(int r=0;r<j;r++)if((s>>r&1)&&cnt[idx[r][j]]==1&&cnt[idx[r][i]]==1)ok=false;}
 if(ok)for(int j=0;j<sizes[s];j++)opts[e[s][j]].push_back(s);}
 for(int i=0;i<n;i++)sort(opts[i].begin(),opts[i].end(),[&](int x,int y){return pc[x]>pc[y];});
 nodes=0;bool ok=dfs(0,b+2*h);auto&v=tab[{b,h}];v.first++;if(ok){v.second++;cout<<k<<' '<<b<<' '<<h<<' '<<S<<'\n';}if(nodes>cap)timeout++;}
 for(auto v:good){for(int t:v)cout<<t<<" ";cout<<char(10);}for(auto [k,v]:tab)cerr<<k.first<<'/'<<k.second<<':'<<v.first<<'/'<<v.second<<' ';cerr<<" timeouts "<<timeout<<endl;}
