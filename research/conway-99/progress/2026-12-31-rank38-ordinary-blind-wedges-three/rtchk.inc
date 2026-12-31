// Complete all 41 named adjacencies, then preserve every possible 58-slot Y row.
int pinSlot[16],gn=0,surv=0,nmol=0,capN=0;long long nsC[12]={};U ss84[74];int ti[25];bool show=0;
using AR=array<U,41>;
#include "witt41.inc"
#include "modarc.inc"
#include "wittg.inc"
#include "extwitt.inc"
#include "realgram.inc"
#include "rooted84.inc"
int chk41(){R84 sh;sh.init();if(sh.iso<0)return -6;RG rg[2];for(int d=0;d<2;d++)if(!rg[d].init(41,d))return -10;
 AR bad={};int rhs0[861]={},size=0,rid[41][41];for(int x=0;x<41;x++)for(int y=0;y<=x;y++){
 int v=(x==y?14:2-int(K[x]>>y&1))-pc(K[x]&K[y]);if(v<0)return -1;rid[x][y]=rid[y][x]=size;rhs0[size++]=v;if(!v){bad[x]|=1ull<<y;bad[y]|=1ull<<x;}}
 int wX[8]={};for(int x=0;x<8;x++)for(int y=0;y<x;y++)if(rhs0[rid[16+x][16+y]]<0)return -1;
 map<int,V>sm;for(int s=0;s<74;s++)if((s>=64?!(occ2>>(s-64)&1):!(occ1>>s&1)))sm[ss84[s]&((1<<19)-1)].push_back(s);
 vector<U>D[74];int gs[11]={3,2,1,1,1,1,1,0,0,0,0};int tmask=(int)a[8];
 for(int d=0;d<=2;d++)for(int I=0;I<256;I++)if(pc(I)==d)for(int J=1;J<2048;J++)if(pc(J)==1+d){int ib=I|(J<<8);auto it=sm.find(ib&tmask);if(it==sm.end())continue;
 int q=10-3*d;each(J,[&](int b){q-=gs[b];});if(q<0)continue;
 for(int sl:it->second){U yy=ss84[sl]&~((1<<19)-1),braw=U(ib|yy)<<16,bd=0;each(braw,[&](int s){bd|=bad[s];});if(bd&braw)continue;
 int w=q-pc(yy&(3<<23));if(w<0)continue;
 for(int s=0;s<8;s++)if(!(bd>>s&1))for(int t=8;t<16;t++)if(!((bd|bad[s])>>t&1)){
 U raw=braw|(1ull<<s)|(1ull<<t);bool ok=1;for(int u=0;u<41;u++){int v=2-int(raw>>u&1)-pc(K[u]&raw);if(v<0||(u>=16&&u<24&&v>w)){ok=0;break;}}if(ok){auto [e,qb]=sh.desc(raw,sl);if(!sh.iso&&e)continue;if(sh.r==38&&qb)continue;int zv=(49-sh.det*qb)%7;if(sh.r==37&&zv!=0&&zv!=1&&zv!=2&&zv!=4)continue;if(!rg[0].allowed(raw)||!rg[1].allowed(raw))continue;D[sl].push_back(raw);}
 }}}
 vector<int>used;for(auto &[ib,VV]:sm)for(int j:VV){if(D[j].empty())return -2;used.push_back(j);}assert(used.size()==58);
 if(sh.iso==1){set<int> can;bool fst=true;
 for(int i:used){set<int> md;for(U m:D[i]){auto [e,q]=sh.desc(m,i);if(sh.r==37){md.insert((q==1||q==2||q==4)?1:q?2:0);}else md.insert(e);}if(md.count(0))continue;
 if(fst){can=md;fst=false;}else{set<int>x;set_intersection(can.begin(),can.end(),md.begin(),md.end(),inserter(x,x.begin()));can=x;}if(can.empty())return -7;}
 if(!fst)for(int i:used){auto &v=D[i];v.erase(remove_if(v.begin(),v.end(),[&](U m){auto [e,q]=sh.desc(m,i);int z=sh.r==37?((q==1||q==2||q==4)?1:q?2:0):e;return z&&!can.count(z);}),v.end());}
 }vector<U> al(74),req(74);int cntP[861],cntM[861];int pass=0;
 while(1){pass++;memset(cntP,0,sizeof cntP);memset(cntM,0,sizeof cntM);vector<AR>possible(74);
 for(int j:used){U common=(1ull<<41)-1;auto &pb=possible[j];for(U m:D[j]){common&=m;each(m,[&](int x){pb[x]|=m;});}req[j]=common;
 for(int x=0;x<41;x++)each(pb[x]&((2ull<<x)-1),[&](int y){cntP[rid[x][y]]++;});
 each(common,[&](int x){each(common&((2ull<<x)-1),[&](int y){cntM[rid[x][y]]++;});});}
 for(int i=0;i<size;i++)if(cntM[i]>rhs0[i]||cntP[i]<rhs0[i])return -3;
 bool change=0;for(int j:used){U hard=req[j];AR ban={};auto &pb=possible[j];
 for(int x=0;x<41;x++){each(pb[x]&((2ull<<x)-1),[&](int y){int rx=rid[x][y];U p=(1ull<<x)|(1ull<<y);
 if(cntP[rx]==rhs0[rx])hard|=p;if(cntM[rx]==rhs0[rx]&&(req[j]&p)!=p){ban[x]|=1ull<<y;ban[y]|=1ull<<x;}});}
 int u=0;for(U m:D[j]){if((m&hard)!=hard)continue;bool ok=1;each(m,[&](int x){if(m&ban[x])ok=0;});if(ok)D[j][u++]=m;}
 if(u==0)return -4;if(u<(int)D[j].size())change=1;D[j].resize(u);}
 if(!change)break;
 }
 Schur full;full.init();assert(full.r==sh.r);if(sh.r==38&&!modarc(D,used,full,0))return -8;if(sh.r==37&&!modarc(D,used,full,(sh.det==1||sh.det==2||sh.det==4)?1:3))return -8;vector<vector<U>> vv;for(int j:used)vv.push_back(D[j]);enodes=0;if(!extfin(move(vv),41,46))return -9;nmol=0;for(int j:used)nmol+=D[j].size();return 1;
}
bool canonical41(){
 // Four unlabelled load-zero Y tips have exactly the two mate pairs 19:20,21:22.
 // Remove only duplicates under the eight permutations preserving this matching.
 static vector<array<int,6>> G;if(G.empty()){
 array<int,4> z={0,1,2,3};do{if((z[0]^z[1])==1&&(z[2]^z[3])==1)G.push_back({z[0],z[1],z[2],z[3],4,5});}while(next_permutation(z.begin(),z.end()));assert(G.size()==8);}
 for(auto &p:G){bool larger=0;for(int i=0;i<6;i++){U v=K[35+i]&65535,w=K[35+p[i]]&65535;if(w<v)return false;if(w>v){larger=1;break;}}}return true;
}

