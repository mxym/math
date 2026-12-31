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
void fac(G &g,int j,set<G>&out){
 if(j==35){G best=g;array<int,3> p={0,1,2};do{auto tr=[&](int i){return 23<=i&&i<26?23+p[i-23]:i;};G s{};for(int a=0;a<35;a++)for(U t=g[a];t;t&=t-1)s[tr(a)]|=bit(tr(at(t)));best=min(best,s);}while(next_permutation(p.begin(),p.end()));out.insert(best);return;}
 int k=2-pc(g[21]&g[j]);if(k<0||k>2)return;for(int pat=0;pat<128;pat++)if(pc(pat)==k){
  for(int z=pat;z;z&=z-1)link(g,j,23+at(z));bool pass=true;for(int z=pat;z&&pass;z&=z-1){int b=23+at(z);for(int w=0;w<35;w++)if(rem(g,b,w)<0){pass=false;break;}}
  for(int w=0;w<35&&pass;w++)if(rem(g,j,w)<0)pass=false;if(pass)fac(g,j+1,out);for(int z=pat;z;z&=z-1)unlink(g,j,23+at(z));}}
int main(int argc,char**argv){ios::sync_with_stdio(false);B=readp("B");Q=readp("C");assert(B.size()==330&&Q.size()==1260);int idx,b,c,m;const U near=30|(U(30)<<7)|(U(30)<<14);while(cin>>idx>>b>>c>>m){auto g=get(b,c,m);set<G>best;int p=-1,minr=10;for(int i=0;i<7;i++)if(pc(g[21+i]>>21)==1)minr=min(minr,pc(g[21+i]&near));
 int nraw=-1;for(int i=0;i<7;i++)if(pc(g[21+i]>>21)==1&&pc(g[21+i]&near)==minr){auto q=options(g,i);set<G>s;for(auto &z:q){fac(z,30,s);if(p>=0&&s.size()>=best.size())break;}if(p==-1||s.size()<best.size()){p=i;best=move(s);nraw=q.size();}if(best.empty())break;}
 cout<<idx<<" "<<b<<" "<<c<<" "<<m<<" "<<p<<" "<<minr<<" "<<nraw<<" "<<best.size()<<"\n";if(argc>1)for(const auto&v:best){cout<<"K";for(U u:v)cout<<" "<<u;cout<<"\n";}}}
