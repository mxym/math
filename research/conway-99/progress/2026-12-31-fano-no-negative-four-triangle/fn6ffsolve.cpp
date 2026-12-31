#include<bits/stdc++.h>
using namespace std;using u=uint32_t;int pc(u x){return __builtin_popcount(x);}int ix(u x){return __builtin_ctz(x);}
struct Row{int r;vector<pair<int,int>>l;};vector<Row>rows;vector<vector<pair<int,int>>>occ;vector<int>lo,hi;vector<int> mn,mx; int nodes;
void init(){occ.assign(hi.size(),{});mn.clear();mx.clear();for(int i=0;i<rows.size();i++){auto&r=rows[i];mn.push_back(0);mx.push_back(0);for(auto [j,v]:r.l)occ[j].push_back({i,v}),mn.back()+=v*lo[j],mx.back()+=v*hi[j];}}
int go(int depth){nodes++;queue<int>q;vector<bool>in(rows.size(),true);for(int i=0;i<rows.size();i++)q.push(i);while(q.size()){int i=q.front();q.pop();in[i]=false;auto&r=rows[i];int a=r.r-mn[i],b=mx[i]-r.r;if(a<0||b<0)return 0;for(auto[j,v]:r.l){int h=min(hi[j],lo[j]+a/v),l=max(lo[j],hi[j]-b/v),dh=h-hi[j],dl=l-lo[j];if(dh||dl){if(l>h)return 0;for(auto[t,w]:occ[j]){mn[t]+=dl*w;mx[t]+=dh*w;if(!in[t])q.push(t),in[t]=true;}lo[j]=l;hi[j]=h;}}}
 if(!depth)return 1;int bi=-1,best=1000;for(int i=33;i<rows.size();i++){auto&r=rows[i];int rem=r.r-mn[i];if(rem!=1)continue;int cnt=0;for(auto[j,v]:r.l)if(v==1&&hi[j]>lo[j])cnt++;if(cnt<best){best=cnt;bi=i;}}
 if(bi<0||best>24)return 1;auto SL=lo,SH=hi,SM=mn,SX=mx;for(auto[j,v]:rows[bi].l){if(v!=1||SL[j]==SH[j])continue;lo=SL;hi=SH;mn=SM;mx=SX;lo[j]++;for(auto[t,w]:occ[j])mn[t]+=w; if(go(depth-1))return 1;}return 0;}

int main(int ac,char**av){int depth=ac>1?atoi(av[1]):18,limit=ac>2?atoi(av[2]):INT_MAX;ifstream f("fn6ff30.canon",ios::binary),ft("fn6ff.types");u ex=(1u<<30)-1,P[3]{},N[3]{},S[3],bp=0,bn=0;
 for(int i=0;i<30;i++){int t;assert(ft>>t);int a=0;for(int j=2;j>=0;j--){int c=t%3-1;t/=3;a+=c;if(c==1)P[j]|=1u<<i;if(c==-1)N[j]|=1u<<i;}if(a==1)bp|=1u<<i;if(a==-1)bn|=1u<<i;}vector<u>sm[3];for(int t=0;t<3;t++){S[t]=P[t]|N[t];assert(pc(P[t])==7&&pc(N[t])==7);sm[t]={0};for(u a=P[t];a;a&=a-1)for(u b=N[t];b;b&=b-1)sm[t].push_back((a&-a)|(b&-b));}
 assert((S[0]|S[1]|S[2])==ex&&pc(bp)==9&&pc(bn)==9);int cnt=0,op=0;long long allnodes=0,allwords=0;u g[30];ofstream ww("fn6ff30.words",ios::binary);
 while(f.read((char*)g,sizeof g)&&cnt<limit){u W[3]{},ban[30]{},base[3][3]{};int h[4]{};for(int i=0;i<30;i++){for(int j=0;j<i;j++)if(pc(g[i]&g[j])>=2-int(g[i]>>j&1))ban[i]|=1u<<j,ban[j]|=1u<<i;for(int t=0;t<3;t++)if(!(S[t]>>i&1)&&!(S[t]&g[i]))W[t]|=1u<<i;if(!((bp|bn)>>i&1))h[pc(g[i]&bp)]++;}for(int t=0;t<3;t++)for(int j=0;j<t;j++)base[t][j]=(5*pc(W[t]&S[j]))/2;
 vector<u>w;for(u x:sm[0])for(u y:sm[1]){if((x^y)&S[0]&S[1])continue;u p=x|y;for(u z:sm[2]){if((p^z)&S[2]&(S[0]|S[1]))continue;u m=p|z;int hh=pc(bp&m);if(hh!=pc(bn&m)||hh>3-(h[3]>0))continue;bool ok=true;for(int t=0;t<3;t++){if(pc(m&W[t])>((S[t]&m)?3:0))ok=false;for(int j=0;j<t;j++)if(!(m&(S[t]|S[j]))&&pc(W[t]&W[j])>=base[t][j])ok=false;}if(!ok)continue;for(u a=m;a;a&=a-1)if(ban[ix(a)]&m)ok=false;
 for(int i=0;ok&&i<30;i++)if(pc(g[i]&m)>2-int(m>>i&1))ok=false;if(ok)w.push_back(m);}}
 sort(w.begin(),w.end());assert(unique(w.begin(),w.end())==w.end());u n=w.size();ww.write((char*)&n,4);ww.write((char*)w.data(),4*n);allwords+=n;
 rows.clear();auto add=[&](int t,auto F){rows.push_back({t,{}});for(int j=0;j<n;j++){int v=F(w[j]);if(v)rows.back().l.push_back({j,v});}};
 add(69,[](u v){return 1;});for(int i=0;i<30;i++)add(14-pc(g[i]),[&](u x){return (x>>i)&1u;});for(int i=0;i<30;i++)for(int j=0;j<i;j++)add(2-int(g[i]>>j&1)-pc(g[i]&g[j]),[&](u x){return (x>>i)&(x>>j)&1;});
 for(int t=0;t<3;t++){add(15-pc(W[t]),[&](u x){return !(x&S[t]);});for(int i=0;i<30;i++)add(3*(1-int((S[t]|W[t])>>i&1))-pc(g[i]&W[t]),[&](u x){return !(x&S[t])&&((x>>i)&1u);});for(int j=0;j<t;j++)add(base[t][j]-pc(W[t]&W[j]),[&](u x){return !(x&(S[t]|S[j]));});}
 add(9-h[0]-h[3],[&](u x){int a=pc(x&bp);return a==0||a==3;});add(18-h[2]-3*h[3],[&](u x){int a=pc(x&bp);return (a==2)+3*(a==3);});
 lo.assign(n,0);hi.assign(n,69);for(int j=0;j<n;j++)if(pc(w[j])>=3)hi[j]=1;
 init();nodes=0;int live=go(depth);allnodes+=nodes;if(live)cout<<cnt<<"\n",op++;cnt++;}cerr<<cnt<<" graphs "<<allwords<<" columns "<<allnodes<<" nodes open "<<op<<"\n";}
