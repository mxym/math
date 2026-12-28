#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using M=array<U,37>;int pc(U t){return __builtin_popcountll(t);}int ix(U t){return __builtin_ctzll(t);}U bit(int i){return 1ull<<i;}vector<int> ids(U t){vector<int>r;for(;t;t&=t-1)r.push_back(ix(t));return r;}
void put(M&a,int i,int j){a[i]|=bit(j);a[j]|=bit(i);}void del(M&a,int i,int j){a[i]^=bit(j);a[j]^=bit(i);}
bool permOK(const M&a,int n=37){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(a[i]&a[j])>2-int(a[i]>>j&1))return false;return true;}
bool ad(const M&a,int i,int j){if(pc(a[i]&a[j])>1)return false;for(U t=a[i];t;t&=t-1){int k=ix(t);if(pc(a[k]&a[j])>=2-int(a[k]>>j&1))return false;}for(U t=a[j];t;t&=t-1){int k=ix(t);if(pc(a[k]&a[i])>=2-int(a[k]>>i&1))return false;}return true;}
struct Labels{
 int C,F,G,ca,cb,k=0;M a={};
 vector<pair<int,int>> patterns(int pos,int e,int cap){int off=pos==0?3:8,opp=pos==0?8:3;
  vector<int> r;for(int d=0;d<5;d++)for(int i=0;i<d;i++){int m=(1<<i)|(1<<d);if(m==e||pc((a[i+off]&a[d+off])&(31ull<<opp))!=1)continue;if(m!=cap)r.push_back(m);}
  assert((int)r.size()==(C==1?4:3));vector<pair<int,int>>out;sort(r.begin(),r.end());do{if(r[0]>r[1])continue;int code=0;for(int z:r)code=32*code+z;out.push_back({code,(int)r.size()});}while(next_permutation(r.begin(),r.end()));return out;
 }
 void core(int g,int cc,int ac,int bc){F=5;G=g;C=cc;ca=ac;cb=bc;a.fill(0);put(a,0,1);put(a,0,2);put(a,1,2);put(a,3,5);auto v=ids(G);put(a,8+v[0],8+v[1]);for(int i=0;i<5;i++){if(ca>>i&1)put(a,2,3+i);if(cb>>i&1)put(a,2,8+i);for(int j=0;j<5;j++)if(j!=i&&j!=(i+1)%5)put(a,3+i,8+j);}
 }
 bool allowed(){auto q=ids(G);if(pc((a[8+q[0]]&a[8+q[1]])&(31u<<3))!=1)return false;
  for(int i:ids(F))if(pc(a[3+i]&(U(G)<<8))!=1)return false;for(int j:q)if(pc(a[8+j]&(U(F)<<3))!=1)return false;
  if(!permOK(a,13))return false;if(C==2){auto x=ids(ca),y=ids(cb);if(pc((a[3+x[0]]&a[3+x[1]])&(31u<<8))!=1||pc((a[8+y[0]]&a[8+y[1]])&(31u<<3))!=1)return false;}return true;
 }
 vector<U> color(pair<int,int> enc,int side){
  int v=3-C;int e=side?G:F,cap=side?cb:ca,E=side?F:G,Cap=side?ca:cb,off=side?8:3,opp=side?3:8;
  int r[4]={};int s=enc.first;for(int j=enc.second-1;j>=0;j--){r[j]=s%32;s/=32;}auto o=ids(31^(E|Cap));assert((int)o.size()==v);vector<U>out;int cnt[5]={};
  for(int j=0;j<2+v;j++){out.push_back((U(r[j])<<off)|(j>=2?bit(opp+o[j-2]):0));for(int i:ids(r[j]))cnt[i]++;}
  for(int i=0;i<5;i++){int target=(e>>i&1)?4:(cap>>i&1)?2:3;if(target<cnt[i])return{};for(;cnt[i]<target;cnt[i]++)out.push_back(bit(off+i));}assert(out.size()==12);return out;
 }
 bool wing(const vector<U>&r,const vector<U>&b,int mr,int mb,U&L,U&R){int k=5-C;int seen[2][5]={};U lr=0,lb=0;
  for(int j=0;j<k;j++){if(mr>>j&1){lr|=bit(j);for(int x:ids(r[j]))seen[(x>=8)][(x-3)%5]++;}if(mb>>j&1){lb|=bit(j);for(int x:ids(b[j]))seen[(x>=8)][(x-3)%5]++;}}
  for(int f=0;f<2;f++){int cap=f?cb:ca;auto &data=f?b:r;U &l=f?lb:lr;for(int x=0;x<5;x++){int need=2-((cap>>x)&1)-seen[f][x];if(need<0)return false;
     for(int j=k;j<12&&need;j++)if(data[j]==bit((f?8:3)+x)){l|=bit(j);need--;}if(need)return false;}}
  if(pc(lr)!=6||pc(lb)!=6)return false;L=(lr<<13)|(lb<<25);R=((4095ull<<13)|(4095ull<<25))^L;int nh=pc(lr&3),nj=pc(lb&3);return nh==nj;
 }
};
struct board37{
 M a;U L,R;vector<pair<U,U>>groups;bool opened=false;long long nodes=0;int maxnodes=10000;
 bool go(int g,U availL,U availR){if(!availL){if(++g==4)return true;return go(g,groups[g].first,groups[g].second);}
  if(nodes++>=maxnodes&&maxnodes){opened=true;return false;}U best=0;int bi=-1,n=99;for(int i:ids(availL)){U can=0;for(int j:ids(availR))if(ad(a,i,j))can|=bit(j);if(!can)return false;if(pc(can)<n)n=pc(can),bi=i,best=can;}
  for(int j:ids(best)){put(a,bi,j);if(go(g,availL^bit(bi),availR^bit(j)))return true;del(a,bi,j);if(opened)return false;}return false;
 }
 bool run(){U red=4095ull<<13,blue=4095ull<<25;groups={{L&red,L&blue},{R&red,R&blue},{L&red,R&blue},{L&blue,R&red}};
  for(int z:{13,25}){U h=3ull<<z;int cnt=pc(h&L);if(cnt==1){if(z==13){groups[2].first&=~h;groups[3].second&=~h;}else{groups[3].first&=~h;groups[2].second&=~h;}}else{auto &j=groups[cnt==2?0:1];if(z==13)j.first&=~h;else j.second&=~h;}}
  for(auto[ll,rr]:groups)if(pc(ll)!=pc(rr))return false;return go(0,groups[0].first,groups[0].second);
 }
};
int main(int cc,char**vv){int test=cc>1?atoi(vv[1]):0,trial=cc>2?atoi(vv[2]):0,Cpick=cc>3?atoi(vv[3]):0;long long count[3][8]={};M a;
 for(int C:{1,2})if(!Cpick||C==Cpick)for(int G=1;G<32;G++)if(pc(G)==2)for(int ca=0;ca<32;ca++)if(!(ca&5)&&pc(ca)==C)for(int cb=0;cb<32;cb++)if(!(cb&G)&&pc(cb)==C){
  Labels l;l.core(G,C,ca,cb);if(!l.allowed())continue;count[C][0]++;auto A=l.patterns(0,l.F,ca),B=l.patterns(1,l.G,cb);
  for(auto i:A)for(auto j:B){auto r=l.color(i,0),b=l.color(j,1);if(r.empty()||b.empty())continue;count[C][1]++;a=l.a;
   for(int t=0;t<12;t++){for(int x:ids(r[t]))put(a,t+13,x);for(int x:ids(b[t]))put(a,t+25,x);}put(a,13,14);put(a,25,26);if(!permOK(a))continue;count[C][2]++;
   int k=5-C;for(int mr=0;mr<(1<<k);mr++)for(int mb=0;mb<(1<<k);mb++){U L,R;if(!l.wing(r,b,mr,mb,L,R))continue;count[C][3]++;M a2=a;for(int x:ids(L))put(a2,0,x);for(int x:ids(R))put(a2,1,x);if(!permOK(a2))continue;count[C][4]++;
    if(!test){cout<<"T "<<C<<" "<<G<<" "<<ca<<" "<<cb<<" "<<i.first<<" "<<j.first<<" "<<mr<<" "<<mb<<" "<<L;for(U v:a2)cout<<" "<<v;cout<<"\n";continue;}
    board37 z;z.a=a2;z.L=L;z.R=R;z.maxnodes=trial;bool ok=z.run();if(ok||z.opened){count[C][ok?5:6]++;if(count[C][ok?5:6]<=1){cout<<"S "<<C<<" "<<ok<<" "<<z.nodes<<" "<<G<<" "<<ca<<" "<<cb<<" "<<i.first<<" "<<j.first<<" "<<mr<<" "<<mb<<endl;}} else count[C][7]++;
   }
  }
 }
 for(int C:{1,2}){cerr<<"C "<<C;for(auto z:count[C])cerr<<" "<<z;cerr<<endl;}}
