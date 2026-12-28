#include <cstdio>
#include <algorithm>
#include <vector>
#include <array>
#include <cstring>
#include <cstdint>
#include <cstdlib>
using namespace std;using U=uint32_t;using LL=long long;U bit(int i){return U(1)<<i;}int pc(U u){return __builtin_popcount(u);}int ct(U u){return __builtin_ctz(u);}
int k,idx,u0,v0,ny,rhs[4][28],ee[4]={3,4,4,4};U base[28],all=(U(1)<<28)-1,shore[4][2];vector<U>d[29];LL leaves,nodes,cap;int de;
struct Board{U g[28],f[28];bool ch;bool put(int x,int y,bool s){if(f[x]&bit(y))return bool(g[x]&bit(y))==s;f[x]|=bit(y);f[y]|=bit(x);if(s)g[x]|=bit(y),g[y]|=bit(x);ch=true;return true;}bool add(int x,U m,bool s){while(m){int y=ct(m);m&=m-1;if(!put(x,y,s))return false;}return true;}
void init(){for(int j=0;j<28;j++){g[j]=base[j];f[j]=j<4?all:j<16?(bit(16)-1):all^(bit(16)-16);}}
int run(vector<U>&opts){int best=10000,xx=-1;do{ch=false;best=10000;xx=-1;
 for(int q=0;q<ny;q++)for(int t=0;t<2;t++){U S=shore[q][t];int e=0;for(U x=S;x;x&=x-1)e+=pc(g[ct(x)]&S);if(e>2*ee[q])return -1;if(e==2*ee[q])for(U x=S;x;x&=x-1){int i=ct(x);if(!add(i,S&~f[i],0))return -1;}}
 for(int i=0;i<28;i++){if(pc(g[i])>14)return -1;if(pc(g[i])==14&&!add(i,all&~f[i],0))return -1;for(int j=0;j<i;j++){int c=pc(g[i]&g[j]),lim=2-bool(g[i]&bit(j));if(c>lim)return -1;if(c==2&&!put(i,j,0))return -1;if(c==lim){if(!add(i,g[j]&~f[i],0)||!add(j,g[i]&~f[j],0))return -1;}}}
 for(int i=4;i<28;i++){if(f[i]==all)continue;int dc=0;U OR=0,AND=all;for(U m:d[i])if((m&f[i])==g[i]){OR|=m;AND&=m;dc++;}if(!dc)return -1;if(!add(i,AND&~f[i],1)||!add(i,~(OR|f[i])&all,0))return -1;if(dc>1&&dc<best)best=dc,xx=i;}
 }while(ch);if(xx<0)return -2;opts.clear();for(U m:d[xx])if((m&f[xx])==g[xx])opts.push_back(m);return xx;}
};
long long survivors=0,dead[10]={};int limitrow=5000;U gg[28];int rh[28][28];struct Wd{U m;int sig[4];};vector<Wd> vec;vector<int> at[28];U sat[28];int lbd[4][2];
int hcost(int t){return (t<0?-t:t);}
bool localfit(int x,const vector<int>&li){
 vector<U> words;int vv[28];for(int j=0;j<28;j++)vv[j]=rh[x][j];int ycnt=vv[x];vv[x]=0;
 for(int id:li){U m=vec[id].m^bit(x);bool ok=true;for(U z=m;z;z&=z-1)if(!vv[ct(z)]){ok=false;break;}if(ok)words.push_back(m);}
 int visits=0;
 auto rec=[&](auto&&self,int left,vector<U>&ww)->bool{
   if(++visits>limitrow)return true;U req=0,ones=0;int sum=0,dup=0;for(int j=0;j<28;j++)if(vv[j]){req|=bit(j);sum+=vv[j];if(vv[j]>left)return false;if(vv[j]==1)ones|=bit(j);else dup++;}
   if(!req)return (left==0||find(ww.begin(),ww.end(),0U)!=ww.end());if(left==0)return false;
   unsigned cnt[28]={};U allsee=0;int maxw=0;
   for(U w:ww){if(w&~req)continue;unsigned n=pc(w);maxw=max(maxw,(int)n);allsee|=w;for(U z=w;z;z&=z-1)cnt[ct(z)]++;}
   if(allsee!=req||sum>left*maxw)return false;
   int i=ct(req);for(U z=req;z;z&=z-1){int j=ct(z);if(cnt[j]<cnt[i])i=j;}
   for(U w:ww)if((w&bit(i))&&!(w&~req)){
    for(U z=w;z;z&=z-1)vv[ct(z)]--;
    vector<U>qq;U banned=w&ones;for(U m:ww)if(!(m&banned)&&pc(m&w)<2)qq.push_back(m);
    bool ok=self(self,left-1,qq);
    for(U z=w;z;z&=z-1)vv[ct(z)]++;if(ok)return true;
   }return false;
 };
 return rec(rec,ycnt,words);
}
bool exterior(Board &B){
 for(int i=0;i<28;i++){gg[i]=B.g[i];sat[i]=0;for(int j=0;j<28;j++){rh[i][j]=i==j?14-pc(gg[i]):2-bool(gg[i]&bit(j))-pc(gg[i]&B.g[j]);if(j!=i&&!rh[i][j])sat[i]|=bit(j);}at[i].clear();}
 for(int d=0;d<ny;d++)for(int t=0;t<2;t++){int e=0;for(U w=shore[d][t];w;w&=w-1)e+=pc(gg[ct(w)]&shore[d][t]);lbd[d][t]=e/2;}
 vec.clear();for(U m:d[28]){bool ok=1;for(U z=m;z;z&=z-1)if(m&sat[ct(z)]){ok=0;break;}if(!ok)continue;
 for(int i=0;i<28;i++)if(pc(m&gg[i])>2-bool(m&bit(i))){ok=0;break;}if(!ok)continue;
 Wd w;w.m=m;int ix=0;for(int j=0;j<2;j++)for(int n=2;n<4;n++)if(!(gg[j]&bit(n)))w.sig[++ix]=int(bool(m&bit(n)))-int(bool(m&bit(j)));w.sig[0]=0;
 for(int h=1;h<ny;h++)if(w.sig[h]&&lbd[h][w.sig[h]<0]+pc(m&shore[h][w.sig[h]<0])>ee[h]){ok=0;break;}if(!ok)continue;
 int n=vec.size();vec.push_back(w);for(U z=m;z;z&=z-1)at[ct(z)].push_back(n);
 }
 for(int i=0;i<28;i++){U orr=0;for(int q:at[i])orr|=vec[q].m;for(int j=0;j<28;j++)if(rh[i][j]&&!(orr&bit(j))){dead[0]++;return false;}}
 // Try the smallest candidate lists first. Reaching a search budget retains the candidate.
 array<int,28> order;for(int i=0;i<28;i++)order[i]=i;sort(order.begin(),order.end(),[](int i,int j){return at[i].size()<at[j].size();});
 for(int i:order)if(!localfit(i,at[i])){dead[1]++;return false;}
 return true;
}

