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
string path(int s,int t){return "sp10-"+to_string(s)+"-"+to_string(t)+".tsv";}
int choose2(int j){return j*(j-1)/2;}
#include "gen5.inc"
#include <cstring>
#include "fivefallback.inc"
int main(int ac,char**av){int cid=atoi(av[1]);string f0="sp10-field-"+to_string(cid)+".txt";FILE*f=fopen(f0.c_str(),"r");assert(f);
 for(int&z:ff)assert(fscanf(f,"%d",&z)==1);for(auto&r:A)for(int&z:r)assert(fscanf(f,"%d",&z)==1);fclose(f);
 f=fopen(("sp10-"+to_string(cid)+".txt").c_str(),"r");assert(f);for(int&v:dd)assert(fscanf(f,"%d",&v)==1);for(auto&r:et)for(int&v:r)assert(fscanf(f,"%d",&v)==1);int n,idx;U w;for(int si=0;si<2;si++){assert(fscanf(f,"%d",&n)==1);for(int i=0;i<n;i++){assert(fscanf(f,"%d%llu",&idx,&w)==2);m[idx]=w;sf[idx]=1-2*si;}}fclose(f);input5(cid);
 for(int p=0;p<36;p++)for(int j=0;j<36;j++)if(A[p+3][j+3])adjoldm[p]|=1ULL<<j;
 for(int i=0;i<10000;i++)if(m[i]){int ol=0;for(int p=0;p<36;p++){int k=((m[i]>>p)&1)+__builtin_popcountll(m[i]&adjoldm[p]);if(k==2)blockedOld[i]|=1ULL<<p;if(k)positiveOld[i]|=1ULL<<p;if(m[i]>>p&1)ol+=ff[p+3];}oppbase[i]=sf[i]*(2+4*sf[i]+ol);}
 std::unordered_map<U,int> mo;int targ=ac>=3?atoi(av[2]):-1;
 for(int si=0;si<2;si++){int sg=1-2*si,ts[5];long long num=0,frames=0;FILE*in=fopen(path(cid,sg).c_str(),"r");assert(in);
 while(fscanf(in,"%d%d%d%d%d",ts,ts+1,ts+2,ts+3,ts+4)==5){int d[36]={},wp=0,mixt=0;U key=0;int k=0;for(int i:ts)for(U z=m[i];z;z&=z-1)d[__builtin_ctzll(z)]++;
 for(int i=0;i<36;i++){int off=d[i]-std::max(0,sg*dd[i]);assert(off>=0);mixt+=d[i]*(off+std::max(0,-sg*dd[i]));for(int j=0;j<off;j++)key|=U(i)<<(6*k++);wp+=choose2(d[i]);}
 assert(k==(cid==189?5:7));mo[key]=mixt;int dummy[5]{};calc5(si,ts,0,wp,dummy);
 for(auto&x:now5)if(targ<0||x.L==targ){bp[key].g[si].push_back(x);frames++;}num++;}
 printf("side cid %d si %d rows %lld frames %lld\n",cid,si,num,frames);fflush(stdout);fclose(in);}
 static Poss im[10000];U pass=0,lo=0,full=0,rlo=0;int keys=0;
 for(auto&[k,p]:bp){auto&left=p.g[0],&right=p.g[1];if(left.empty()||right.empty())continue;int x=mo[k];int seen[10000]={};std::vector<int>w;for(auto&v:right)for(auto a:v.id)if(!seen[a]++)w.push_back(a);keys++;
 for(auto&a:left){Pinfo p=prep(a);if(p.b.n==4)for(int y:w)possibilities(p,y,im[y]);
 for(auto&b:right){if(a.L!=b.L||a.a2+b.b2>20||b.a2+a.b2>20||x+a.L+a.ab+b.ab>50)continue;
 if(p.b.n<4){rlo++;if(fallback10(a,b))full++;continue;}pass++;int t=testpair(p,b,im);if(t){lo++;if(t==2){full++;if(full<4)fprintf(stderr,"pass cid=%d L=%d key=%llu\n",cid,a.L,k);}}}
 }if(keys%1000==0){printf("progress %d %llu %llu %llu %llu\n",keys,pass,lo,full,rlo);fflush(stdout);}}
 printf("done %d L %d keys %d fullrank %llu local %llu survives %llu lowrank %llu\n",cid,targ,keys,pass,lo,full,rlo);}
