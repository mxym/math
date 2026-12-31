#include<cstdio>
#include<cstdint>
#include<cstdlib>
#include<vector>
#include<array>
#include<algorithm>
#include<cassert>
using namespace std;using M=uint64_t;using V=vector<M>;using ST=array<V,40>;int bc(M a){return __builtin_popcountll(a);}int id[32],H[32];M bt(int i){return M(1)<<i;}
ST gen(int l,int r){
 ST out;int m=0;
 for(int h=0;h<2;++h){int t=h?r:l;for(int b=0;b<16;++b){
   int n=t==2?1:bc(b)%2==t?2:0;
   for(int j=0;j<n;++j)id[m]=b,H[m++]=h;
 }}assert(m==32);
 for(int i=0;i<32;++i){
 M cross=0,same=0;
 for(int j=0;j<32;++j){int d=bc(id[i]^id[j]);if(H[i]==H[j]){if(d==4)same|=bt(j);}else if(d>=3)cross|=bt(j);}
 for(M b=same;;b=(b-1)&same){int a=bc(b);if(a<=1)for(M w=cross;;w=(w-1)&cross){
  if(bc(w)==4+a){int n[4]={};for(int j=0;j<32;++j)if(w&bt(j))for(int k=0;k<4;++k)if(!((id[i]^id[j])>>k&1))n[k]++;
   bool ok=true;M v=b|w;for(int k=0;k<4;++k){int z=n[k]-a;if(z<0||z>1)ok=false;else if(z)v|=bt(32+2*k+(1-(id[i]>>k&1)));}if(ok)out[i].push_back(v);
  }if(!w)break;
 }if(!b)break;}
 }
 for(int k=0;k<4;++k)for(int s=0;s<2;++s){int i=32+2*k+s;V shore[2][2];
  for(int h=0;h<2;++h){M p=0;for(int j=0;j<32;++j)if(H[j]==h&&(id[j]>>k&1)!=s)p|=bt(j);
   for(M v=p;;v=(v-1)&p){int a=bc(v);if(a==3||a==4)shore[h][4-a].push_back(v);if(!v)break;}
  }
  for(int e=0;e<2;++e)for(auto a:shore[0][e])for(auto b:shore[1][e]){M v=a|b;bool ok=true;for(int q=0;q<4;++q)if(q!=k){int U=0;for(int j=0;j<32;++j)if(v&bt(j))U+=(id[j]>>q&1)?1:-1;if(U)ok=false;}if(ok)out[i].push_back(v|(e?bt(i^1):0));}
 }
 return out;
}
long long nodes;
bool go(ST s,int d){
 ++nodes;
 bool change;do{change=false;
 for(int i=0;i<40;i++){
  for(int j=0;j<40;++j)if(j!=i){
   int n=0;for(M a:s[i]){bool t=(a>>j)&1,ok=false;for(M b:s[j])if(((b>>i)&1)==t&&bc(a&b)<=2-t){ok=true;break;}if(ok)s[i][n++]=a;}
   if(!n)return false;
   if(n<(int)s[i].size()){s[i].resize(n);change=true;}
  }
 }}while(change);
 int at=-1;long long rem=0;for(int i=0;i<40;++i){rem+=s[i].size();if(s[i].size()>1&&(at<0||s[i].size()<s[at].size()))at=i;}

 if(at<0){printf("FOUND FULL NECESSARY LOCAL CORE\n");return true;}

 V al=s[at];for(M x:al){s[at]={x};if(go(s,d+1))return true;}return false;
}

int main(){
 int kinds[3][2]={{2,2},{2,0},{0,0}},expected[3]={12,1,1};
 for(int q=0;q<3;++q){
   nodes=0;ST s=gen(kinds[q][0],kinds[q][1]);assert(!go(s,0));assert(nodes==expected[q]);
   printf("PASS shore types %d,%d full nodes %lld\n",kinds[q][0],kinds[q][1],nodes);
 }
 // In the opposite-parity case the eight vertices of odd-core degree four
 // have eight distinct codes, four of each parity. Check the cube observation.
 int good=0,both=0;
 for(unsigned m=0;m<(1u<<16);++m)if(bc(m)==8){
   int p=0;bool ok=true;
   for(int i=0;i<16;++i)if(m>>i&1){p+=bc(i)%2;
    for(int j=0;j<4;++j)if(m>>(i^(1<<j))&1)ok=false;
   }
   if(ok){++good;if(p==4)++both;}
 }
 assert(good==2&&both==0);
 puts("PASS opposite parities; eight independent four-bit codes cannot use both parities.");
}
