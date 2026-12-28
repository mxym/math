#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
#include <cstdint>
#include <set>
#include <map>
#include <chrono>
#include <numeric>
using namespace std;
int nh,base,h,rmax,mm[12];int eidx[12][12],tr[220],nt;using T=__uint128_t;int first(T x){uint64_t l=x;return l?__builtin_ctzll(l):64+__builtin_ctzll((uint64_t)(x>>64));}
T hard,all,tri[220];vector<int> cover[66];long long nodes=0,nraw=0,total=0;vector<int> ls;
struct Perm{array<int,12>a; vector<int>tr;}; vector<Perm>perms;set<vector<unsigned char>>seen;vector<vector<int>> reps;
void rec(T H,T A,int k){
 nodes++;
 if(k+h>rmax-base)return;
 if(!H){
  vector<unsigned char>w;for(int z:ls)w.push_back(z);sort(w.begin(),w.end());nraw++;
  if(seen.count(w))return;
  vector<int>R;for(int z:w)R.push_back(tr[z]);sort(R.begin(),R.end());reps.push_back(R);
  for(auto &f:perms){vector<unsigned char>v;for(int z:w)v.push_back(f.tr[z]);sort(v.begin(),v.end());seen.insert(v);}
  return;
 }
 int e=first(H);
 for(int j:cover[e])if((tri[j]&A)==tri[j]){
  int t=tr[j];ls.push_back(j);rec(H&~tri[j],A^tri[j],k+((t>>nh)==0));ls.pop_back();
 }
}
int main(int ac,char**av){
 nh=atoi(av[1]);h=atoi(av[2]);rmax=atoi(av[3]);base=5*nh-nh*(nh-1)/2; int j=0;
 for(int k=0;k<2*h;k+=2)mm[k]=k+1,mm[k+1]=k;
 for(int k=2*h;k<nh;k++)mm[k]=nh+k-2*h,mm[nh+k-2*h]=k;
 for(int k=2*nh-2*h;k<12;k+=2)mm[k]=k+1,mm[k+1]=k;
 for(int i=0;i<12;i++)for(int k=i+1;k<12;k++){eidx[i][k]=eidx[k][i]=j; if(k!=mm[i]){all|=(T)1<<j;if(i<nh)hard|=(T)1<<j;}j++;}
 map<int,int> idx;
 for(int i=0;i<nh;i++)for(int k=i+1;k<12;k++)for(int l=k+1;l<12;l++){T t=((T)1<<eidx[i][k])|((T)1<<eidx[k][l])|((T)1<<eidx[i][l]);if((t&all)!=t)continue;int m=(1<<i)|(1<<k)|(1<<l);tr[nt]=m;tri[nt]=t;T u=t&hard;while(u){int j=first(u);u&=u-1;cover[j].push_back(nt);}idx[m]=nt++;}
 vector<int>p(nh),q(12-nh);iota(p.begin(),p.end(),0);iota(q.begin(),q.end(),0);
 do{
  bool good=true;for(int i=0;i<nh;i++)if((mm[i]<nh)!=(mm[p[i]]<nh)||(mm[i]<nh&&mm[p[i]]!=p[mm[i]]))good=false;if(!good)continue;
  do{
   Perm f;for(int i=0;i<nh;i++)f.a[i]=p[i];for(int i=0;i<12-nh;i++)f.a[i+nh]=q[i]+nh;
   bool ok=true;for(int i=0;i<12;i++)if(mm[f.a[i]]!=f.a[mm[i]])ok=false;if(!ok)continue;
   for(int z=0;z<nt;z++){int v=0;for(int i=0;i<12;i++)if(tr[z]>>i&1)v|=1<<f.a[i];f.tr.push_back(idx.at(v));} perms.push_back(f);
  }while(next_permutation(q.begin(),q.end()));
 }while(next_permutation(p.begin(),p.end()));
 rec(hard,all,0);
 printf("# h=%d maxr=%d stabilizer=%lu visits=%lld raw=%lld reps=%lu\n",h,rmax,perms.size(),nodes,nraw,reps.size());map<int,int>stats;for(auto &S:reps)stats[S.size()]++;
 for(auto [k,v]:stats)printf("# ns%d = %d\n",k,v);
 for(auto &S:reps){printf("%lu",S.size());for(int x:S)printf(" %d",x);printf("\n");}
}
