#include <bits/stdc++.h>
using namespace std;using W=uint32_t;using M=uint64_t;int pc(M x){return __builtin_popcountll(x);}int bit(M m){return __builtin_ctzll(m);}using Dom=vector<array<W,18>>; 
struct Blocks {int s[4],r,ic,inv;};struct Board{W a[18];vector<Blocks>out;int tok(int m){int r=0;while(m){int i=bit(m);r|=a[i];m&=m-1;}return r;}
void get(int ic,int inv){vector<int>S,T;for(int i=0;i<9;i++)for(int j=0;j<i;j++){int x=a[i]&a[j];if(pc(x)==2)S.push_back(x+(1<<i)+(1<<j));}for(int i=0;i<18;i++){int m=a[i];for(int t=m;t;t&=t-1)for(int w=t&(t-1);w;w&=w-1)T.push_back((1<<i)+(t&-t)+(w&-w));}
for(int i=0;i<(int)S.size();i++)for(int j=0;j<i;j++){int b=S[i],d=S[j],bd=b|d;if((tok(b)|b)&d)continue;for(int k=0;k<(int)T.size();k++){int e=T[k];if(e&bd)continue;for(int l=0;l<k;l++){int f=T[l];if(f&(bd|e|tok(e)))continue;int r=262143^(bd|e|f);out.push_back({{b,d,e,f},r,ic,inv});}}}}};
int h[40],word[40],gidx[6][18],p[18],A0[18],pos=511,psh[3];vector<Board> bb;vector<int>groups[6][5];vector<array<W,18>>domains[6];
void init(){int n=0;for(int x=0;x<8;x++){int sz=4-pc(x)%2,np=(x==1||x==2)?1:2;for(int j=0;j<sz;j++){h[n]=j<np?1:-1;word[n]=x;n++;}}
for(int i=0;i<3;i++){int a=0;for(int j=0;j<28;j++)if(h[j]>0&&(word[j]>>i&1)==0)a++;psh[i]=9-a;for(int j=0;j<4;j++)word[n++]=8+i;}
for(int i=0;i<3;i++)for(int b=0;b<2;b++){int t=2*i+b;vector<int>xs;for(int x=0;x<8;x++)if((x>>i&1)==b)xs.push_back(x);stable_sort(xs.begin(),xs.end(),[](int x,int y){return pc(x)%2<pc(y)%2;});
int sub=0;for(int x:xs){for(int j=0;j<28;j++)if(word[j]==x)groups[t][sub].push_back(j);sub++;}for(int j=0;j<4;j++)groups[t][4].push_back(28+4*i+j);
int k=0;for(int l=0;l<5;l++)for(int v:groups[t][l])gidx[t][k++]=v;assert(k==18);}}
struct Temp{Board*bd;int face;array<W,18> def;int loc[40],aa[18],ws[5],per[18];vector<pair<vector<int>,vector<int>>>blocks;
void go(int k){if(k<(int)blocks.size()){auto&g=blocks[k];auto&v=g.first;auto&w=g.second;do{for(int j=0;j<(int)w.size();j++)per[v[j]]=loc[w[j]];go(k+1);}while(next_permutation(w.begin(),w.end()));return;}
array<W,18>s={};for(int i=0;i<18;i++)for(W m=bd->a[i];m;m&=m-1)s[per[i]]|=1u<<per[bit(m)];domains[face].push_back(s);}
void mak(int f,Blocks const&bl,Board&b){bd=&b;face=f;for(int j=0;j<18;j++)loc[gidx[f][j]]=j;
for(int u=0;u<2;u++)for(int v=0;v<2;v++){
 int ms[5]={bl.s[u],bl.s[1-u],bl.s[2+v],bl.s[3-v],bl.r};blocks.clear();bool ok=true;
 for(int i=0;i<5;i++)for(int s=0;s<2;s++){vector<int>src,dst;for(W m=ms[i];m;m&=m-1){int z=bit(m);if((z>=9)==s)src.push_back(z);}for(int j:groups[f][i]){int sign=i==4?((j-28-4*(f/2)>=psh[f/2])^(f%2)):(h[j]<0);if(sign==s)dst.push_back(j);}if(src.size()!=dst.size()){ok=false;break;}if(src.size())blocks.push_back({src,dst});}
 if(ok)go(0);}}};
int main(){init();int core=0;while(core<26){W a[9];for(int i=0;i<9;i++)cin>>a[i];for(int inv=0;inv<2;inv++){Board b={};for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(a[i]>>j&1){int u=inv?j:i,v=9+(inv?i:j);b.a[u]|=1u<<v;b.a[v]|=1u<<u;}b.get(core,inv);bb.push_back(b);}core++;}
Temp T;for(int f=0;f<6;f++){for(auto&b:bb){for(auto const&bl:b.out)T.mak(f,bl,b); // remove native and interior relabelling duplicates on this face exactly
if(domains[f].size()>1000000){sort(domains[f].begin(),domains[f].end());domains[f].erase(unique(domains[f].begin(),domains[f].end()),domains[f].end());}}
sort(domains[f].begin(),domains[f].end());domains[f].erase(unique(domains[f].begin(),domains[f].end()),domains[f].end());cerr<<f<<" domain "<<domains[f].size()<<endl;
ofstream o("face"+to_string(f)+".bin",ios::binary);int n=domains[f].size();o.write((char*)gidx[f],18*sizeof(int));o.write((char*)&n,4);for(auto&d:domains[f])o.write((char*)d.data(),18*sizeof(W));domains[f].clear();}
}
