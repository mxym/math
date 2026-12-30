#include<bits/stdc++.h>
#include<gmpxx.h>
extern bool needExact;bool Xrow(int site,int leaf,uint64_t v);
using namespace std;using U=unsigned long long;
unsigned char pcs[65536];struct InitPop{InitPop(){for(int k=1;k<65536;k++)pcs[k]=1+pcs[k&(k-1)];}} _initpop;int bc(unsigned u){return pcs[u&65535]+pcs[u>>16];}
struct V{int C,M,i;};vector<V> sites;unordered_map<int,vector<int>>roster;
vector<int> O,ii,gup[20];int oc[10],ow[10],C[16],Itype[16],ng[10],tar[10],room[10][10],pbit,lim=30000,cnt,done;int maskI[16],seen[16],nextx[16],ngroup,icnt=0,tab[16][1024],known4,picked4;vector<int>row[16];int mateI[16], NI=16, edgesI;unsigned long long currwd;
int codot[1024][10],hbin[1024][10];long long cntOut[5];int nodeMax;
#include "i3extfastpair.inc"
#include "istarcache.inc"
#include "i3speed.inc"
#include "i3fastprep.inc"
bool go(U wd){
 init33();currwd=wd;int z=0;memset(ng,0,sizeof ng);for(int i=0;i<10;i++)for(int j=0;j<i;j++)if(wd>>(z++)&1)ng[i]|=1<<j,ng[j]|=1<<i;
 int e=0;for(int i=0;i<10;i++)e+=bc(ng[i]);e/=2;e33=e;int aa=0;for(int i=0;i<10;i++)if(pbit>>i&1)aa+=bc(ng[i]&~pbit);assert(2+e/2-aa==2*edgesI);known4=5-e/4;
 for(int c=0;c<4;c++){int tt=0;for(int i=0;i<10;i++)tt+=oc[i]>>c&1;known4-=tt==4;}
 for(int i=0;i<10;i++){tar[i]=4+2*ow[i]+bc(pbit&ng[i])-bc(ng[i])/2;known4-=bc(ng[i])==4;
 for(int j=i+1;j<10;j++){int v=2-(ng[i]>>j&1)-bc(ng[i]&ng[j])-bc(oc[i]&oc[j]);if(v<0)return 0;room[i][j]=v;}}
 for(int k=0;k<NI;k++){row[k].clear();for(int w:roster[Itype[k]]){if(2*bc(w&pbit)-bc(w)!=2*(mateI[k]>=0))continue;if(mateI[k]>=0&&(bc(w)!=2||bc(w&pbit)!=2))continue;bool ok=true;for(int i=0;i<10;i++){if(bc(w&ng[i])+bc(oc[i]&C[k])+(w>>i&1)>2)ok=false;
 if(w>>i&1)for(int j=i+1;j<10;j++)if((w>>j&1)&&((ng[i]>>j&1)&&oc[i]&oc[j]))ok=false;}
 if(ok&&checkLocal(ii[k],w,mateI[k]<0?0:1<<mateI[k]))row[k].push_back(w);}if(row[k].empty())return false;}
 init33();cnt=0;done=0;picked4=0;if(known4<0)return false;return runCols();}
int main(int argc,char**argv){assert(argc>4);invpath=argv[4];loadinv();lim=atoi(argv[2]);oregfile=argv[3];int l;cin>>l;for(int i=0;i<l;i++){int c,C0,N0,v;cin>>c>>C0>>N0>>v;for(int j=0;j<c;j++)sites.push_back({C0,N0,i});}assert(sites.size()==99);int a;for(int i=0;i<9801;i++)cin>>a;
 ifstream f(argv[1]);int site,leaf,n;while(f>>site>>leaf>>n){for(int j=0;j<n;j++){int m;f>>m;roster[sites[site].i].push_back(m);}assert(!leaf);}
 for(int i=8;i<99;i++){auto s=sites[i];int v=bc(s.C)-bc(s.M);if(abs(v)==1){int k=O.size();O.push_back(i);ow[k]=v;oc[k]=s.C;if(v==1)pbit|=1<<k;}
 if(v==-2){int k=ii.size();assert(k<16);ii.push_back(i);Itype[k]=s.i;C[k]=s.C;nextx[k]=k&&Itype[k-1]==s.i?k-1:-1;}}
 assert(O.size()==10&&ii.size()==NI);fill(mateI,mateI+NI,-1);cin>>edgesI;for(int t=0;t<edgesI;t++){int x,y;cin>>x>>y;assert(x!=y&&mateI[x]==-1&&mateI[y]==-1);mateI[x]=y;mateI[y]=x;}for(int k=0;k<NI;k++){nextx[k]=-1;if(mateI[k]<0)for(int i=k-1;i>=0;i--)if(Itype[i]==Itype[k]&&mateI[i]<0){nextx[k]=i;break;}}int m;cin>>m;for(int k=0;k<m;k++){U wd;cin>>wd;stopReason=0;cnt=0;cfull=0;done=0;bool yes=go(wd);nodeMax=max(nodeMax,cnt);if(yes)cout<<"BUDGET "<<wd<<"\n";cntOut[yes?2:done?1:0]++;}cerr<<"20 doubles: "<<cntOut[0]<<" exact impossible / "<<cntOut[1]<<" extends / "<<cntOut[2]<<" budget, maxnodes "<<nodeMax<<" / core:";for(auto s:stages)cerr<<" "<<s;cerr<<" PSDcolExact "<<noExact[0]<<"/"<<noExact[1]<<"/"<<tryExact<<" ext "<<KernelTries<<"/"<<KernelNodes<<"/"<<KernelOpen<<" levels";for(auto z:countsCol)cerr<<" "<<z;cerr<<"\n";}

#include "pairproj.inc"
