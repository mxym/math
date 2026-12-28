#include <cstdint>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <set>
#include <cassert>
#include <map>
#include <cstring>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}U b(int x){return U(1)<<x;}int ct(U x){return __builtin_ctzll(x);}
struct Temp {int a[16];vector<int> words;};vector<Temp>T;int ff[58][5]={},dark[10][5]={},verts[5][16],wr[10][58],xs[5];
U ft[5]={},P[10]={},M[10]={},all=(U(1)<<58)-1;
void init(){for(int i=0;i<5;i++){int*v=verts[i];for(int x=0;x<4;x++){v[x]=x;ff[x][i]=x<2?1:-1;}v[4]=4+2*i;v[5]=5+2*i;v[6]=4+2*((i+4)%5);v[7]=5+2*((i+4)%5);for(int j=0;j<8;j++){v[8+j]=14+8*i+j;ff[v[8+j]][i]=j<4?-1:1;}for(int m=0;m<16;m++)ft[i]|=b(v[m]);ff[v[4]][i]=ff[v[7]][i]=1;ff[v[5]][i]=ff[v[6]][i]=-1;}
for(int i=0;i<5;i++)for(int s=0;s<2;s++){int k=2*i+s,sg=s?-1:1;for(int x=0;x<58;x++){int kb=(x<4?2*((x<2)!=(sg==1)):x<14?0:x>=54?1:int(((x-14)%8<4)==(sg==1)));int on=(x<4&&((x<2)==(sg==1)));int y=3*on-kb-sg*(ff[x][i]+ff[x][(i+1)%5]);assert(abs(y)<=1);wr[k][x]=y;if(y>0)P[k]|=b(x);if(y<0)M[k]|=b(x);}assert(pc(P[k])==4&&pc(M[k])==26);}}
struct Board{U K[58]={},G[58]={};bool change=false;int why=0;
bool put(int x,int y,bool v){bool z=G[x]&b(y);if(K[x]&b(y))return z==v;K[x]|=b(y);K[y]|=b(x);if(v){G[x]|=b(y);G[y]|=b(x);}change=true;return 1;}
bool mass(int i,U m,bool v){while(m){int k=ct(m);m&=m-1;if(!put(i,k,v))return 0;}return 1;}
bool linear(int i,U pos,U neg,int rhs){int t=rhs-pc(G[i]&pos)+pc(G[i]&neg);U p=pos&~K[i],n=neg&~K[i];if(t>pc(p)||t< -pc(n))return 0;if(t==pc(p)){if(!mass(i,p,1)||!mass(i,n,0))return 0;}else if(t== -pc(n)){if(!mass(i,p,0)||!mass(i,n,1))return 0;}return 1;}
int run(){for(int x=0;x<58;x++)put(x,x,0); for(int i=0;i<5;i++){auto &B=T[xs[i]];auto v=verts[i];for(int x=0;x<16;x++)for(int y=0;y<x;y++)if(!put(v[x],v[y],bool(B.a[x]&(1<<y))))return -1;}
for(int x=0;x<4;x++)for(int y=54;y<58;y++)if(!put(x,y,x<2?(y-54)/2==x:(y-54)%2==x-2))return -1;
for(int x=0;x<4;x++){if(pc(G[x])!=14)return -1;if(!mass(x,all&~K[x],0))return -1;}
for(int i=0;i<5;i++)for(int s=0;s<2;s++){int y=4+2*i+s;int sg=s?-1:1;if(!(G[4+2*i]&b(5+2*i)))continue;U pos=0;
 for(int x=0;x<58;x++){int fd=sg*(-ff[x][i]+ff[x][(i+1)%5]);if(fd>0)assert(K[y]&b(x));int val=3*(x==y)-bool(G[y]&b(x))+fd;if(val>0)pos|=b(x);}
 assert(pc(pos)==6);for(U u=pos;u;u&=u-1){int x=ct(u);if(!mass(x,(pos&~K[x]),0))return -13; U lu=(G[x]&pos)&~(b(4+2*i)|b(5+2*i));if(lu)return -14;}}
return prop();}
bool fano(int e){
 int a=4+2*e,bp=a+1,j=(e+1)%5;
 if(G[a]&b(bp))return true;
 if(!(K[a]&b(bp)))return true;
 U sg[2]{},fix=0;
 for(int i=0;i<58;i++){int c=3*((i==a)-(i==bp))-ff[i][e]+ff[i][j];int tab=0;bool va[2]{},vb[2]{};
  for(int t=0;t<2;t++)for(int u=0;u<2;u++){
   if((K[a]&b(i))&&(bool(G[a]&b(i))!=t))continue;
   if((K[bp]&b(i))&&(bool(G[bp]&b(i))!=u))continue;
   int val=c-t+u;
   if(abs(val)<=1){tab|=1<<(val+1);va[t]=vb[u]=true;}
  }
  if(!tab)return false;
  if(!va[0]&&!put(a,i,1))return false;
  if(!va[1]&&!put(a,i,0))return false;
  if(!vb[0]&&!put(bp,i,1))return false;
  if(!vb[1]&&!put(bp,i,0))return false;
  if(pc(tab)==1){fix|=b(i);if(tab==1)sg[0]|=b(i);if(tab==4)sg[1]|=b(i);}
 }
 for(int t=0;t<2;t++){
  U S=sg[t],O=sg[t^1];if(pc(S)>7)return false;
  for(U z=S;z;z&=z-1){int i=ct(z);if(G[i]&S)return false;if(!mass(i,S&~K[i],0))return false;
   if(pc(G[i]&O)>4)return false;
   if(pc(G[i]&O)==4&&!mass(i,O&~K[i],0))return false;
   if(pc(O)==7&&pc(O&~(K[i]&~G[i]))<4)return false;
   if(pc(O)==7&&pc(O&~(K[i]&~G[i]))==4&&!mass(i,O&~K[i],1))return false;
  }
  // No exterior/own-shore vertex can see two like-signed Fano sites.
  for(int i=0;i<58;i++)if(fix&~O&b(i)){U z=G[i]&S;if(pc(z)>1)return false;if(z&&!mass(i,S&~K[i],0))return false;}
 }
 return true;
}
int prop(){U zp[5]={},zm[5]={};for(int t=0;t<5;t++)for(int u=0;u<58;u++){int v=ff[u][t]-ff[u][(t+2)%5];if(v>0)zp[t]|=b(u);if(v<0)zm[t]|=b(u);}
int it=0;do{change=false;it++;for(int e=0;e<5;e++)if(!fano(e))return 20;
for(int i=0;i<58;i++){if(pc(G[i])>14)return 1;if(pc(G[i])==14)if(!mass(i,all&~K[i],0))return 1;
 for(int s=0;s<10;s++)if(!linear(i,M[s],P[s],4+4*wr[s][i]))return 2;}
for(int s=0;s<10;s++){
 U n=M[s];int en=0;U ex=P[s]&~U(15);assert(pc(ex)==2);int c=ct(ex),d=ct(ex&(ex-1));int mx=16+(!bool(K[c]&b(d))||bool(G[c]&b(d)));
 for(U u=n;u;u&=u-1){int x=ct(u);U ad=G[x]&n;en+=pc(ad);
   for(U l=ad;l;l&=l-1){int y=ct(l);if(G[y]&ad)return 7;if(!mass(y,ad&~K[y],0))return 7;}
 }en/=2;if(en>mx)return 7;if(en==17&&!put(c,d,1))return 7;
 if(en==mx)for(U u=n;u;u&=u-1){int y=ct(u);if(!mass(y,n&~K[y],0))return 7;}
}
for(int s=0;s<5;s++){for(U S:{zp[s],zm[s]}){int e=0;for(U u=S;u;u&=u-1)e+=pc(G[ct(u)]&S);if(e>6)return 8;if(e==6)for(U u=S;u;u&=u-1){int y=ct(u);if(!mass(y,S&~K[y],0))return 8;}}}
for(int i=0;i<5;i++)for(int s=0;s<2;s++){int y=4+2*i+s,sg=s?-1:1;if(!(G[4+2*i]&b(5+2*i)))continue;U neg=0;for(int x=0;x<58;x++){int fd=sg*(-ff[x][i]+ff[x][(i+1)%5]);if((K[y]&b(x))&&3*(x==y)-bool(G[y]&b(x))+fd<0)neg|=b(x);}
 int e=0;for(U u=neg;u;u&=u-1)e+=pc(G[ct(u)]&neg);if(e>4)return 9;if(e==4)for(U u=neg;u;u&=u-1){int w=ct(u);if(!mass(w,neg&~K[w],0))return 9;}}
for(int i=0;i<58;i++)for(int j=0;j<i;j++){int ck=pc(G[i]&G[j]),lim=2-bool(G[i]&b(j));if(ck>lim)return 3;
 if(ck==2 && !put(i,j,0))return 3;
 if(ck==lim){if(!mass(i,G[j]&~K[i],0)||!mass(j,G[i]&~K[j],0))return 4;}
 if(i<4||j<4){int p=i<4?i:j, x=(p==i?j:i);if(!linear(x,G[p],0,2-bool(G[p]&b(x))))return 5;}
}
for(int s=0;s<5;s++){auto vv=verts[s];auto &B=T[xs[s]];for(int u=0;u<58;u++)if(!(ft[s]&b(u))){int m=0,k=0;for(int i=0;i<16;i++){m|=bool(G[u]&b(vv[i]))<<i;k|=bool(K[u]&b(vv[i]))<<i;}int AND=65535,OR=0,n=0;for(int q:B.words)if((q&k)==m){AND&=q;OR|=q;n++;}if(!n)return 6;for(int i=0;i<16;i++)if(!(k&(1<<i))&&((AND&(1<<i))||!(OR&(1<<i))))if(!put(u,vv[i],bool(AND&(1<<i))))return 6;}}
/* No catalogue of 230 populations used. */
}while(change); return 0;}
};
bool back=false;int depthlimit=128;long long nodes,deepest;
typedef pair<U,U> Step;
struct Choice{int v=-1;vector<Step>a; };
bool solve(Board &w,int dep){nodes++;deepest=max(deepest,(long long)dep);if(w.prop())return false;if(dep==depthlimit)return true;
Choice b0;int pr=100000;auto offer=[&](int v,vector<Step>&a,int score){if(!a.empty()&&score<pr){b0={v,a};pr=score;}};
for(int v=0;v<58;v++)for(int p=0;p<4;p++)if(v!=p){U unk=w.G[p]&~w.K[v];int n=pc(unk),k=2-bool(w.G[p]&b(v))-pc(w.G[p]&w.G[v]);if(n>1&&(k==1||k==n-1)){vector<Step> opts;for(U u=unk;u;u&=u-1){int l=ct(u);opts.emplace_back(unk,k==1?b(l):(unk^b(l)));}offer(v,opts,10*n-(v<14?4:0));}}
for(int j=0;j<5;j++)for(int v=0;v<58;v++)if(!(ft[j]&b(v))){auto&t=T[xs[j]];auto rr=verts[j];int A=0,K=0;for(int k=0;k<16;k++){A|=int(bool(w.G[v]&b(rr[k])))<<k;K|=int(bool(w.K[v]&b(rr[k])))<<k;}if(K==65535)continue;vector<Step> opts;U mask=ft[j]&~w.K[v];for(int q:t.words)if((q&K)==A){U x=0;for(int k=0;k<16;k++)if(q&(1<<k))x|=b(rr[k]);opts.emplace_back(mask,x&mask);}if(opts.size()>1)offer(v,opts,10*opts.size()-min(8,pc(mask)));}
if(b0.v<0)return true;
if(back)reverse(b0.a.begin(),b0.a.end());for(auto z:b0.a){Board u=w;if(!u.mass(b0.v,z.second,1)||!u.mass(b0.v,z.first&~z.second,0))continue;if(solve(u,dep+1))return true;}return false;}
int main(int argc,char**argv){back=argc>1;init();int n;cin>>n;assert(n==40);T.resize(n);for(auto &t:T){for(auto &k:t.a)cin>>k;int h;cin>>h;assert(h==113);t.words.resize(h);for(auto&v:t.words)cin>>v;}
 int j;vector<int>jobs;while(cin>>j)jobs.push_back(j);if(back)reverse(jobs.begin(),jobs.end());
 int hard=0,open=0;for(int ix:jobs){int u=ix;for(int k=4;k>=0;k--){xs[k]=u%40;u/=40;}Board B;if(!B.run()){hard++;if(solve(B,0)){open++;cout<<"OPEN "<<ix<<endl;}}}
 cout<<"templates="<<n<<" orbits="<<jobs.size()<<" after_propagation="<<hard<<" search_nodes="<<nodes<<" maximum_depth="<<deepest<<" open="<<open<<endl;return open?2:0;}

