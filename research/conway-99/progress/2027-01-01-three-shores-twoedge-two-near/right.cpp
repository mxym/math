#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using T=array<int,7>;using C=array<int,4>;using G=array<U,35>;int pc(U x){return __builtin_popcountll(x);}int at(U v){return __builtin_ctzll(v);}U bit(int i){return U(1)<<i;}
const int E[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{1,5},{3,5},{2,6},{4,6},{5,6}};
const int P[][2]={{1,4},{1,5},{2,3},{2,6},{3,5},{4,6},{5,6}};
vector<T>readp(string name){ifstream f(name+"perm.txt");vector<T>v;T t;while(f>>t[0]){for(int i=1;i<7;i++)f>>t[i];v.push_back(t);}return v;}
void link(G&g,int i,int j){g[i]|=bit(j);g[j]|=bit(i);}
void unlink(G&g,int i,int j){g[i]^=bit(j);g[j]^=bit(i);}
int rem(const G&g,int i,int j){return 2+12*(i==j)-int((g[i]>>j)&1)-pc(g[i]&g[j]);}
vector<T>B,Q;G get(int b,int c,int m){G g{};int v[]={0,7,14};for(int h=0;h<3;h++){for(auto r:E)link(g,7*h+r[0],7*h+r[1]);for(int i=0;i<7;i++){int t=(h==0?i:h==1?B[b][i]:Q[c][i]);for(int j:P[t])link(g,21+i,7*h+j);}}link(g,0,7);link(g,0,14);link(g,7,14);int k=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++,k++)if(m>>k&1)link(g,21+i,21+j);return g;}
void match(G&g,int f,int cap,set<G>&valid){
 if(!f){for(int i=0;i<35;i++)for(int j=0;j<i;j++)if(rem(g,i,j)<0)return;
 // Quotient only permutations of the three unlabelled blind neighbors. Conjugate the completed partial support.
 G best=g;array<int,3>p={0,1,2};do{if(cap==23&&p[0])continue;auto tr=[&](int i){return 23<=i&&i<26?23+p[i-23]:i;};G a{};
 for(int i=0;i<35;i++)for(U u=g[i];u;u&=u-1)a[tr(i)]|=bit(tr(at(u)));best=min(best,a);
 }while(next_permutation(p.begin(),p.end()));valid.insert(best);return;}
 int i=__builtin_ctz(f);int g1=f^(1<<i);for(int h=g1;h;h&=h-1){int j=__builtin_ctz(h);link(g,23+i,23+j);match(g,g1^(1<<j),cap,valid);unlink(g,23+i,23+j);}
}
vector<G> options(const G&K,int xd){
 int x=21+xd;U d=K[x]>>21;if(pc(d)!=1)return {};int y=21+at(d);T dc{};dc[0]=xd;dc[1]=y-21;int h=2;for(int i=0;i<7;i++)if(i!=dc[0]&&i!=dc[1])dc[h++]=i;
 auto tr=[&](int i){if(i<21)return i;int j=find(dc.begin(),dc.end(),i-21)-dc.begin();return j<2?21+j:28+j;};
 G base{};for(int i=0;i<28;i++)for(U z=K[i];z;z&=z-1)base[tr(i)]|=bit(tr(at(z)));
 array<C,3> a;for(int l=0;l<3;l++){int n=0;for(int j=0;j<7;j++){int q=rem(K,x,7*l+j);assert(q>=0);while(q--){assert(n<4);a[l][n++]=7*l+j;}}assert(n==4);}
 set<array<U,4>> ords;set<G> val;do{do{array<U,4>r;bool ok=true;for(int i=0;i<4;i++){r[i]=bit(a[0][i])|bit(a[1][i])|bit(a[2][i]);if(pc(r[i]&(bit(0)|bit(7)|bit(14)))>1)ok=false;
 for(U v=r[i];v;v&=v-1)for(U w=v&(v-1);w;w&=w-1)if(rem(K,at(v),at(w))<1)ok=false;
 for(int j=0;j<i;j++)if(pc(r[i]&r[j])>1)ok=false;}if(!ok)continue;sort(r.begin(),r.end());if(!ords.insert(r).second)continue;
 for(int cap:{23,26,27,28,29}){G g=base;for(int j=23;j<30;j++)link(g,21,j);link(g,22,cap);for(int j=0;j<4;j++)for(U v=r[j];v;v&=v-1)link(g,26+j,at(v));int fr=0;bool good=true;
 for(U v=g[21];v;v&=v-1){int i=at(v),n=pc(g[21]&g[i]);if(n>1||(i<=22&&n!=1))good=false;if(!n&&i>=23)fr|=1<<(i-23);}
 if(good&&!(pc(fr)%2))match(g,fr,cap,val);}
 }while(next_permutation(a[2].begin(),a[2].end()));}while(next_permutation(a[1].begin(),a[1].end()));return {val.begin(),val.end()};
}
using H41=array<U,41>; struct Star{array<U,7>mask;array<int,7>inn;int cap;};
vector<Star> stars(const G&k,int i,int j){vector<Star> o;vector<int> refs(35,-1);for(int t=0;t<21;t++)refs[t]=t;refs[21]=21+i;refs[22]=21+j;int lo=30;for(int v=0;v<7;v++)if(v!=i&&v!=j)refs[lo++]=21+v;
 for(const G&v:options(k,i)){Star s{};s.cap=-1;for(int a=0;a<7;a++){U t=v[23+a];for(U z=t;z;z&=z-1){int b=at(z);if(refs[b]>=0)s.mask[a]|=bit(refs[b]);}s.inn[a]=int(t>>23)&127;if(t&bit(22))s.cap=a;}assert(s.cap>=0);o.push_back(s);}return o;}
