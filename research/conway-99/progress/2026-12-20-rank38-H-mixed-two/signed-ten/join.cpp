#include <cstdio>
#include <cassert>
#include <array>
#include <vector>
#include <algorithm>
#include <string>
#include <unordered_map>
using namespace std;using U=unsigned long long;
struct Fac{array<unsigned short,5> P;int ep,wp;};
struct Node{vector<Fac>s[2];};unordered_map<U,Node>tab;
U m[10000];int ff[39],dd[36],A[39][39],et[36][36],rows,root;
string path(int s,int t){return "sign5-"+to_string(s)+"-"+to_string(t)+".tsv";}
int choose2(int j){return j*(j-1)/2;}
#include "fivejoint.inc"
#include <cstring>
#include "fivefallback.inc"
unsigned long long local6Tests=0,feasible6=0, local10Tests=0,rescued=0;
void local6_audit(const Pinfo& a,int raw,const Poss&z){
 if(local6Tests>=131072)return;
 int ids[10]{},ed[10][10]{};
 for(int i=0;i<5;i++){ids[i]=a.id[i];for(int j=0;j<5;j++)ed[i][j]=a.pe[i][j];}ids[5]=raw;
 for(unsigned l=0;l<32;l++){
 int k=0,t=0;for(int i=0;i<5;i++){int v=l>>i&1;ed[5][i]=ed[i][5]=v;k+=a.u[i]*v;t+=z.alpha[i]*v;}
 bool direct=kernel10(6,ids,ed);assert(( (k%7==z.pu)&&((z.q+2*t)%7==0))==direct);feasible6+=direct;local6Tests++;
 if(!direct||!geom10(6,ids,ed))continue;int g=__builtin_popcount(l)-oppbase[raw];if(g<0||g>3)continue;
 assert(std::find(z.ok[g],z.ok[g]+z.n[g],(int)l)!=z.ok[g]+z.n[g]);
 }}

int main(int ac,char**av){int cid=atoi(av[1]);string f0="sign5-field-"+to_string(cid)+".txt";FILE*f=fopen(f0.c_str(),"r");assert(f);
 for(int&z:ff)assert(fscanf(f,"%d",&z)==1);for(auto&r:A)for(int&z:r)assert(fscanf(f,"%d",&z)==1);fclose(f);
 f=fopen(("sign5-"+to_string(cid)+".txt").c_str(),"r");assert(f);for(int&v:dd)assert(fscanf(f,"%d",&v)==1);for(auto&r:et)for(int&v:r)assert(fscanf(f,"%d",&v)==1);int n,idx;U w;for(int si=0;si<2;si++){assert(fscanf(f,"%d",&n)==1);for(int i=0;i<n;i++){assert(fscanf(f,"%d%llu",&idx,&w)==2);m[idx]=w;sf[idx]=1-2*si;}}fclose(f);input5(cid);
 for(int p=0;p<36;p++)for(int j=0;j<36;j++)if(A[p+3][j+3])adjoldm[p]|=1ULL<<j;
 for(int i=0;i<10000;i++)if(m[i]){int ol=0;for(int p=0;p<36;p++){int k=((m[i]>>p)&1)+__builtin_popcountll(m[i]&adjoldm[p]);if(k==2)blockedOld[i]|=1ULL<<p;if(k)positiveOld[i]|=1ULL<<p;if(m[i]>>p&1)ol+=ff[p+3];}oppbase[i]=sf[i]*(2+4*sf[i]+ol);}
 for(int si=0;si<2;si++){int sg=1-2*si;int oldd[39]={},eold=0;for(int i=0;i<39;i++)for(int j=0;j<39;j++)if(ff[j]==sg&&A[i][j]){oldd[i]++;if(ff[i]==sg&&i<j)eold++;}
 int source=0,kept=0;FILE*in=fopen(path(cid,sg).c_str(),"r");assert(in);int h[5];
 while(fscanf(in,"%d%d%d%d%d",h,h+1,h+2,h+3,h+4)==5){source++;int d[39]={},same[5]={},ep=eold,wp=0;for(int i=0;i<5;i++){for(U z=m[h[i]];z;z&=z-1){int x=3+__builtin_ctzll(z);d[x]++;same[i]+=ff[x]==sg;}ep+=same[i];wp+=choose2(same[i]);}
 for(int i=0;i<39;i++)if(ff[i]==sg || (sg==1&&!ff[i]))wp+=choose2(oldd[i]+d[i]);
 int elo=max(1,ep-5*si);if(elo>3||wp>17-5*elo)continue;
 U key=0;int cnt=0;for(int i=0;i<36;i++){int u=d[i+3]-max(0,sg*dd[i]);assert(u>=0);while(u--){key|=U(i)<<(6*cnt++);}}assert(cnt==7);
 Fseen xx=calc5(si,h,ep,wp,same);for(int e=0;e<3;e++)surviveF[si][e]+=(xx.wu[e]!=99);if(xx.wu[0]==99&&xx.wu[1]==99&&xx.wu[2]==99)continue;
 for(auto y:now5)if(y.e==atoi(av[2]))bp[key].g[si][y.e].push_back(y);kept++;}
 fclose(in);printf("sign %d source %d kept %d\n",sg,source,kept);fflush(stdout);}
 int e=atoi(av[2]),active=0;U tests=0,leftN=0,hard=0,full=0,ng=0,skipped=0;static Poss im[10000];int limit=ac>3?atoi(av[3]):-1;for(auto&[key,pp]:bp){auto&left=pp.g[0][e],&right=pp.g[1][e];if(left.empty()||right.empty())continue;if(limit>=0&&active>=limit)break;active++;int covered[10000]={};vector<int>words;for(auto&b:right)for(int j:b.id)if(!covered[j]++){words.push_back(j);}
 for(auto&a:left){Pinfo u=prep(a);if(u.b.n<4){for(auto&b:right)if(a.w+b.w+5*e<=17){skipped++;if(fallback10(a,b))full++;}continue;}for(int i:words){possibilities(u,i,im[i]);local6_audit(u,i,im[i]);}
 for(auto&b:right){if(a.w+b.w+5*e>17)continue;tests++;int ok=testpair(u,b,im);if(ok){leftN++;local10Tests++;bool f=fallback10(a,b);assert(!f||ok==2);rescued+=f;}if(ok==2){full++;if(full<=5)fprintf(stderr,"passed %d %d %llu mask %d %d\n",cid,e,key,a.edges,b.edges);}}
 }if(active%100==0){printf("progress %d %llu %llu %llu %llu\n",active,tests,leftN,full,skipped);fflush(stdout);}}
 printf("independent checks: %llu direct six-point forms, %llu passing; %llu direct ten-point near-leaves, %llu possible\n",local6Tests,feasible6,local10Tests,rescued);
 printf("final %d %d keys %d tested %llu local %llu survives %llu rank<4 %llu\n",cid,e,active,tests,leftN,full,skipped);}
