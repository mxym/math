#include "geometry.hpp"
int testG(K&k){
 full++;for(int i=0;i<12;i++)tau[i]=pc(A[i])/2;
 for(int i=0;i<12;i++){dem[i]=4-tau[i];for(int z=A[i];z;z&=z-1)dem[i]-=tau[lo(z)]-1;if(dem[i]<k.D[i])return 0;for(int j=0;j<i;j++){df[i][j]=2-(A[i]>>j&1)-pc(A[i]&A[j]);if(df[i][j]<k.fc[i][j])return 0;}}
 int ht4=k.u4,ht6=k.u6,j6=0;for(int i=0;i<12;i++){ht4+=tau[i]==2; ht6+=tau[i]==3;j6+=tau[i]==3;}
 if(ht6>3||j6&&ht6>1||ht4+3*ht6>12-edgeO/4)return 0;
 cank++;
 if(!shifts(k)||!prepReceipts(k)||!transfers(k)||!admitG(k))return 0;
 for(int j=0;j<14;j++)cout<<k.a[j]<<' ';for(int j=0;j<14;j++)cout<<k.f[j]<<' ';for(int j=0;j<12;j++)cout<<A[j]<<(j==11?'\n':' ');
 return 0;
}
bool rec(int mask,int use,int left,K&k){
 node++;if(++nodeb>tmax){budget=true;return true;}if(!mask)return !left &&testG(k);
 int sel=-1,poss=99999;vector<int>ls;
 for(int z=mask;z;z&=z-1){int i=lo(z);vector<int>vs;for(int m:sp1[i]){int e=pc(m&(i<6?4032:63));if(i<6&&e>left)continue;if(((m^A[i])&use)!=0)continue;bool ok=true;
  for(int v=use;v;v&=v-1){int j=lo(v);if(pc(m&A[j])+(m>>j&1)+k.fc[max(i,j)][min(i,j)]>2){ok=false;break;}}
  if(ok)vs.push_back(m);
 }if(vs.empty())return false;if(vs.size()<poss){poss=vs.size();sel=i;ls=move(vs);if(poss==1)break;}}
 int old=A[sel];for(int m:ls){for(int v=mask^(1<<sel);v;v&=v-1){int j=lo(v);A[j]|=(m>>j&1)<<sel;}A[sel]=m;
  if(rec(mask^(1<<sel),use|(1<<sel),left-(sel<6?pc(m>>6):0),k))return true;
  A[sel]=old;for(int v=mask^(1<<sel);v;v&=v-1)A[lo(v)]&=~(1<<sel);
 }return false;
}
bool one(K&k,int ie,int je,int c,int ie2,int je2,int c2){
 fill(intra,intra+12,0);if(ie>=0){intra[ie]|=1<<je;intra[je]|=1<<ie;}if(ie2>=0){intra[ie2]|=1<<je2;intra[je2]|=1<<ie2;}
 for(int i=0;i<12;i++){sp1[i].clear();int ins=intra[i];int h=i<6?6:0;
  for(int u=0;u<64;u++){int m=(u<<h)|ins;if(eligible[i][m])sp1[i].push_back(m);}if(sp1[i].empty())return false;
 }
 fill(A,A+12,0);return rec(4095,0,edgeO-within,k);
}
int main(int argc,char**argv){
 ifstream fo(argv[1]),fk(argv[2]);getroles(argv[3]);baseG();startKcache();wish=stoi(argv[4]);int maxK=argc>5?stoi(argv[5]):1000000;if(argc>6)tmax=stoi(argv[6]);int id;fo>>id;for(int&u:src)fo>>u;for(int&v:val)fo>>v;for(int&v:core)fo>>v;
 vector<int>rows[12];for(auto &r:rows){int n;fo>>n;for(int j=0;j<n;j++){int x;fo>>x;r.push_back(x);}}
 vector<pair<int,int>>link;for(int i=0;i<12;i++)for(int j=0;j<i;j++)if(i/6==j/6)link.emplace_back(i,j);
 K k{};int nk=0,ok=0,tm=0;while(nk<maxK&&fk>>k.sig[0]){for(int j=1;j<12;j++)fk>>k.sig[j];for(int&v:k.f)fk>>v;for(int&v:k.a)fk>>v;k.u4=k.u6=0;int tmask=0;for(int j=0;j<12;j++){k.n[j]=k.D[j]=0;tmask|=(val[j]>0)<<j;}
 for(int j=0;j<14;j++){k.u4+=pc(k.f[j])==4;k.u6+=pc(k.f[j])==6;for(int i=0;i<12;i++)if(k.f[j]>>i&1){k.n[i]|=1<<j;k.D[i]+=pc(k.f[j])/2-1;}}
 for(int i=0;i<12;i++){for(int j=0;j<12;j++)k.fc[i][j]=pc(k.n[i]&k.n[j]);for(int j=0;j<14;j++)k.cap[i][j]=2-(k.f[j]>>i&1)-pc(k.a[j]&k.n[i]);}
 memset(eligible,0,sizeof(eligible));for(int i=0;i<12;i++)for(int m:rows[i]){
  if(2*pc(m&tmask)-pc(m)!=k.sig[i])continue;bool yes=true;for(int j=0;j<14;j++)if(pc(k.f[j]&m)>k.cap[i][j])yes=false;for(int v=m;v;v&=v-1)if(k.fc[i][lo(v)]>=2)yes=false;
  if(yes)eligible[i][m]=1;}
 budget=false;nodeb=0;bool pass=false;
 for(edgeO=0;edgeO<=16&&!pass;edgeO+=4){within=(4*wish-24+edgeO)/2;if(edgeO!=12||within!=0)continue;
  if(within==0)pass=one(k,-1,-1,0,-1,-1,0);
  else for(int f=0;f<30&&!pass;f++)for(int h=0;h<f&&!pass;h++){auto [i1,j1]=link[f];auto[i2,j2]=link[h];pass=one(k,i1,j1,0,i2,j2,0);}
 }
 nk++;tm+=budget;ok+=pass&&!budget;if(pass||nk%100==0)cerr<<id<<" K "<<nk<<" live "<<ok<<" budget "<<tm<<" G "<<full<<" high "<<cank<<" tables "<<steps2<<" nodes "<<node<<"\n";
 }
 cerr<<"global "<<cutsHere[0]<<" shifts "<<cutsHere[1]<<" transfers "<<cutsHere[2]<<"\n";cerr<<"Gram "<<sky[0]<<" "<<sky[1]<<" "<<sky[2]<<"\n";cerr<<"end "<<id<<" K "<<nk<<" live "<<ok<<" budget "<<tm<<" G "<<full<<" high "<<cank<<" tables "<<steps2<<" nodes "<<node<<endl;
}
