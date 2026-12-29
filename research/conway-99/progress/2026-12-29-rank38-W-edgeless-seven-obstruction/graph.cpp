#include <bits/stdc++.h>
using namespace std;using u=uint32_t;
using ll=long long;

int pc(u x){return __builtin_popcount(x);}constexpr u ALL=(1u<<22)-1;int lab[22],G7[7][7]={{22,-6,-6,-6,-6,-6,-6},{-6,22,6,6,6,-6,-6},{-6,6,22,6,-6,6,-6},{-6,6,6,22,-6,-6,6},{-6,6,-6,-6,22,6,6},{-6,-6,6,-6,6,22,6},{-6,-6,-6,6,6,6,22}};u adj[22],edgeOK[22],bits[7],P,N;int cpart[7],cross[7];vector<pair<int,int>> ord;ll split,okSplit,valid,trial,thit,fin;bool early; 
int bit(int w,int i){return i? (w>>(6-i))&1:1-(w>>6);}
bool openedge(int a,int b){for(int i=0;i<7;i++)for(int j=0;j<i;j++)if(bit(a,i)!=bit(b,i)&&bit(a,j)!=bit(b,j)&&G7[i][j]*(2*bit(a,i)-1)*(2*bit(a,j)-1)<0)return false;return true;}
bool star(int i,u w){int mass=0;for(int k=0;k<7;k++){
 int v=pc(w&bits[k]);if(bit(lab[i],k))v=4-v;mass+=v;int sg=((P>>i&1)==bit(lab[i],k));int avail=sg?cpart[k]-2:9-cpart[k];if(v>avail)return 0;
 }return mass<=10;}
vector<u>opts[22];int dg[22];bool go(int d){
 if(d==11){valid++;for(int j=0;j<22;j++)if((N>>j&1)&&!star(j,adj[j]))return 0;trial++;
 for(int a=0;a<22;++a)for(int b=0;b<a;++b)if(pc(adj[a]&adj[b])>2)return 0;
 fin++;cerr<<"G "<<P;for(int i=0;i<22;i++)cerr<<" "<<lab[i];for(int i=0;i<22;i++)cerr<<" "<<adj[i];cerr<<std::endl;return early;}
 int i=ord[d].second;for(u w:opts[i]){bool ok=1;
  for(int j=0;j<d;j++)if(pc(w&adj[ord[j].second])>2){ok=0;break;}if(!ok)continue;
  for(int j=0;j<22;j++)if((N>>j&1)&&((w>>j&1)?dg[j]>=4:(4-dg[j])>10-d)){ok=0;break;}if(!ok)continue;
  for(u s=w;s;s&=s-1){int j=__builtin_ctz(s);adj[j]|=1u<<i;dg[j]++;}adj[i]=w;
  if(go(d+1))return true;
  for(u s=w;s;s&=s-1){int j=__builtin_ctz(s);adj[j]^=1u<<i;dg[j]--;}adj[i]=0;
 }return false;}
bool run(u U){P=U;N=ALL^P;for(int k=0;k<7;k++){cpart[k]=pc(P&bits[k]);if(cpart[k]<2||cpart[k]>9)return false;}split++;for(int i=0;i<22;i++)if(pc(edgeOK[i]&((U>>i&1)?N:P))<4)return false;
 ord.clear();for(int i=0;i<22;i++){u X=edgeOK[i]&((U>>i&1)?N:P);opts[i].clear();for(u a=X;a;a=(a-1)&X)if(pc(a)==4&&star(i,a))opts[i].push_back(a);if(!opts[i].size())return false;if(U>>i&1)ord.push_back({(int)opts[i].size(),i});}
 okSplit++;sort(ord.begin(),ord.end());memset(adj,0,sizeof adj);memset(dg,0,sizeof dg);return go(0);}
bool partitions(int idx,int need,u mask){if(!need)return run(mask);if(22-idx<need)return false;
 for(int i=idx;i<=22-need;i++){if(i>idx&&lab[i-1]==lab[i])continue;if(partitions(i+1,need-1,mask|(1u<<i)))return true;}return false;}
int main(int argc,char**argv){early=argc<2||atoi(argv[1]);
 for(int n=0;cin>>lab[0];n++){for(int i=1;i<22;i++)cin>>lab[i];memset(bits,0,sizeof bits);memset(edgeOK,0,sizeof edgeOK);for(int i=0;i<22;i++){for(int k=0;k<7;k++)bits[k]|=(u)bit(lab[i],k)<<i;for(int j=0;j<i;j++)if(openedge(lab[i],lab[j])){edgeOK[i]|=1u<<j;edgeOK[j]|=1u<<i;}}split=okSplit=valid=trial=fin=0;
 partitions(0,11,0);cout<<n<<" "<<split<<" "<<okSplit<<" "<<valid<<" "<<trial<<" "<<fin<<endl;}}
