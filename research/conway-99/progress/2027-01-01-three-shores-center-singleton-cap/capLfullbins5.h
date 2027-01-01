struct BR{U v;array<int,3> d;}; long long binstage[7],bnGuard=200000;vector<BR> bcan[3];vector<vector<int>> BT[3];int wgt[3][3],bx[48],bl[48],NP,sel[5],szg[3],remain[48][48];U gl[48],neg0;int nodb;
bool btmat(int k,int g,int d,int need,int avail){
 if(!need)return true;if(2*need>pc(avail))return false;
 int i=__builtin_ctz(avail);int v=avail^(1<<i);U vi=bcan[g][sel[i]].v;
 for(int t=v;t;t&=t-1){int j=__builtin_ctz(t);U vj=bcan[g][sel[j]].v;
 if(pc(vi&vj)!=1)continue;bool ok=true;
 for(U x=vi;x;x&=x-1){int a=at(x);if(pc(vj&gl[a])+int(vj>>a&1)>1){ok=false;break;}}
 for(U x=vj;x;x&=x-1){int a=at(x);if(pc(vi&gl[a])+int(vi>>a&1)>1){ok=false;break;}}
 if(ok&&btmat(k,g,d,need-1,v^(1<<j)))return true;}return false;
}
int bd(int g,int d,int mx){
 if(++nodb>bnGuard)return -1;
 if(d==szg[g]){int cnt[3]={},pay=0;for(int j=0;j<d;j++){const auto &r=bcan[g][sel[j]];
 for(int k=0;k<3;k++)cnt[k]+=r.d[k];if(r.d[g])pay|=1<<j;}
 for(int k=0;k<3;k++)if(cnt[k]!=wgt[g][k]*(1+(k==g)))return 0;
 if(!btmat(0,g,d,wgt[g][g],pay))return 0;
 BT[g].push_back(vector<int>(sel,sel+d));return (int)BT[g].size()>=mx;}
 U no=0,yes=0;for(int i=0;i<NP;i++){if(bx[i]==0)no|=bi(i);else if(bx[i]==szg[g]-d)yes|=bi(i);}
 for(int h=d?sel[d-1]+1:0;h<int(bcan[g].size());h++){
 auto &r=bcan[g][h];if((r.v&no)||(yes&~r.v))continue;
 bool ok=true;for(int j=0;j<d;j++)if(pc(r.v&bcan[g][sel[j]].v)>2){ok=false;break;}if(!ok)continue;
 for(U t=r.v;t;t&=t-1)for(U z=t;z;z&=z-1)if(remain[at(t)][at(z)]<=0)ok=false;if(!ok)continue;
 for(U t=r.v;t;t&=t-1){--bx[at(t)];for(U z=t;z;z&=z-1)--remain[at(t)][at(z)];}
 sel[d]=h;int ret=bd(g,d+1,mx);
 for(U t=r.v;t;t&=t-1){++bx[at(t)];for(U z=t;z;z&=z-1)++remain[at(t)][at(z)];}
 if(ret)return ret;}
 return 0;
}
#include "capLfullB5.h"
#include "capLanchor.h"
bool pool(U G[],int N,int MM[][48],int a[][4]){
 bool incmpl=false;int nb[3]={3,3,3+c};copy(nb,nb+3,szg);NP=N;copy(G,G+N,gl);U TRI=x|y|s;
 U old[3];for(int p=0;p<3;p++)old[p]=G[yy[p]]&~TRI;
 for(int r=0;r<3;r++)for(int j=0;j<3;j++){
 int unmatched=0;for(U t=old[j];t;t&=t-1){int k=pc(G[at(t)]&old[r]);if(k>1)return false;unmatched+=1-k;}
 int v=nb[r]-unmatched;if(v<0||(r==j&&v%2))return false;wgt[r][j]=v/(1+int(r==j));}
 for(int r=0;r<3;r++){
 int bank=0;for(int i=21;i<28;i++)bank+=a[i][r];for(int i=29;i<n0;i++)bank-=a[i][r];
 if(bank!=accumulate(wgt[r],wgt[r]+3,wgt[r][r]))return false;
 for(int j=0;j<=r;j++){if(wgt[r][j]!=wgt[j][r])return false;
 int spent=0;for(int i=0;i<N;i++)spent+=r==j?(a[i][r]*(a[i][r]-1)/2):(a[i][r]*a[i][j]);
 int up=r==j?nb[r]*(nb[r]-1):2*nb[r]*nb[j];if(spent>up-wgt[r][j])return false;}
 }binstage[0]++;for(int u=0;u<2;u++)if(!projwing[u].prep(G,N,a,wgt,nb,u))return false;
 U bb=bits(29,n0);U Nstar=((dm^x)^y)|bits(n0,N);
 for(int r=0;r<3;r++){
  U allow=0;for(int i=0;i<N;i++)if(a[i][r])allow|=bi(i);
  vector<U> leg[8];vector<int> pp;for(U t=Nstar&allow;t;t&=t-1)pp.push_back(at(t));U root=bi(yy[r]);
  for(int k=0;k<(1<<int(pp.size()));k++){int m=__builtin_popcount(k);if(m<2||m>5)continue;U b=0;for(int z=k;z;z&=z-1)b|=bi(pp[__builtin_ctz(z)]);leg[m].push_back(b);}
  bcan[r].clear();BT[r].clear();for(U h=bb&allow;;h=(h-1)&bb&allow){for(U nm:leg[2+pc(h)+(r==2)]){
   U v=nm|root|h;int dk=pc(v&dm);if(dk>3||!reflectRow(v))continue;array<int,3>C;int sum=0;bool ok=true;
   for(int j=0;j<3;j++){int rr=yy[j];C[j]=(2-(r==j))-pc(v&G[rr]);if(C[j]<0||C[j]>1)ok=false;sum+=C[j];}
   if(!ok||sum!=dk-pc(h))continue;
   for(U t=v;t&&ok;t&=t-1)for(U z=t;z;z&=z-1)if(MM[at(t)][at(z)]==0){ok=false;break;}
   for(int j=0;ok&&j<N;j++)if(pc(v&G[j])>2-int(v>>j&1))ok=false;
   if(ok&&projwing[0].test(v,r,C,nb)&&projwing[1].test(v,r,C,nb))bcan[r].push_back({v,C});
  }if(!h)break;}
  for(int i=0;i<N;i++){bx[i]=a[i][r];for(int j=i;j<N;j++)remain[i][j]=MM[i][j];}
  nodb=0;int z=bd(r,0,2600);if(!z&&BT[r].empty())return false;if(z){binstage[5]++;incmpl=true;}
  binstage[r+1]++;
 }if(incmpl){binstage[4]++;return true;}bool z=farB.run(G,N,MM);if(z&&farB.budget)binstage[6]++;return z;
}
