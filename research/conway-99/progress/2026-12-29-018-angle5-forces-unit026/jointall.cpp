#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <algorithm>
#include <set>
#include <map>
#include <unordered_map>
#include <vector>
#include <array>
#include <numeric>
#include <fstream>
#include <iostream>
#include <cstring>
using namespace std;using L=uint64_t;const L Ymask=(1u<<21)-1;int rx,iid,S,T,tot,gg[36],f[36],Y[36],A[21][21], ix=0;
struct Half{array<int,7> w={},o={};array<int,4> t={};int key=0;};using keyt=array<int,8>;map<keyt,vector<Half>> pools[2];
inline int pc(L v){return __builtin_popcountll(v);}
L small[36],base[36],fixed[36],fy[2]={},sy=0,header[36],XM=0,ok236[2]={},yy[36];
int face1[36],face2[36];
void load(int s){
 string fn="codes_"+to_string(rx)+"_"+to_string(iid)+"_"+to_string(s)+".txt";ifstream in(fn);assert(in.good());Half h;
 while(in>>h.w[0]){
  for(int i=1;i<S;i++)in>>h.w[i];for(int i=0;i<S;i++)in>>h.o[i];for(int i=0;i<T;i++)in>>h.t[i];
  vector<int> p(S);iota(p.begin(),p.end(),0);
  keyt best={999999};set<vector<int>> pp;
  do{
   bool yes=true;for(int i=0;i<S-1;i++)if((h.w[p[i]]>>21)>(h.w[p[i+1]]>>21)){yes=false;break;}
   if(!yes)continue;
   keyt code={};for(int i=0;i<S;i++){for(int l=0;l<S;l++)code[i]|=((h.o[p[i]]>>p[l])&1)<<l;code[7]+=((h.w[p[i]]>>21)&1)<<i;}
   if(code<best){best=code;pp.clear();}if(code==best && (s==1||pp.empty()))pp.insert(p);
  }while(next_permutation(p.begin(),p.end()));
  for(auto&q:pp){
   Half k;for(int i=0;i<S;i++){k.w[i]=h.w[q[i]];k.o[i]=best[i];}
   for(int j=0;j<T;j++){k.t[j]=h.t[j]&Ymask;for(int i=0;i<S;i++)if(h.t[j]>>(21+q[i])&1)k.t[j]|=1<<(21+i);}
   pools[s][best].push_back(k);
  }
 }
}
void pin(L a,L b,bool val,L* m){while(a){int i=__builtin_ctzll(a);a&=a-1;if(val)m[i]|=b;else m[i]&=~b;}}
bool fill(Half const&u,Half const&v,L *K,L *yes){
 memcpy(yes,base,tot*8);
 for(int i=0;i<S;i++){int a=21+i;L l=(u.w[i]|v.w[i])&Ymask;yes[a]=l|(L(u.o[i])<<21);pin(l,1ull<<a,1,yes);}
 for(int i=0;i<2*T;i++){int a=21+S+i;L l=i<T?u.t[i]:v.t[i-T];yes[a]=l;pin(l,1ull<<a,1,yes);}
 for(int i=0;i<tot;i++){
  L ns=yes[i];for(int j=i+1;j<tot;j++)if(pc(ns&yes[j])>2-(int)(ns>>j&1))return false;
 }
 return true;
}
long long stat[9]={};
bool solve(Half const&u,Half const&v, bool collect){
 ++stat[0];L K[36]={},yes[36]={};if(!fill(u,v,K,yes))return false;stat[1]++;
 // Known supports: 21 Y, full f, full g. Forbid two same-shore 018 values
 L supp[3]={},all=(1ull<<tot)-1;for(int i=0;i<tot;i++){
  if(i<21)supp[0]|=1ull<<i;
  if(f[i])supp[1]|=1ull<<i; if(gg[i])supp[2]|=1ull<<i;
 }
 for(int i=0;i<tot;i++){K[i]=1ull<<i;for(auto w:supp)if(w>>i&1)K[i]|=w;}
 // Propagate common-neighbour budgets and exact field equations by enumerating complete row options,
 // jointly checking known actual neighbour masks and 4/2 color equations.
 for(int pass=0;pass<12;pass++){
  bool change=false;
  for(int i=0;i<tot;i++){
   for(int j=i+1;j<tot;j++){
    int k=pc(yes[i]&yes[j]),bound=2-(yes[i]>>j&1);
    if(k>bound)return false;
    if(k==2&&!(K[i]>>j&1)){K[i]|=1ull<<j;K[j]|=1ull<<i;change=true;}
    if(k==bound){L a=(yes[j]&~yes[i])&~K[i];while(a){int z=__builtin_ctzll(a);a&=a-1;K[i]|=1ull<<z;K[z]|=1ull<<i;change=true;}
     a=(yes[i]&~yes[j])&~K[j];while(a){int z=__builtin_ctzll(a);a&=a-1;K[j]|=1ull<<z;K[z]|=1ull<<j;change=true;}}
   }
  }
  stat[2]+=!pass;
  L FP=0,FM=0,GP=0,GM=0;for(int t=0;t<tot;t++){FP|=L(f[t]>0)<<t;FM|=L(f[t]<0)<<t;GP|=L(gg[t]>0)<<t;GM|=L(gg[t]<0)<<t;}
  for(int i=0;i<tot;i++){
   L already=yes[i],unk=all&~K[i];if(pc(unk)>15)continue;L it=unk,full=unk,any=0;bool have=false;
   for(;;){L nb=it|already;
    if(pc(nb)<=14 && pc(nb&31)-pc(nb&(Ymask^31))==-2-4*Y[i] && pc(nb&FP)-pc(nb&FM)==-4*f[i] && pc(nb&GP)-pc(nb&GM)==-4*gg[i]){
      int xp=pc(nb&FP),xm=pc(nb&FM),zp=pc(nb&GP),zm=pc(nb&GM);
      bool good= (f[i]!=0?min(xp,xm)==0:xp<=3)&&(gg[i]!=0?min(zp,zm)==0:zp<=3);
      for(int j=0;j<tot&&good;j++)if(j!=i&&pc(nb&yes[j])>2-(int)(nb>>j&1))good=false;
      if(good){have=true;full&=it;any|=it;if(full==0&&any==unk)break;}}
    if(!it)break;it=(it-1)&unk;
   }
   if(!have)return false;
   L rem=unk&~any; if(full||rem){K[i]|=full|rem;yes[i]|=full;pin(full|rem,1ull<<i,1,K);pin(full,1ull<<i,1,yes);change=true;}
  }
  if(!change)break;
 }
 stat[3]++;if(collect){for(int i=0;i<tot;i++)cout<<(f[i]+1)*3+gg[i]+1;cout<<" ";for(int i=0;i<tot;i++)cout<<yes[i]<<":"<<K[i]<<" ";cout<<"\n";}
 return true;
}
int main(int ac,char**av){rx=atoi(av[1]);iid=atoi(av[2]);S=6+(rx<2);T=10-S;tot=21+S+2*T;
 ifstream in("embdata");int z;for(int k=0;k<26*9;k++)in>>z;int b,c;bool ok=false;for(;in>>b>>c;){for(int i=0;i<21;i++)in>>f[i];if(b==rx&&c==iid){ok=true;break;}}assert(ok);
 for(int i=0;i<21;i++)Y[i]=i<5?1:-1;A[0][1]=A[1][0]=1;int h=5;for(int k=0;k<5;k++)for(int l=k+1;l<5;l++)for(int u=0;u<((k==0&&l==1)||k>=2?1:2);u++){A[h][k]=A[k][h]=A[h][l]=A[l][h]=1;h++;}
 for(int i=0;i<21;i++){gg[i]=3*(i==rx)-A[rx][i]-Y[i]-f[i];for(int j=0;j<21;j++)base[i]|=L(A[i][j])<<j;}
 for(int i=21+S;i<tot;i++){f[i]=-(i<21+S+T);gg[i]=-(i>=21+S+T);}
 load(0);load(1);long long ntot=0;for(auto&vv:pools[0])ntot+=vv.second.size()*pools[1][vv.first].size();cerr<<"all "<<ntot<<"\n";
 long long lim=ac>3?atoll(av[3]):ntot;
 for(auto& vv:pools[0]){auto&key=vv.first;for(int i=0;i<S;i++){f[21+i]=(key[7]>>i&1)?1:-1;gg[21+i]=-f[21+i];}
  auto&other=pools[1][key];
  for(auto&u:vv.second)for(auto&v:other){solve(u,v,true);if(stat[0]>=lim)goto end;}}
 end:cerr<<"checked";for(int i=0;i<=3;i++)cerr<<" "<<stat[i];cerr<<"\n";
}
