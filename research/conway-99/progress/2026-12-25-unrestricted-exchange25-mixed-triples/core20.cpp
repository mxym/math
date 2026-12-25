#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
using namespace std;using U=uint32_t;using LL=long long;int wt(U v){return __builtin_popcount(v);}int lsb(U v){return __builtin_ctz(v);}
struct Core{
 U a[20]{},pr[2],hh[2],C[2],R;int nU[20],cz[20];U cap[3][20]{};
 bool prep(){R=pr[0]|pr[1];for(int j=0;j<2;j++){int p=lsb(pr[j]),q=lsb(pr[j]&(pr[j]-1));hh[j]=a[p]&a[q];C[j]=a[p]|a[q];if(wt(hh[j])!=2||wt(C[j])!=10)return false;}
  for(int i=0;i<20;i++){int b=int(pr[0]>>i&1)-int(C[0]>>i&1);nU[i]=12+8*b+2*(wt(a[i]&pr[0])-wt(a[i]&C[0]));cz[i]=14-wt(a[i])-nU[i];if(nU[i]<0||cz[i]<0)return false;
   for(int j=0;j<i;j++){int c=2-(a[i]>>j&1)-wt(a[i]&a[j]);if(c<0)return false;cap[c][i]|=1u<<j;cap[c][j]|=1u<<i;}
  }return true;
 }
};
int orientations=0; LL cnt[3];void oncore(const Core&b);
void gen(int role,int ii,int jj){
 int base[8]={53,77,83,106,154,166,169,212};
 for(int tr=0;tr<2;tr++){if(role>=0&&role!=tr)continue;for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){if(ii>=0&&(i!=ii||j!=jj))continue;
  Core B{};for(int x=0;x<8;x++)for(int y=0;y<8;y++)if(base[tr?y:x]>>(tr?x:y)&1){B.a[x]|=1u<<(y+8);B.a[y+8]|=1u<<x;}
  if(wt(B.a[i]&B.a[j])!=2)continue;
   orientations++;
   for(int side=0;side<2;side++)for(int u=0;u<8;u++)for(int v=0;v<u;v++)for(int w=0;w<v;w++){
    auto common=[&](int p,int q){return wt(B.a[p+8*side]&B.a[q+8*side]);};
    assert(max({common(u,v),common(u,w),common(v,w)})==2);
   }
   B.pr[0]=(1u<<i)|(1u<<j);B.pr[1]=(255u<<8)&~(B.a[i]|B.a[j]);assert(wt(B.pr[1])==2);
  vector<U> cols;for(U x=0;x<65536;x++)if(wt(x&B.pr[0])==1&&wt(x&B.pr[1])==1&&wt(x&255)==wt(x>>8)&&wt(x)<=4){bool ok=1;
   for(int a=0;a<16&&ok;a++)if(wt(B.a[a]&x)+int(x>>a&1)>2)ok=0;
   for(U v=x;v&&ok;v&=v-1)for(U w=v&(v-1);w&&ok;w&=w-1){int a=lsb(v),b=lsb(w);if(wt(B.a[a]&B.a[b])+int(B.a[a]>>b&1)>=2)ok=0;}
   if(ok)cols.push_back(x);}
  U fs[4];auto rec=[&](auto&&self,int k,int n){
   if(k==4){for(U r=B.pr[0]|B.pr[1];r;r&=r-1){int t=lsb(r);if(int((fs[0]>>t&1)+(fs[1]>>t&1)+(fs[2]>>t&1)+(fs[3]>>t&1))!=2)return;}
    cnt[0]++;Core A=B;for(int a=0;a<4;a++){A.a[16+a]=fs[a];for(U v=fs[a];v;v&=v-1)A.a[lsb(v)]|=1u<<(16+a);}
    bool ok=1;for(int a=0;a<16&&ok;a++)for(int b=0;b<a&&ok;b++)if(wt(A.a[a]&A.a[b])>2-int(A.a[a]>>b&1))ok=0;if(!ok)return;
    cnt[1]++;for(int pat=0;pat<64;pat++){Core V=A;int ix=0;for(int a=0;a<4;a++)for(int b=0;b<a;b++,ix++)if(pat>>ix&1){V.a[16+a]|=1u<<(16+b);V.a[16+b]|=1u<<(16+a);}if(V.prep()){cnt[2]++;oncore(V);}}
    return;
   }for(int z=n;z<(int)cols.size();z++){fs[k]=cols[z];bool ok=true;for(int a=0;a<k;a++)if(wt(fs[a]&fs[k])>2)ok=false;if(ok)self(self,k+1,z);}
  };rec(rec,0,0);
  cerr<<"rootform "<<tr<<" "<<i<<" "<<j<<" "<<cols.size()<<" "<<cnt[0]<<" "<<cnt[1]<<" "<<cnt[2]<<'\n';
 }}
}
#ifndef MAIN_OVERRIDE
void oncore(const Core&){}
int main(int argc,char**argv){gen(argc>1?atoi(argv[1]):-1,argc>2?atoi(argv[2]):-1,argc>3?atoi(argv[3]):-1);}
#endif
