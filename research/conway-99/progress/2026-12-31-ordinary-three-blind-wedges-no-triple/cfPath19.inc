// Complete all 41 named adjacencies, then preserve every possible 58-slot Y row.
int pinSlot[16],gn=0,surv=0,nmol=0,capN=0;long long nsC[12]={};U ss84[74];int ti[25];bool show=0;
using AR=array<U,41>;
#include "realgram.inc"
#include "prime19.inc"
#include "ext19.inc"
int chk41(){RG rg[2];for(int d=0;d<2;d++)if(!rg[d].init(41,d))return -10;
 AR bad={};int rhs0[861]={},size=0,rid[41][41];for(int x=0;x<41;x++)for(int y=0;y<=x;y++){
 int v=(x==y?14:2-int(K[x]>>y&1))-pc(K[x]&K[y]);if(v<0)return -1;rid[x][y]=rid[y][x]=size;rhs0[size++]=v;if(!v){bad[x]|=1ull<<y;bad[y]|=1ull<<x;}}
 vector<U>D[74];map<U,V>lookup;U tip=K[35],small=(1ull<<35)-1;int n=0;V used;
 each(tip,[&](int s){each(tip&~((2ull<<s)-1),[&](int t){int co=pc(K[s]&K[t]);if(!(K[s]>>t&1)&&co==1){U loc=(1ull<<s)|(1ull<<t);ss84[n]=loc;lookup[loc&small].push_back(n);used.push_back(n++);}});});assert(n==58);
 for(int I=0;I<256;I++){int d=pc(I);if(d>2)continue;for(int J=1;J<2048;J++)if(pc(J)==d+1){
 int w=10-3*d;each(J,[&](int b){w-=pc(A[b]);});if(w<0)continue;
 U ib=U(I|(J<<8))<<16,ban=0;each(ib,[&](int p){ban|=bad[p];});if(ban&ib)continue;
 for(int p=0;p<8;p++)if(!(ban>>p&1))for(int q=8;q<16;q++)if(!((ban|bad[p])>>q&1)){U first=ib|(1ull<<p)|(1ull<<q);auto it=lookup.find(first&tip);if(it==lookup.end())continue;
 for(int sl:it->second){U m=first|(ss84[sl]&~small);bool ok=1;for(int h=0;h<41;h++){int v=2-int(m>>h&1)-pc(K[h]&m);if(v<0||(h>=16&&h<24&&v>w)){ok=false;break;}}if(!ok)continue;if(!rg[0].allowed(m)||!rg[1].allowed(m))continue;D[sl].push_back(m);}
 }}}
 for(int s:used)if(D[s].empty())return -2;
vector<U> al(74),req(74);int cntP[861],cntM[861];int pass=0;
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
 vector<vector<U>> vv; for(int j:used)vv.push_back(D[j]);enodes=0;ecap=3000;if(!extfin(std::move(vv),41,48))return -9;return 1;
}
