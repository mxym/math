#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using V=array<int,16>;using G=array<U,33>;struct A1{int x,y,z,H[2];};struct Hf{U h;vector<array<U,26>> B;};struct Board{array<U,18>K;array<Hf,3>V;};
using Arm=array<int,32>;using J=pair<G,int>;
U bit(int i){return U(1)<<i;}int pc(U a){return __builtin_popcountll(a);}int lo(U a){assert(a);return __builtin_ctzll(a);}
vector<int> ids(U a){vector<int>v;while(a){v.push_back(lo(a));a&=a-1;}return v;}
array<U,16>C;vector<Board>bs;
vector<vector<int>> cycles(const vector<int>&P,const U* A,int x){vector<vector<int>>q;for(int y:P)if(y!=x && pc(A[x]&A[y])==1){vector<int>l{x,y};bool ok=1;while(l.size()<8){vector<int>j;for(int t:P)if(t!=l.back()&&t!=l[l.size()-2]&&pc(A[t]&A[l.back()])==1)j.push_back(t);if(j.size()!=1||find(l.begin(),l.end(),j[0])!=l.end()){ok=0;break;}l.push_back(j[0]);}if(ok&&pc(A[x]&A[l.back()])==1)q.push_back(l);}return q;}
vector<Arm> arms(const Hf&hf,int sw,int ax,int ay,const A1&T,int i){
 U h=hf.h;U P=(h&511)|(15ull<<18),M=(h&(511<<9))|(15ull<<22);if(sw)swap(P,M);
 set<Arm>o;auto base=cycles(ids(255),C.data(),T.x);assert(base.size()==2);
 for(auto&A:hf.B){array<U,26>cores;for(int k=0;k<26;k++)cores[k]=A[k]&(P|M);
 for(auto&v:cycles(ids(P),cores.data(),ax)){V u;u.fill(-1);for(int j=0;j<8;j++)u[base[0][j]]=v[j];U oh=0;for(int j=0;j<8;j++)if(u[j]<18)oh|=bit(j);if(oh!=(T.H[i]&255))continue;
 for(int n=8;n<16;n++){U m=0;for(int xi:ids(C[n]))m|=bit(u[xi]);for(int target:ids(M))if((A[target]&P)==m){u[n]=target;break;}if(u[n]<0)break;}
 if(u[15]<0||u[T.y]!=ay||u[T.z]<18)continue;for(int n=8;n<16;n++)if(u[n]<18)oh|=bit(n);if(oh!=U(T.H[i]))continue;
 {Arm ar;for(int j=0;j<16;j++){ar[j]=u[j]>=18?-1:u[j];ar[16+j]=A[u[j]]&((1<<18)-1);}o.insert(ar);}
 }}
 return vector<Arm>(o.begin(),o.end());
}

void centers(const A1 &L,const A1 &R,int it){
 long long tried=0,matched=0,pass=0;
 for(const Board&bo:bs)for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)for(int sw=0;sw<2;sw++){
 auto cs=ids(bo.V[i].h&bo.V[j].h);int x=cs[sw],y=cs[1-sw];auto a=arms(bo.V[i],sw,x,y,L,it),b=arms(bo.V[j],sw,x,y,R,it);
 tried+=a.size()*b.size();for(const auto&f:a)for(const auto&g:b){
 if(f[16+L.z]!=g[16+R.z])continue;matched++;
 G A={};copy(bo.K.begin(),bo.K.end(),A.begin());int n=18;
 auto paste=[&](const Arm&s,int z){V names;for(int p=0;p<16;p++)names[p]=(s[p]<0)?(p==z?32:n++):s[p];
 for(int p=0;p<16;p++){int t=names[p];if(t>=18)for(int v:ids(s[p+16])){A[t]|=bit(v);A[v]|=bit(t);}for(int v:ids(C[p]))A[t]|=bit(names[v]);}};
 paste(f,L.z);paste(g,R.z);assert(n==32);
 bool ok=1;for(int t=0;t<33&&ok;t++)for(int u=0;u<t;u++)if(pc(A[t]&A[u])>2-int(A[t]>>u&1)){ok=0;break;}pass+=ok;
 }}
 cout<<"exact "<<tried<<" "<<matched<<" "<<pass<<endl;assert(pass==0);
}
int main(){for(int j:{43,86,89,101,149,172,178,202}){static int n=8;C[n]=j;for(int u:ids(j))C[u]|=bit(n);++n;}int k;cin>>k;bs.resize(k);for(auto&b:bs){for(auto&v:b.K)cin>>v;for(auto&h:b.V){int n;cin>>h.h>>n;h.B.resize(n);for(auto&v:h.B){copy(b.K.begin(),b.K.end(),v.begin());for(int i=18;i<26;i++){cin>>v[i];for(int j:ids(v[i]))v[j]|=bit(i);}for(int i=18;i<22;i++){U m;cin>>m;v[i]|=m<<22;for(int j:ids(m))v[j+22]|=bit(i);}}}}
 int g;cin>>g;for(int l=0;l<g;l++){A1 u,v;int n;for(auto r:{&u,&v})cin>>r->x>>r->y>>r->z>>r->H[0]>>r->H[1];cin>>n;centers(u,v,0);centers(u,v,1);}}
