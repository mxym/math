#include "onecore.hpp"
struct Branch{
 Model *mo;vector<ui> cand[4];int need[18],crossA[6],space[18][18];int wanted[4];ui bm[6];long long count=0;bool dump=false;
 std::function<void(ui*)> emit; void init(Model &a){
  mo=&a;for(int u=0;u<18;u++){need[u]=a.deg[u][19];for(int v=0;v<18;v++)if(u!=v)space[u][v]=2-int(a.a[u]>>v&1)-pc(a.a[u]&a.a[v]);}
  for(int j=0;j<6;j++)crossA[j]=1;
  for(int k=0;k<4;k++)wanted[k]=need[k];
  for(auto [t,m]:a.masks)if(t==19)cand[__builtin_ctz(m&15)].push_back(m);
  for(int k=0;k<4;k++){sort(cand[k].begin(),cand[k].end());cand[k].erase(unique(cand[k].begin(),cand[k].end()),cand[k].end());}
 }
 void rec(int k,int z=0,int pos=0){
  if(k==4){for(int a:need)if(a)return;for(int u:crossA)if(u)return;
   count++;if(emit)emit(bm);if(dump){for(auto m:bm)printf(" %u",m);puts("");}return;
  }
  if(!need[k]){rec(k+1,z,0);return;}
  if(z>=6)return;
  for(int i=pos;i<int(cand[k].size());i++){
   if(int(cand[k].size())-i<need[k])break;
   ui m=cand[k][i];bool ok=true;int own=-1;
   for(ui l=m;l;l&=l-1){int u=__builtin_ctz(l);if(!need[u])ok=false;
     if(u>=12 && (mo->a[u]>>k&1)){own=u-12;if(!crossA[own])ok=false;}
     for(ui w=l&(l-1);w;w&=w-1)if(!space[u][__builtin_ctz(w)])ok=false;
   }
   for(int j=0;j<z;j++)if(pc(bm[j]&m)>2)ok=false;
   if(!ok)continue;assert(own>=0);crossA[own]--;
   for(ui l=m;l;l&=l-1){int u=__builtin_ctz(l);need[u]--;for(ui w=l&(l-1);w;w&=w-1)space[u][__builtin_ctz(w)]--;}
   bm[z]=m;rec(k,z+1,i+1);
   for(ui l=m;l;l&=l-1){int u=__builtin_ctz(l);need[u]++;for(ui w=l&(l-1);w;w&=w-1)space[u][__builtin_ctz(w)]++;}
   crossA[own]++;
  }
 }
};
