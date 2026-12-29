#include <bits/stdc++.h>
using namespace std;using L=uint64_t;using Fld=array<L,2>; struct Gr{array<L,39>A{};array<Fld,4>F{};array<array<L,2>,12>D{};bool operator==(const Gr&b)const{return A==b.A&&F==b.F&&D==b.D;}};
struct K{int k,a,b;L u,v;};array<array<int,3>,6>P;
Gr graph(K k,int l){
 int d=l%2;l/=2;int c=l%2;l/=2;int b=l%6;l/=6;int a=l%6;l/=6;int t=l%2;l/=2;int flip=l;assert(0<=flip&&flip<2);
 int dk[12],cell[36];for(int i=0;i<6;i++){dk[i]=6*t+3*((i/3)^c)+P[a][i%3];dk[6+i]=6*(1-t)+3*((i/3)^d)+P[b][i%3];}
 for(int z=0;z<36;z++){int x=dk[z/6]%6,y=dk[6+z%6]%6;cell[z]=t?6*y+x:6*x+y;}
 auto trans=[&](L m){L n=0;for(int i=0;i<36;i++)if(m>>i&1)n|=1ull<<cell[i];return n;};
 L A=trans(k.u),B=trans(k.v);auto tip=[&](int s,int z){L bits=s?B:A;int i=cell[z];assert(bits>>i&1);return 15+(s^flip)*12+__builtin_popcountll(bits&((1ull<<i)-1));};
 Gr g;auto edge=[&](int i,int j){assert(i!=j);g.A[i]|=1ull<<j;g.A[j]|=1ull<<i;};
 int root[2]={flip,1-flip};edge(root[0],root[1]);edge(root[0],2);edge(root[1],2);
 for(int d=0;d<12;d++)for(int h=d+1;h<12;h++)if(d/6==h/6&&d/3!=h/3&&d%3!=h%3)edge(3+dk[d],3+dk[h]);
 for(int r=0;r<2;r++)for(int s=0;s<2;s++){auto&f=g.F[2*r+s];f[0]=3;f[1]=1ull<<2;
 for(int j=0;j<6;j++){int site=3+dk[6*r+j];f[!((j<3)^s)]|=1ull<<site;}}
 vector<int> Q[2][4];
 for(int s=0;s<2;s++)for(int z=0;z<36;z++)if((s?k.v:k.u)>>z&1){int i=tip(s,z);int x=z/6,y=z%6;edge(root[s],i);edge(3+dk[x],i);edge(3+dk[6+y],i);Q[s][2*(x/3)+y/3].push_back(z);
 for(int r=0;r<2;r++)for(int h=0;h<2;h++)if((((r?y:x)<3)^h))g.F[2*r+h][1]|=1ull<<i;}
 for(int h=0;h<2;h++){int code=h?k.b:k.a,perm[4];for(int j=3;j>=0;j--){perm[j]=code%6;code/=6;}
 int Lf[6],Rt[6];for(int x=0;x<6;x++){int z=x<3?h:3-h;Lf[x]=tip(0,Q[0][z].at(x%3));Rt[x]=tip(1,Q[1][z].at(x%3));}
 for(int x=0;x<3;x++){edge(Lf[x],Lf[3+P[perm[0]][x]]);edge(Rt[x],Rt[3+P[perm[1]][x]]);edge(Lf[x],Rt[3+P[perm[2]][x]]);edge(Lf[x+3],Rt[P[perm[3]][x]]);}}
 for(auto&f:g.F){assert(!(f[0]&f[1])&&__builtin_popcountll(f[0])==5&&__builtin_popcountll(f[1])==16);}
 // Reflection involution partitions the four 121 fields into the two ring pairs.
 for(int i=0;i<4;i+=2)if(g.F[i]>g.F[i+1])swap(g.F[i],g.F[i+1]);
 if(g.F[0]>g.F[2])swap(g.F[0],g.F[2]),swap(g.F[1],g.F[3]);
 // Every allowable active square is one cross edge plus the unordered root edge.
 // Explicit record of its two potential 226 positive diagonals and the tip attachments.
 int ct=0;for(int l=15;l<27;l++)for(int r=27;r<39;r++)if(g.A[l]>>r&1){
  assert((g.A[0]>>l&1)&&!(g.A[0]>>r&1)&&(g.A[1]>>r&1)&&!(g.A[1]>>l&1));
  g.D[ct++]={1ull|(1ull<<r),2ull|(1ull<<l)};}
 assert(ct==12);sort(g.D.begin(),g.D.end());return g;
}
int main(int ac,char**av){assert(ac==3);array<int,3>s={0,1,2};int h=0;do{P[h++]=s;}while(next_permutation(s.begin(),s.end()));
 ifstream f(av[1]),q(av[2]);vector<K>keys;vector<int>groups,perms;int r,rp,ip,checks=0;K k;
 while(f>>k.k>>k.u>>k.v>>k.a>>k.b){int i=keys.size();assert(bool(q>>r>>rp>>ip));assert(0<=r&&r<=i);
 if(r==i)assert(rp==ip);else{assert(groups.at(r)==r&&perms.at(r)==rp);assert(graph(k,ip)==graph(keys.at(r),rp));checks++;}
 keys.push_back(k);groups.push_back(r);perms.push_back(ip);}string extra;assert(!(q>>extra));cout<<keys.size()<<" keys, "<<checks<<" explicit marked physical 39-isomorphisms, "<<keys.size()-checks<<" representatives\n";}
