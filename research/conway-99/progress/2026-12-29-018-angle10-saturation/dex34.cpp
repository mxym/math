#include <bits/stdc++.h>
using namespace std;using A=array<int,5>;using U=uint64_t;
int pc(int x){return __builtin_popcount(x);}int pop(U x){return __builtin_popcountll(x);}
int G[16],M[73];
#include "h2bid.hpp"
using Gr=array<U,34>;
void link(Gr& g,int i,int j){g[i]|=1ULL<<j;g[j]|=1ULL<<i;}
bool graphOK(const Gr& g){for(int i=0;i<34;i++)for(int j=0;j<i;j++)if(pop(g[i]&g[j])>2-int(g[i]>>j&1))return 0;return 1;}
#include "a34d.hpp"
int main(int ac,char**av){
 FILE*f=fopen("deckinput_full.txt","r");char a[2000];fgets(a,2000,f);fgets(a,2000,f);int n;fscanf(f,"%d",&n);for(int i=0;i<=6;i++)for(int j=0;j<72;j++)fscanf(f,"%d",&M[j]);
 for(int i=0;i<8;i++)G[i+8]=((int[]){43,86,89,101,149,172,178,202})[i];for(int i=0;i<8;i++)for(int j=8;j<16;j++)G[i]|=(G[j]>>i&1)<<j;
 h2init();initkeys();ifstream fo("hbids-6.dat");int i,t,k,fl;while(fo>>i>>t>>k>>fl)flags[t][k]=fl;
 int req=0;int num=atoi(av[1]);rundeck=num;int nums[9]={num?1:0,2,0,1,2,num?0:1,1,1,2};for(int k=0;k<9;k++)if(nums[k])req|=1<<k|((int)(nums[k]==2)<<(9+k));
 int multi,h,S,T;while(cin>>multi>>h>>S>>T){int masks[20];for(int j=0;j<10*multi;j++)cin>>masks[j];if(multi!=1||h!=(num?0:5))continue;
 req0=req;sa=S;st=T;int pp[10];Gr base={};for(int a=0;a<16;a++)base[a]=G[a];set<int> used;for(int z=0;z<10;z++){int j=8;while(j<72&&(M[j]!=masks[z]||used.count(j)))j++;assert(j<72);used.insert(j);pp[z]=j;id[z]=j;for(int k=masks[z];k;k&=k-1)link(base,16+z,__builtin_ctz(k));}
 vector<int> opts[8];for(int t=0;t<8;t++){for(int k=M[t];k;k&=k-1)link(base,26+t,__builtin_ctz(k));set<int> proj;int ki=0;
 for(auto stars:h2raw[t]){int key=keys[t][ki++];if((flags[t][key]&req)!=req)continue;int pat=0;for(int z=0;z<10;z++)pat|=((stars>>(pp[z]-8))&1)<<z;
 int c=pc(pat&31),d=pc(pat>>5),a=pc(M[t]&T&255),b=pc(M[t]&S&65280);if(a+c==b+d && a+c<=3&&2-a+d<=3)proj.insert(pat);}
 opts[t].assign(proj.begin(),proj.end());}
 int oct[8];iota(oct,oct+8,0);sort(oct,oct+8,[&](int a,int b){return opts[a].size()<opts[b].size();});
 long long m10=0,m34=0,op=0;
 auto stars=[&](auto&&self,int dep,Gr g)->void{if(dep==8){m34++;op+=ext34(g);return;}int t=oct[dep];for(int pat:opts[t]){Gr b=g;for(int k=pat;k;k&=k-1)link(b,26+t,16+__builtin_ctz(k));if(graphOK(b))self(self,dep+1,b);}};
 auto mats=[&](auto&& self,int z,Gr g)->void{if(z==5){m10++;stars(stars,0,g);return;}for(int c=0;c<32;c++)if(pc(c)==3){Gr b=g;bool ok=true;for(int k=0;k<5;k++){if(c>>k&1)link(b,16+z,21+k);int n=pop((b[21+k]>>16)&31);if(n>3||n+4-z<3)ok=false;}if(ok&&graphOK(b))self(self,z+1,b);}};
 cout<<"trace count ";for(auto&v:opts)cout<<v.size()<<" ";cout<<endl;mats(mats,0,base);cout<<"native matrices "<<m10<<" joint 34-boards "<<m34<<" open "<<op<<" ncols "<<ncols<<endl;
 }}