void put(H41&g,int i,int j){g[i]|=bit(j);g[j]|=bit(i);}void del(H41&g,int i,int j){g[i]^=bit(j);g[j]^=bit(i);}
bool good(const H41&g,int i,int j){return i==j||pc(g[i]&g[j])+int(g[i]>>j&1)<=2;}
bool local(const H41&g,int i){for(int j=0;j<41;j++)if(!good(g,i,j))return false;return true;}
bool clean(const H41&g){for(int i=0;i<41;i++)for(int j=0;j<i;j++)if(!good(g,i,j))return false;return true;}
long long Cnt[8],maxout=0,outct=0;int mode=0,idx;
void linkwing(H41&g,vector<int>&l,vector<int>&r,int k){
 if(k==(int)l.size()){
  Cnt[6]++;if(mode && (!maxout||outct<maxout)){cout<<"K";for(U v:g)cout<<" "<<v;cout<<"\n";outct++;}return;}
 for(int j=k;j<(int)r.size();j++){int u=l[k],v=r[j];put(g,u,v);if(local(g,u)&&local(g,v)) {swap(r[j],r[k]);linkwing(g,l,r,k+1);swap(r[j],r[k]);}del(g,u,v);}
}
void assign(H41&g,vector<int>&rest,int idx0,U left,U right,int cap,vector<int>&s,vector<int>&t){
 if(idx0==(int)rest.size()){Cnt[5]++;linkwing(g,s,t,0);return;}
 int v=rest[idx0];int kx=2-pc(g[v]&left),ky=2-pc(g[v]&right);if(kx<0||ky<0)return;
 // left/right are fully known neighborhoods of x,y. Candidate sites all new (>=28), shared site cap belongs to both. No other new point common.
 vector<int>lx,ly;for(U w=left&~((bit(28)-1)|bit(cap));w;w&=w-1)lx.push_back(at(w));for(U w=right&~((bit(28)-1)|bit(cap));w;w&=w-1)ly.push_back(at(w));assert(lx.size()==6&&ly.size()==6);
 for(int z=0;z<=min({kx,ky,1});z++)for(int a=0;a<64;a++)if(pc(a)+z==kx)for(int b=0;b<64;b++)if(pc(b)+z==ky){
 U add=z?bit(cap):0;for(int h=a;h;h&=h-1)add|=bit(lx[at(h)]);for(int h=b;h;h&=h-1)add|=bit(ly[at(h)]);
 for(U w=add;w;w&=w-1)put(g,v,at(w));bool ok=local(g,v);for(U w=add;ok&&w;w&=w-1)ok=local(g,at(w));if(ok)assign(g,rest,idx0+1,left,right,cap,s,t);for(U w=add;w;w&=w-1)del(g,v,at(w));}
}
void join(const G&K,int X,int Y,const Star&a,const Star&b){
 Cnt[0]++;int ax=a.cap,by=b.cap;if((ax<3)!=(by<3)||((a.mask[ax]^b.mask[by])&(bit(23)-1))!=0)return;Cnt[1]++;int cap=ax+28;H41 g{};for(int i=0;i<28;i++)g[i]=K[i];int ya[7],yb[7],end=35;
 for(int h=0;h<7;h++){ya[h]=28+h;yb[h]=h==by?cap:end++;}assert(end==41);
 auto add=[&](const Star&z,int*m){for(int i=0;i<7;i++){for(U r=z.mask[i];r;r&=r-1)put(g,m[i],at(r));for(int h=z.inn[i];h;h&=h-1)put(g,m[i],m[at(h)]);}};add(a,ya);add(b,yb);
 // Distinct exterior singles with same shore triple are impossible, already taken care of by three common roots in clean()
 if(!clean(g))return;Cnt[2]++;U nx=g[X],ny=g[Y];assert(pc(nx)==14&&pc(ny)==14&&pc(nx&ny)==1);U wx=nx&~(bit(Y)|bit(cap)),wy=ny&~(bit(X)|bit(cap));vector<int>l,r;
 for(U w=wx;w;w&=w-1){int z=at(w),n=pc(g[z]&wy);if(n>1||(!n&&z<28))return;if(!n)l.push_back(z);}
 for(U w=wy;w;w&=w-1){int z=at(w),n=pc(g[z]&wx);if(n>1||(!n&&z<28))return;if(!n)r.push_back(z);}
 if(l.size()!=r.size())return;Cnt[3]++;vector<int>rest;for(int i=21;i<28;i++)if(i!=X&&i!=Y)rest.push_back(i);sort(rest.begin(),rest.end(),[&](int i,int j){return pc(g[i]&(nx|ny))>pc(g[j]&(nx|ny));});assign(g,rest,0,nx,ny,cap,l,r);
}
int main(int argc,char**argv){ios::sync_with_stdio(false);bool save=argc>1;mode=save;string tag;while(cin>>tag){if(tag!="K"){string line;getline(cin,line);continue;}G prev;for(auto&r:prev)cin>>r;G K{};auto tr=[](int i){return i<23?i:(i>=30?i-7:i+5);};
 Star a{};a.cap=-1;for(int i=0;i<35;i++){int t=tr(i);for(U w=prev[i];w;w&=w-1){auto j=tr(at(w));if(t<28&&j<28)K[t]|=bit(j);if(t>=28){int h=t-28;if(j<28)a.mask[h]|=bit(j);else a.inn[h]|=1<<(j-28);if(j==22)a.cap=h;}}}assert(a.cap>=0);memset(Cnt,0,sizeof Cnt);outct=0;
 auto rs=stars(K,1,0);for(auto &b:rs)join(K,21,22,a,b);cerr<<"F roots "<<rs.size();for(auto n:Cnt)cerr<<' '<<n;cerr<<endl;}}
