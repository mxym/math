#include <bits/stdc++.h>
using namespace std;int pc(int x){return __builtin_popcount((unsigned)x);}int E[3]={3,12,48},w,mode;long long raw=0,noc=0,n1=0,n2=0,leaf=0;long long bad[16]={};int maxprint=10;
int tris[256],es=0;struct El{int v[2]; vector<pair<int,int>> req;int ban=0;};vector<El>opts;int needed[128],lim[128],used[128],numreq,eqs=0;vector<int>inc[128],chosen,fixedb;vector<pair<int,int>>ff;int freeleft=0;
int par(int m){int r=0;for(int i=0;i<3;i++)r|=(pc(m&E[i])%2)<<i;return r;}
int pairs8[8][8],trips[8][8][8];int shortrep[8]={};int srcWedge[4]={};
bool full(int depth){
 vector<int>B=fixedb;vector<pair<int,int>>F=ff;for(int ix:chosen){int i=B.size();B.push_back(opts[ix].v[0]);B.push_back(opts[ix].v[1]);F.push_back({i,i+1});}
 int M[27]={};for(int e:E){int x=__builtin_ctz(e),y=__builtin_ctz(e&(e-1));M[x]|=1<<y;M[y]|=1<<x;}
 for(int j=0;j<19;j++)for(int t=0;t<8;t++)if(B[j]>>t&1){M[8+j]|=1<<t;M[t]|=1<<(8+j);}
 for(auto [i,j]:F){M[8+i]|=1<<(8+j);M[8+j]|=1<<(8+i);}
 for(int i=0;i<27;i++)for(int j=0;j<i;j++)if(pc(M[i]&M[j])>2-(M[i]>>j&1)){bad[0]++;return false;}noc++;
 const unsigned all=(1u<<27)-1;
 int sumcost=0;
 for(int ee:E){int x=__builtin_ctz(ee),y=__builtin_ctz(ee&(ee-1));int pos=ee|((all^255)&~(M[x]|M[y]));int cap=M[x]&M[y];int neg=(255^ee)|cap;int iso=0; vector<int>caph;for(int i=0;i<27;i++)if(pos>>i&1){int n=M[i]&pos;if(pc(n)>1)return false;if(!n)iso|=1<<i;else if(__builtin_ctz(n)<i)caph.push_back(M[i]&M[__builtin_ctz(n)]);}
 if(pc(iso)!=2||pc(pos)!=8||pc(neg)!=7){bad[1]++;return false;}
 for(int i=0;i<27;i++)if(pos>>i&1)for(int j=0;j<i;j++)if(pos>>j&1){if(((1<<i)|(1<<j))!=iso&&((M[i]&M[j])&~neg)){bad[2]++;return false;}}
 // All remaining negative vertices of Y_e must be old Y-zero sites adjacent to one endpoint of e.
 // Their internal degree is completely determined by number of positive neighbors. Test all already pinned negative stations.
 int wx=0;for(int i=0;i<27;i++)if(neg>>i&1){int d=pc(M[i]&pos)-2; if(d<0||d>2||pc(M[i]&neg)>d||((d==2)!=((M[i]&iso)==iso))||(!d&&(M[i]&iso))){bad[3]++;return false;}wx+=d==2;}
 if(wx>2){bad[4]++;return false;}
 }
 n1++;
 if(n1<=maxprint){cout<<"B";for(int b:B)cout<<" "<<b;cout<<" F";for(auto [i,j]:F)cout<<" "<<i<<","<<j;cout<<"\n";}
 return true;
}
void scan(int picked){
 if(picked==freeleft){for(int j=0;j<eqs;j++)if(used[j]!=needed[j])return;raw++;full(1);return;}
 int best=-1,mn=1e9;vector<int>choices;
 for(int j=0;j<eqs;j++)if(used[j]<needed[j]){
  vector<int>c;int supply=0;
  for(int k:inc[j])if(!opts[k].ban){bool ok=1;int gain=0;for(auto [d,v]:opts[k].req){if(used[d]+v>lim[d]){ok=0;break;}if(d==j)gain=v;}if(ok){c.push_back(k);supply+=gain;}}
  if(supply<needed[j]-used[j])return;
  if(c.size()<mn){mn=c.size();best=j;choices=move(c);}
 }
 if(best<0)return;
 vector<int>block;for(int k:choices){opts[k].ban++;block.push_back(k);for(auto[d,v]:opts[k].req)used[d]+=v;chosen.push_back(k);scan(picked+1);chosen.pop_back();for(auto[d,v]:opts[k].req)used[d]-=v;}for(int k:block)opts[k].ban--;
}
void addblock(int *arr,int m){for(int i=0;i<8;i++)if(m>>i&1){arr[i]++;for(int j=0;j<i;j++)if(m>>j&1){arr[pairs8[i][j]]++;for(int k=0;k<j;k++)if(m>>k&1)arr[trips[i][j][k]]++;}}}
void run(vector<int>base){fixedb=base;ff.clear();if(w){ff={{0,1},{0,2}};}fill(used,used+128,0);for(int m:fixedb)addblock(used,m);
 opts.clear();for(auto &l:inc)l.clear();
 for(int u=0;u<256;u++)if(pc(u)==3&&pc(u&192)<=1)for(int v=u+1;v<256;v++)if(pc(v)==3&&pc(v&192)<=1&&par(u)==par(v)&&pc(u&v)<=1){
  int cnt[128]={};addblock(cnt,u);addblock(cnt,v);bool ok=1;El c;c.v[0]=u;c.v[1]=v;
  for(int p=0;p<3;p++)if(!((u|v)&E[p]))cnt[36+p]++;
  for(int j=0;j<numreq;j++)if(cnt[j]){if(cnt[j]+used[j]>lim[j])ok=0;c.req.push_back({j,cnt[j]});} if(!ok)continue;
  int k=opts.size();for(auto[j,d]:c.req)inc[j].push_back(k);opts.push_back(c);
 }
 if(w){for(int p=0;p<3;p++)for(auto [i,j]:ff)if(!((fixedb[i]|fixedb[j])&E[p]))used[36+p]++;}
 freeleft=8-2*w;scan(0);
}
int main(int ac,char**av){w=stoi(av[1]);mode=ac>2?stoi(av[2]):0;maxprint=ac>3?stoi(av[3]):10;
 for(int i=0;i<8;i++)needed[i]=lim[i]=i<6?7:6;int n=8;for(int i=0;i<8;i++)for(int j=0;j<i;j++){pairs8[i][j]=n;int e=(1<<i)|(1<<j);needed[n]=lim[n]=e==192?w:(e==3||e==12||e==48)?1:2;n++;}for(int j=0;j<3;j++){needed[n]=lim[n]=2;n++;}eqs=n;
 for(int i=0;i<8;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){trips[i][j][k]=n;lim[n++]=1;}numreq=n;
 if(!w){if(mode==0)run({3,12,48});else if(mode==1)run({3,20,40});else run({5,18,40});}
 else{int leaf1=76,leaf2= mode?176:112;vector<int>tw;for(int z=0;z<64;z++)if(pc(z)==2&&z!=3&&z!=12&&z!=48)tw.push_back(z);
 for(int i=0;i<(int)tw.size();i++)for(int j=i+1;j<(int)tw.size();j++)for(int k=j+1;k<(int)tw.size();k++)for(int t=k+1;t<(int)tw.size();t++){vector<int>a={tw[i],tw[j],tw[k],tw[t]};bool ok=true;for(int h=0;h<6;h++){int s=0;for(int z:a)s+=z>>h&1;if(s!=(h<2?2:1))ok=false;}if(ok)run({195,leaf1,leaf2,a[0],a[1],a[2],a[3]});}}
 cerr<<w<<" "<<mode<<" raw "<<raw<<" codeg "<<noc<<" neighbors "<<n1<<" price";for(int j=0;j<5;j++)cerr<<" "<<bad[j];cerr<<endl;
}
