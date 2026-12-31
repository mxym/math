#include<cstdio>
#include<cstdint>
#include<cstdlib>
#include<vector>
#include<array>
#include<algorithm>
#include<cassert>
#include<cstring>
using namespace std;using M=uint64_t;using V=vector<M>;const int n=42;using ST=array<V,n>;int bc(M a){return __builtin_popcountll(a);}int id[24],hh[24],mark[24],pc[16],ps[16],cur;M bt(int i){return M(1)<<i;}int bit(int i,int k){return id[i]>>k&1;}
M core[2],off[2],allpr[4][2];int nsize[4][2];
ST gen(){
 ST out; core[0]=core[1]=off[0]=off[1]=0;
 for(int i=0;i<24;i++){core[hh[i]]|=bt(i);if(!mark[i])off[hh[i]]|=bt(i);}
 memset(allpr,0,sizeof allpr);int loc=0;
 for(int k=0;k<4;k++){
 int z=0;for(int i=0;i<12;i++)z+=2*bit(i,k)-1;
 for(int s=0;s<2;s++){nsize[k][s]=(4+(s?-z:z))/2;for(int u=0;u<nsize[k][s];u++,loc++){pc[loc]=k;ps[loc]=s;allpr[k][s]|=bt(24+loc);}}
 }assert(loc==16);
 for(int h=0;h<2;h++){M m=core[h]^off[h];out[40+h].push_back(m);}
 for(int i=0;i<24;i++){
 int h=hh[i],d=mark[i];M cr=0,sm=0;
 for(int j=0;j<24;j++){int dist=bc(id[i]^id[j]);if(hh[i]==hh[j]){if(dist==4&&(d||mark[j]))sm|=bt(j);}else if(dist>=3)cr|=bt(j);}
 for(M b=sm;;b=(b-1)&sm){int a=bc(b);for(M w=cr;;w=(w-1)&cr){if(bc(w)==4+a-2*d){
 M v=b|w|(d?bt(40+h):0);
 if(bc(w&(core[1-h]^off[1-h]))<=2&&bc(b&(core[h]^off[h]))<=2-d&&(d||bc(w&off[1-h])>=2+a)){
 int req[4]={};bool ok=true;int rr=0;
 for(int k=0;k<4;k++){int e=0;for(int j=0;j<24;j++)if((w&bt(j))&&bit(i,k)==bit(j,k))e++;req[k]=e+d-a;if(req[k]<0||req[k]>nsize[k][1-bit(i,k)])ok=false;rr+=req[k];}
 if(ok&&bc(v)+rr<=14){V part[4];for(int k=0;k<4;k++){M p=allpr[k][1-bit(i,k)];for(M n=p;;n=(n-1)&p){if(bc(n)==req[k])part[k].push_back(n);if(!n)break;}}
 for(auto a0:part[0])for(auto a1:part[1])for(auto a2:part[2])for(auto a3:part[3])out[i].push_back(v|a0|a1|a2|a3);
 }
 }
 }if(!w)break;}if(!b)break;}
 }
 for(int i=0;i<24;i++)if(out[i].empty())return out;
 for(int i=0;i<16;i++){
 int k=pc[i],s=ps[i];M so=allpr[k][1-s];
 for(M u=so;;u=(u-1)&so){int e=bc(u);V sh[2];
 for(int h=0;h<2;h++){M p=0;for(int j=0;j<24;j++)if(hh[j]==h&&bit(j,k)!=s)p|=bt(j);
 for(M w=p;;w=(w-1)&p){if(bc(w)==4-e&&bc(w&(core[h]^off[h]))<=2)sh[h].push_back(w);if(!w)break;}}
 for(M aa:sh[0])for(M bb:sh[1]){
 M w=aa|bb;bool ok=true;for(int j=0;j<4;j++)if(j!=k){int v=0;for(M z=w;z;z&=z-1)v+=2*bit(__builtin_ctzll(z),j)-1;if(v)ok=false;}if(ok)out[24+i].push_back(w|u);
 }
 if(!u)break;}
 }
 return out;
}
long long nodes;
bool go(ST s,int depth){
 ++nodes;
 for(auto &v:s)if(v.empty())return false;
 bool change;do{change=false;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(j!=i){
 int sz=0;for(M a:s[i]){int t=(a>>j)&1;bool ok=false;for(M b:s[j])if(int((b>>i)&1)==t&&bc(a&b)<=2-t){ok=true;break;}if(ok)s[i][sz++]=a;}
 if(!sz)return false;if(sz<(int)s[i].size()){s[i].resize(sz);change=true;}
 }
 }while(change);
 int at=-1;for(int i=0;i<n;i++)if(s[i].size()>1&&(at<0||s[i].size()<s[at].size()))at=i;
 if(at<0)return true;
 V al=s[at];for(M x:al){s[at]={x};if(go(s,depth+1))return true;}return false;
}
int main(){while(scanf("%d",&cur)==1){for(int i=0;i<24;i++){assert(scanf("%d",&id[i])==1);hh[i]=i/12;mark[i]=i%12>=4;}nodes=0;
 ST s=gen();int mm=100000,ma=0;for(auto &v:s){mm=min(mm,(int)v.size());ma=max(ma,(int)v.size());}
 bool ret=go(s,0);printf("%d %d %lld %d %d\n",cur,ret,nodes,mm,ma);fflush(stdout);}}