bool dfs(Board b,int dep){if(nodes++>=cap)return false;de=max(de,dep);vector<U>os;int x=b.run(os);if(x==-1)return true;if(x==-2){for(int i=4;i<28;i++)if(find(d[i].begin(),d[i].end(),b.g[i])==d[i].end())return true;leaves++;if(exterior(b)){survivors++;if(true){fprintf(stderr,"H %d %d",k,idx);for(U z:b.g)fprintf(stderr," %u",z);fprintf(stderr,"\n");}}return true;}for(U m:os){Board c=b;if(!c.add(x,m&~c.f[x],1)||!c.add(x,all&~(m|c.f[x]),0))continue;if(!dfs(c,dep+1))return false;}return true;}
int main(int ac,char**av){int lim=ac>1?atoi(av[1]):10000;char tag;while(scanf(" %c",&tag)==1){if(tag!='M')return 8;scanf("%d%d%d%d%d",&k,&idx,&u0,&v0,&ny);for(auto&q:base)scanf("%u",&q);memset(shore,0,sizeof(shore));for(int q=0;q<ny;q++)for(int i=0;i<28;i++){scanf("%d",&rhs[q][i]);if(rhs[q][i])shore[q][rhs[q][i]<0]|=bit(i);}for(auto&l:d){int n;scanf("%d",&n);l.resize(n);for(auto&b:l)scanf("%u",&b);}Board b;b.init();leaves=nodes=de=0;survivors=0;memset(dead,0,sizeof(dead));cap=lim;bool done=dfs(b,0);printf("%d %d %d %lld %lld %d %lld %lld %lld\n",k,idx,done,nodes,leaves,de,survivors,dead[0],dead[1]);fflush(stdout);}}
