#include <array>
#include <vector>
#include <set>
#include <cassert>
#include <iostream>
#include <algorithm>
using namespace std;
int wt(unsigned v){return __builtin_popcount(v);}
long long sets=0,good=0;int occ[16]={},wg[16]={};
void columns(int n,int lo,int parity){
 if(n==11){++sets;for(int j=1;j<16;++j)if(wg[j]<5)return;
 ++good;assert(parity!=0);++occ[parity];vector<int>nul;
 for(int y=0;y<16;++y){assert(occ[y]<=1);if(!occ[y])nul.push_back(y);}
 assert(nul.size()==4);for(int y:nul)for(int z:nul)assert(!occ[y^z]);--occ[parity];return;}
 for(int y=lo;y<=15;++y){++occ[y];for(int j=1;j<16;++j)wg[j]+=wt(y&j)%2;
 columns(n+1,y,parity^y);--occ[y];for(int j=1;j<16;++j)wg[j]-=wt(y&j)%2;}
}
int main(){
 columns(0,1,0);assert(sets==4457400&&good==420);
 cout<<"PASS direct exterior enumeration "<<sets<<" multisets -> "<<good<<" pointed plane complements\n";
 int ext[16]={},i=0; for(int y=0;y<16;++y)if(y>4){for(int x=0;x<16;++x)ext[x]|=(wt(x&y)%2)<<i;++i;}
 vector<int>b;set<int>span{0};
 for(int x=1;x<16;++x)if(wt(ext[x])==5&&!span.count(x)){b.push_back(x);auto old=span;for(int a:old)span.insert(a^x);}
 assert(b.size()==4);int msg[16]={};for(int k=0;k<16;++k)for(int t=0;t<4;++t)if(k>>t&1)msg[k]^=b[t];
 array<array<int,16>,64> data{};
 for(int k=0;k<64;++k){int picks[]={1,1<<((k>>4)&3),1<<((k>>2)&3),1<<(k&3)};for(int t=0;t<16;++t)for(int j=0;j<4;++j)if(t>>j&1)data[k][msg[t]]^=picks[j];}
 long long full=0,passed=0,geom=0;
 for(auto &a:data)for(auto &b0:data)for(auto &c:data){
 ++full;bool yes=true;vector<int>oct;
 for(int x=1;x<16&&yes;++x){
 int u=(ext[x]<<12)|(a[x]*256)|(b0[x]*16)|c[x];bool low=false;
 for(int h:{0,255,3855,4080}){int z=u^h,w=wt(z);if(w<8||w==9||w==10||w==11){yes=false;break;}
 if(w!=8)continue;
 if(max({wt(z&255),wt(z&3855),wt(z&4080)})>2){yes=false;break;}
 low=true;oct.push_back(z);}
 if(wt(ext[x])==5&&!low)yes=false;
 }
 if(!yes)continue;
 ++passed;for(int x:oct){int cnt=0,y=0;for(int z:oct)if(wt(z&x)==4)++cnt,y^=z;
 if(cnt!=0&&(cnt!=2||y!=x)){yes=false;break;}}
 geom+=yes;
 }
 assert(full==262144&&passed>0&&geom==0);
 cout<<"PASS ordered four-choice sources (no square stabilizers or square permutations): "<<full<<" -> "<<passed<<" -> "<<geom<<"\n";
}

