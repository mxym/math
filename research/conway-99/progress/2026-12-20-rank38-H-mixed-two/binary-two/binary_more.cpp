#define main price_old
#include "price12.cpp"
#undef main
#include <cstdint>
int main(int ac,char**av){
 int lo=atoi(av[1]),hi=atoi(av[2]),lim=atoi(av[3]);FILE*f=fopen("pair-11.txt","r");assert(f);input(f);fclose(f);
 f=fopen("binary-planes.txt","r");assert(f);unsigned long long th[7];for(auto&v:th)assert(fscanf(f,"%llu",&v)==1);int ix,d;
 vector<vector<int>>maps;while(fscanf(f,"%d%d",&ix,&d)==2){assert(ix==int(maps.size()));vector<int>g(d);for(int&i:g)assert(fscanf(f,"%d",&i)==1);maps.push_back(g);}fclose(f);
 f=fopen("pair-11h1.orbits","r");assert(f);int n,a,b,code=0;
 bool active[209][90]={};if(ac>4){FILE*t=fopen(av[4],"r");assert(t);int i,w,h,nn,aa,bb,nc,cost;while(fscanf(t,"%d%d%d%d%d%d%d%d",&i,&w,&h,&nn,&aa,&bb,&nc,&cost)==8)if(!cost)active[i][w]=true;fclose(t);}
 while(fscanf(f," rep %d %d %d",&n,&a,&b)==3){init(n,a,b);auto save=C;vector<int>label;for(auto&c:C){unsigned long long m=1;for(int x:L.tr[c.i])m|=1ULL<<(1+x);for(int x:R.tr[c.j])m|=1ULL<<(19+x);int y=0;for(int i=0;i<7;i++)y|=(__builtin_popcountll(th[i]&m)%2)<<i;label.push_back(y);}
 for(int ix=0;ix<int(maps.size());ix++)if((ac<=4||active[code][ix])&&int(maps[ix].size())>=lo&&int(maps[ix].size())<=hi){
  bool yes[128];for(int j=0;j<128;j++){yes[j]=true;for(int p:maps[ix])if(__builtin_parity(p&j))yes[j]=false;}
  C.clear();for(int j=0;j<int(save.size());j++)if(yes[label[j]])C.push_back(save[j]);int t=solve(lim,false);printf("%d %d %d %d %d %d %zu %d\n",code,ix,int(maps[ix].size()),n,a,b,C.size(),t);
 }fflush(stdout);code++;}
}
