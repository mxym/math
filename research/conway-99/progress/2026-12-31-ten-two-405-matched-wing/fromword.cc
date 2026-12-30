#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;
int bc(unsigned u){return __builtin_popcount(u);}
struct V{int C,M,i;};vector<V> sites;unordered_map<int,vector<int>>roster;
vector<int> O,ii,gup[20];int oc[10],ow[10],C[16],Itype[16],ng[10],tar[10],room[10][10],pbit,lim=30000,cnt,done;int maskI[16],seen[16],nextx[16],ngroup,icnt=0,tab[16][1024],known4,picked4;vector<int>row[16];int NI=15;unsigned long long currwd;
int codot[1024][10],hbin[1024][10];long long cntOut[5];int nodeMax;
bool accept(int k,int w){
 if(nextx[k]>=0 && seen[nextx[k]] && w<maskI[nextx[k]])return false;
 if(bc(w)==4&&picked4>=known4)return false;
 for(int b=w;b;b&=b-1){int i=__builtin_ctz((unsigned)b);if(tar[i]<=0)return false;
 for(int f=b&(b-1);f;f&=f-1){int j=__builtin_ctz((unsigned)f);if(!room[i][j])return false;}}
 for(int i=0;i<NI;i++)if(seen[i] && bc(maskI[i]&w)+bc(C[i]&C[k])>2)return false;
 return true;}
void modify(int w,int s){picked4+=s*(bc(w)==4);for(int b=w;b;b&=b-1){int i=__builtin_ctz((unsigned)b);tar[i]-=s;for(int f=b&(b-1);f;f&=f-1){int j=__builtin_ctz((unsigned)f);room[i][j]-=s;}}}
#include "ifix.inc"
#include "iall.inc"
bool finish(){for(int i=0;i<10;i++)if(tar[i])return false;if(!full33())return false;done+=!stopReason;return true;}
bool search(int dep){
 if(++cnt>lim)return true;if(dep==NI)return finish();
 int lo[10]={},hi[10]={};int ks=-1;vector<int>opts;
 for(int k=0;k<NI;k++)if(!seen[k]){
 vector<int>u;int a=0,b=1023;for(int w:row[k])if(accept(k,w))u.push_back(w),a|=w,b&=w;
 if(u.empty())return false;for(int h=0;h<10;h++){lo[h]+=b>>h&1;hi[h]+=a>>h&1;}
 if((nextx[k]<0||seen[nextx[k]])&&(ks<0||u.size()<opts.size()))ks=k,swap(opts,u);}
 for(int h=0;h<10;h++)if(tar[h]<lo[h]||tar[h]>hi[h])return false;
 assert(ks>=0);
 sort(opts.begin(),opts.end(),[](int x,int y){int a=0,b=0;for(int i=0;i<10;i++)a+=(x>>i&1)*tar[i],b+=(y>>i&1)*tar[i];return a!=b?a>b:x<y;});
 for(int w:opts){maskI[ks]=w;seen[ks]=1;modify(w,1);auto z=search(dep+1);modify(w,-1);seen[ks]=0;if(z)return true;}return false;}
bool go(U wd){
 currwd=wd;int z=0;memset(ng,0,sizeof ng);for(int i=0;i<10;i++)for(int j=0;j<i;j++)if(wd>>(z++)&1)ng[i]|=1<<j,ng[j]|=1<<i;
 int e=0;for(int i=0;i<10;i++)e+=bc(ng[i]);e/=2;e33=e;known4=5-e/4;
 for(int c=0;c<4;c++){int tt=0;for(int i=0;i<10;i++)tt+=oc[i]>>c&1;known4-=tt==4;}
 for(int i=0;i<10;i++){tar[i]=4+2*ow[i]+bc(pbit&ng[i])-bc(ng[i])/2;known4-=bc(ng[i])==4;
 for(int j=i+1;j<10;j++){int v=2-(ng[i]>>j&1)-bc(ng[i]&ng[j])-bc(oc[i]&oc[j]);if(v<0)return 0;room[i][j]=v;}}
 for(int k=0;k<NI;k++){row[k].clear();for(int w:roster[Itype[k]]){if(bc(w)!=2*bc(w&pbit))continue;bool ok=true;for(int i=0;i<10;i++){if(bc(w&ng[i])+bc(oc[i]&C[k])+(w>>i&1)>2)ok=false;
 if(w>>i&1)for(int j=i+1;j<10;j++)if((w>>j&1)&&((ng[i]>>j&1)&&oc[i]&oc[j]))ok=false;}
 if(ok)row[k].push_back(w);}if(row[k].empty())return false;}
 cnt=0;done=0;picked4=0;return runCols();}
int main(int argc,char**argv){assert(argc>4);invpath=argv[4];loadinv();lim=atoi(argv[2]);maxLoop=1000000000LL;capfull=1000000;oregfile=argv[3];int l;cin>>l;for(int i=0;i<l;i++){int c,C0,N0,v;cin>>c>>C0>>N0>>v;for(int j=0;j<c;j++)sites.push_back({C0,N0,i});}assert(sites.size()==99);int a;for(int i=0;i<9801;i++)cin>>a;
 ifstream f(argv[1]);int site,leaf,n;while(f>>site>>leaf>>n){for(int j=0;j<n;j++){int m;f>>m;roster[sites[site].i].push_back(m);}assert(!leaf);}
 for(int i=8;i<99;i++){auto s=sites[i];int v=bc(s.C)-bc(s.M);if(abs(v)==1){int k=O.size();O.push_back(i);ow[k]=v;oc[k]=s.C;if(v==1)pbit|=1<<k;}
 if(v==-2){int k=ii.size();assert(k<16);ii.push_back(i);Itype[k]=s.i;C[k]=s.C;nextx[k]=k&&Itype[k-1]==s.i?k-1:-1;}}
 assert(O.size()==10&&ii.size()==NI);int m;cin>>m;for(int k=0;k<m;k++){U wd;cin>>wd;stopReason=0;cnt=0;cfull=0;done=0;bool yes=go(wd);nodeMax=max(nodeMax,cnt);if(yes)cout<<"BUDGET "<<wd<<"\n";cntOut[yes?2:done?1:0]++;}cerr<<"wing rejections "; for(auto nr:wingReject)cerr<<nr<<" ";cerr<<" / capped "<<wingOpen<<" / wingnodes "<<wingNodes<<"\n";cerr<<"19 independent: "<<cntOut[0]<<" exact impossible / "<<cntOut[1]<<" extends / "<<cntOut[2]<<" budget, maxnodes "<<nodeMax<<" / core:";for(auto s:stages)cerr<<" "<<s;cerr<<" PSDcol "<<totalstrict[0]<<"/"<<numR[0]<<" "<<totalstrict[1]<<"/"<<numR[1]<<" levels";for(auto z:countsCol)cerr<<" "<<z;cerr<<"\n";}
