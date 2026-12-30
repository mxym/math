#include <array>
#include <unordered_map>
#include <cstdint>
struct Qtable {
 int n,sz,range,nb;
 vector<vector<L>> bs;vector<U>cuts;unordered_map<L,vector<L>>cache;
 Qtable(int nn):n(nn),sz(1<<nn),range(nn/2),nb((sz+63)/64),bs(sz*(nn+1),vector<L>(nb)),cuts(sz){
 for(int u=0;u<sz;u++){for(int b=0;b<sz;b++)if(!(pop(b)&1)){int v=pop(u&b)-pop(b)/2;bs[u*(n+1)+v+range][b/64]|=L(1)<<(b%64);}for(int j=0;j<n;j++)for(int i=0;i<j;i++)if((u>>i^u>>j)&1)cuts[u]|=U(1)<<pos(i,j);}}
 int getbit(int h,int k){
 int bann=0;for(int v=-range;v<=range;v++){
 bool ok=true;for(int c=-1;c<=2&&ok;c++)for(int t=-3;t<=3&&ok;t++){
 int q=h-9*c,y=v-c+3*t,e=k-22*c*h+99*c*c+23*t*t+2*t*(7*(v-c)-2*q);q-=t;
 ok=e>=y*y+abs(11*q-y)&&!(!q&&e&&e<28)&&!(abs(q)==1&&e<21);}
 if(!ok)bann|=1<<(v+range);}return bann;}
 vector<L> go(U g,int word){int sites[12],nn=0;for(int i=0;i<16;i++)if(word>>i&1)sites[nn++]=i;assert(nn==n);
 U G=0;for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(g>>pos(sites[i],sites[j])&1)G|=U(1)<<pos(i,j);
 if(n<=8&&cache.count((L)G))return cache[(L)G];int m=__builtin_popcountll((L)G)+__builtin_popcountll((L)(G>>64));
 vector<L>ok(nb);for(int b=0;b<sz;b++)if(!(pop(b)&1))ok[b/64]|=1ull<<(b%64);static int planes[3][13][1024]{};int index=(n==6?0:n==8?1:2);
 for(int u=0;u<sz;u++){int h=2*pop(u)-n;if(h<0)continue;U x=cuts[u]&G;int cut=__builtin_popcountll((L)x)+__builtin_popcountll((L)(x>>64));int num=7*n+4*h*h-7*m+14*cut;if(num%2||num<0){fill(ok.begin(),ok.end(),0);break;}
 int k=num/2;assert(k<1024);int& known=planes[index][h][k];if(!known)known=1+getbit(h,k);int banned=known-1;
 for(int v=banned;v;v&=v-1){auto&mask=bs[u*(n+1)+__builtin_ctz(v)];for(int j=0;j<nb;j++)ok[j]&=~mask[j];}}
 if(n<=8)cache[(L)G]=ok;return ok;}
};
struct Shortlocal {
 vector<vector<L>>allowed;
 int wm[3]={63,8129,0}; // the common label is bit 0, six-only bits 1..5, eight-only bits 6..12.
 int map[3][8192];
 Shortlocal(){wm[2]=wm[0]^wm[1];for(int j=0;j<3;j++)for(int m=0;m<8192;m++){int b=0,n=0;for(int i=0;i<13;i++)if(wm[j]>>i&1){if(m>>i&1)b|=1<<n;n++;}map[j][m]=b;}}
 void get(U g){static Qtable a(6),b(8),c(12);allowed={a.go(g,wm[0]),b.go(g,wm[1]),c.go(g,wm[2])};}
 bool ok(int mark){for(int j=0;j<3;j++){int v=map[j][mark];if(!((allowed[j][v/64]>>(v%64))&1))return false;}return true;}
} shorts;

