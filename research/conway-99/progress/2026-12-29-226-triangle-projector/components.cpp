#include <algorithm>
#include <array>
#include <vector>
#include <map>
#include <set>
#include <numeric>
#include <cstdio>
#include <cassert>
using namespace std;using V=vector<int>;using M=unsigned long long; int pc(M x){return __builtin_popcountll(x);} M bit(int v){return M(1)<<v;}
void matgen(int k,V &a,vector<V>& L){int v=0;while(v<k&&a[v]>=0)v++;if(v==k){L.push_back(a);return;}for(int j=v+1;j<k;j++)if(a[j]<0){a[v]=j;a[j]=v;matgen(k,a,L);a[j]=a[v]=-1;}}
int comp(int k,const V&B,const V&C,const V&pi,int& full){
 M N[39]={};int ns=3+3*k;auto e=[&](int a,int b){N[b]|=bit(a);N[a]|=bit(b);};e(0,1);e(1,2);e(2,0);
 for(int i=0;i<k;i++){int a=3+i,b=3+k+i,c=3+2*k+i;e(0,a);e(1,b);e(2,c);e(a,3+(i^1));e(b,3+k+B[i]);e(c,3+2*k+C[i]);e(a,b);e(a,c);e(b,3+2*k+pi[i]);}
 for(int v=0;v<ns;v++)for(int w=0;w<v;w++)if(pc(N[v]&N[w])>2-int(N[v]>>w&1))return -1;
 M live=8;for(;;){M base=live;for(int i=3;i<ns;i++)if(live>>i&1)live|=N[i]&~7ULL;if(base==live)break;}if(pc(live)!=3*k)return -2;
 int ord[3]={0,1,2},total=0;full=0;
 do{int o=ord[0],p=ord[1],d=ord[2];V a0,b0,c0;
 for(int i=0;i<k;i++){int ai=3+o*k+i;int ai2=__builtin_ctzll(N[ai]&(M((1<<k)-1)<<(3+o*k)));if(ai>ai2)continue;
  for(int v:{ai,ai2}){a0.push_back(v);b0.push_back(__builtin_ctzll(N[v]&(M((1<<k)-1)<<(3+p*k))));c0.push_back(__builtin_ctzll(N[v]&(M((1<<k)-1)<<(3+d*k))));}}
 int dir=0;for(int q=0;q<k;q++){bool good=false;M pos=bit(p)|bit(a0[q]);
 for(int exc=0;exc<k&&!good;exc++)if(q/2!=exc/2)for(int x=0;x<(1<<k)&&!good;x++){
  if(pc(x)>4 || pc(x)<k/2-2 || (x&(3<<(q&~1))) || (x&bit(exc)) || (x&(x>>1)&0x555))continue;
  M nsup=bit(d)|bit(c0[q])|bit(a0[q^1]),bl=0;for(int i=0;i<k;i++)if(x>>i&1)nsup|=bit(a0[i]);else if(i!=exc)bl|=bit(b0[i]);nsup|=bl;
  if(!(N[b0[q]]&bl)||(N[b0[q^1]]&bl))continue;
  bool ok=true;for(int i=3;i<ns;i++)if(pc(N[i]&nsup)>4+4*bool(pos&bit(i))-4*bool(nsup&bit(i))+pc(N[i]&pos)){ok=false;break;}if(ok)good=true;
 }dir+=good;}
 total+=dir;full+=(dir==k);
 }while(next_permutation(ord,ord+3));return total;}
int main(int argc,char**argv){int k=argc<2?6:atoi(argv[1]);V id(k);iota(id.begin(),id.end(),0);V tmp(k,-1);vector<V>L,per;matgen(k,tmp,L);V u=id;do{bool ok=1;for(int i=0;i<k;i++)if(u[i^1]!=(u[i]^1))ok=0;if(ok)per.push_back(u);}while(next_permutation(u.begin(),u.end()));set<pair<V,V>>seen;map<int,long long> hist,fh;int reps=0;long long raw=0;
 for(auto&B:L)for(auto&C:L)if(!seen.count({B,C})){set<pair<V,V>>orb;for(auto&t:per){V tb(k),tc(k);for(int i=0;i<k;i++){tb[t[i]]=t[B[i]];tc[t[i]]=t[C[i]];}orb.insert({tb,tc});}for(auto&v:orb)seen.insert(v);V pi=id;do{int f=0;int c=comp(k,B,C,pi,f);hist[c]+=orb.size();if(c>=0)fh[f]+=orb.size();raw+=orb.size();}while(next_permutation(pi.begin(),pi.end()));reps++;}
 printf("k=%d B/C-reps=%d labeled=%lld by-total\n",k,reps,raw);for(auto [a,b]:hist)printf("%d:%lld ",a,b);puts("\nby-full-anchors");for(auto [a,b]:fh)printf("%d:%lld ",a,b);puts("");}
