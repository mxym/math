#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int D[]={43,86,89,101,149,172,178,202},tar;long long nodes;int pc(U a){return __builtin_popcountll(a);}
struct T{U w; int a,b;};vector<T>v;vector<vector<int>>ad;vector<int>rs;int R[64],C[64];bool go(int r,U W,vector<int>&id){nodes++;if(!r){  extern int kmask;cout<<kmask<<" ";std::vector<U> vv;for(auto i:rs)vv.push_back(v[i].w);sort(vv.begin(),vv.end());for(U z:vv)cout<<z<<" "; cout<<"\n";return 0;}int nr=0,bi=9999,bc=-1;vector<pair<int,int>>fr;
for(int k:id){int n=0;for(int i:ad[k])if(!(v[i].w&W)&&R[v[i].a]<2&&C[v[i].b]<2)n++;if(n){fr.push_back({n,k});nr++;if(n<bi)bi=n,bc=k;}}if(nr<r)return 0;vector<int>f;for(auto [n,k]:fr)if(k!=bc)f.push_back(k);
for(int i:ad[bc]){auto t=v[i];if(t.w&W||R[t.a]>=2||C[t.b]>=2)continue;R[t.a]++;C[t.b]++;rs.push_back(i);if(go(r-1,t.w|W,f))return 1;rs.pop_back();R[t.a]--;C[t.b]--;}return r<nr&&go(r,W,f);}
int kmask;int main(int argc,char**argv){tar=atoi(argv[1]);int nc=0;int nn=0;for(int m=0;m<32768;m++){vector<int>ec[4];auto idx=[&](int i,int j){return (m>>i&1)*2+(m>>(j+8)&1);};
for(int i=0;i<8;i++)for(int j=0;j<8;j++){int k=idx(i,j);if((!!(D[i]>>j&1))==(k==1||k==2))ec[k].push_back(i*8+j);}
if(min({ec[0].size(),ec[1].size(),ec[2].size(),ec[3].size()})<(unsigned)tar)continue;nc++;kmask=m;
v.clear();ad.assign(64,{});int ix=min_element(ec,ec+4,[](auto&a,auto&b){return a.size()<b.size();})-ec;rs.clear();memset(R,0,sizeof R);memset(C,0,sizeof C);for(int a:ec[0])for(int b:ec[3]){
int x=a/8,y=b/8,s=a%8,t=b%8;if(!(D[x]>>t&D[y]>>s&1))continue;int c=x*8+t,d=y*8+s;U w=(1ULL<<a)|(1ULL<<b)|(1ULL<<c)|(1ULL<<d);int k=ix==0?a:ix==3?b:ix==1?c:d;ad[k].push_back(v.size());v.push_back({w,min(x,y)*8+max(x,y),min(s,t)*8+max(s,t)});
}
if(go(tar,0,ec[ix])){nn++;if(nn<=2){cout<<"m "<<m<<" ";for(int i:rs)cout<<v[i].w<<" ";cout<<endl;}}}
cout<<tar<<" checked "<<nc<<" feasible "<<nn<<" nodes "<<nodes<<endl;}
