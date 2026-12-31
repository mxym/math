#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}int ix(u x){return __builtin_ctz(x);}
struct Row{int r;vector<pair<int,int>>l;};vector<Row>rows;vector<vector<pair<int,int>>>occ;vector<int>lo,hi;vector<int> mn,mx; int nodes;
void init(){occ.assign(hi.size(),{});mn.clear();mx.clear();for(int i=0;i<rows.size();i++){auto&r=rows[i];mn.push_back(0);mx.push_back(0);for(auto [j,v]:r.l)occ[j].push_back({i,v}),mn.back()+=v*lo[j],mx.back()+=v*hi[j];}}
int go(int depth){nodes++;queue<int>q;vector<bool>in(rows.size(),true);for(int i=0;i<rows.size();i++)q.push(i);while(q.size()){int i=q.front();q.pop();in[i]=false;auto&r=rows[i];int a=r.r-mn[i],b=mx[i]-r.r;if(a<0||b<0)return 0;for(auto[j,v]:r.l){int h=min(hi[j],lo[j]+a/v),l=max(lo[j],hi[j]-b/v),dh=h-hi[j],dl=l-lo[j];if(dh||dl){if(l>h)return 0;for(auto[t,w]:occ[j]){mn[t]+=dl*w;mx[t]+=dh*w;if(!in[t])q.push(t),in[t]=true;}lo[j]=l;hi[j]=h;}}}
 if(!depth)return 1;int bi=-1,best=1000;for(int i=33;i<rows.size();i++){auto&r=rows[i];int rem=r.r-mn[i];if(rem!=1)continue;int cnt=0;for(auto[j,v]:r.l)if(v==1&&hi[j]>lo[j])cnt++;if(cnt<best){best=cnt;bi=i;}}
 if(bi<0||best>24)return 1;auto SL=lo,SH=hi,SM=mn,SX=mx;for(auto[j,v]:rows[bi].l){if(v!=1||SL[j]==SH[j])continue;lo=SL;hi=SH;mn=SM;mx=SX;lo[j]++;for(auto[t,w]:occ[j])mn[t]+=w; if(go(depth-1))return 1;}return 0;}
int main(int ac,char**av){int dep=ac>1?atoi(av[1]):0;int l=ac>2?atoi(av[2]):0,r=ac>3?atoi(av[3]):7164;ifstream f("fn6two.bin",ios::binary),ff("fn6two.words",ios::binary);u a[37],n;int open=0;long long nd=0,tot=0;for(int k=0;f.read((char*)a,sizeof a);k++){if(!ff.read((char*)&n,4))return 3;vector<u>w(n);if(!ff.read((char*)w.data(),n*4))return 4;if(k<l||k>=r)continue;
 u*g=a+5;rows.clear();auto add=[&](int t, auto fun){rows.push_back({t,{}});for(int j=0;j<n;j++){int v=fun(w[j]);if(v)rows.back().l.push_back({j,v});}};
 add(67,[&](u x){return 1;});for(int i=0;i<32;i++)add(14-pc(g[i]),[&](u x){return (x>>i)&1u;});for(int i=0;i<32;i++)for(int j=0;j<i;j++)add(2-int(g[i]>>j&1)-pc(g[i]&g[j]),[&](u x){return (x>>i)&(x>>j)&1;});
 u os[2],ow[2];for(int t=0;t<2;t++){u m=a[3+t],sh=20+6*t;os[t]=m|(63u<<sh);ow[t]=0;u bp=((1023u<<10)&~m)|(7u<<sh),bs=((((1u<<20)-1)^m)|(63u<<sh));int h[4]{};for(int i=0;i<32;i++){if(!((os[t]>>i)&1)&&!(g[i]&os[t]))ow[t]|=1u<<i;if(!((bs>>i)&1))h[pc(g[i]&bp)]++;}add(15-pc(ow[t]),[&](u x){return !(x&os[t]);});for(int i=0;i<32;i++) add(3*(1-int((os[t]|ow[t])>>i&1))-pc(g[i]&ow[t]),[&](u x){return !(x&os[t])&&((x>>i)&1u);});
 add(9-h[0]-h[3],[&](u x){int z=pc(x&bp);return z==0||z==3;});add(18-h[2]-3*h[3],[&](u x){int z=pc(x&bp);return (z==2)+3*(z==3);});}
 int v=(3*pc(os[0]&os[1])+5*pc(ow[0]&os[1])-12)/2;add(v-pc(ow[0]&ow[1]),[&](u x){return !(x&(os[0]|os[1]));});
 lo.assign(n,0);hi.assign(n,67);init();nodes=0;if(go(dep))cout<<k<<"\n",open++;nd+=nodes;tot++;if((k+1)%1000==0)cerr<<k+1<<" open "<<open<<" nodes "<<nd<<endl;
 }cerr<<"TOTAL "<<tot<<" open "<<open<<" nodes "<<nd<<endl;}
