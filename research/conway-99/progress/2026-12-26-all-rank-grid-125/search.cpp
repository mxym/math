#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;using U=uint64_t;using M=uint32_t;
int b(U x){return __builtin_ctzll(x);}int pc(U x){return __builtin_popcountll(x);} U bit(int i){return U(1)<<i;}
M N[27],B[72]; int T[9],it,ncase; bool aa[72][72];vector<array<int,3>> P;
U col[27],conf[63],opts[9],avail[9];M out[63];int D[9][27],oid[63];vector<U> solutions[9];
long long nodes=0;int target=7;
void generate(int j,U poss,U picked,array<int,27>d){
 ++nodes;

 while(true){
  U good=0,bad=0;int sel=-1,co=1<<28;U pool=0;
  for(int y=0;y<27;y++){
   U w=poss&col[y]; int n=pc(w),v=d[y];
   if(n<v)return;if(v==0)bad|=w;else if(n==v)good|=w;
   else {int s=(v==1)?n:n*(n-1)/2;if(s<co){co=s;sel=y;pool=w;}}
  }
  if(good&bad)return;
  if(!(good|bad)){
   if(sel==-1){if(pc(picked)!=target)abort();solutions[j].push_back(picked);return;}
   int v=d[sel];
   for(U a=pool;a;a&=a-1){
    U aa=a&-a;int i=b(aa);U k=out[i];array<int,27>dd=d;
    while(k){if(--dd[b(k)]<0)break;k&=k-1;}if(k)continue;
    if(v==1)generate(j,poss&~pool&~conf[i],picked|aa,dd);
    else if(v==2)for(U c=(a&(a-1))&~conf[i];c;c&=c-1){
     int ix=b(c);array<int,27>ddd=dd;U l=out[ix];
     while(l){if(--ddd[b(l)]<0)break;l&=l-1;}if(l)continue;
     generate(j,poss&~pool&~conf[i]&~conf[ix],picked|aa|bit(ix),ddd);
    }else abort();
   }
   return;
  }
  poss&=~(good|bad);
  if(good){
   picked|=good;
   for(U a=good;a;a&=a-1){
    int i=b(a);if(conf[i]&good)return;
    poss&=~conf[i];
    for(U k=out[i];k;k&=k-1)if(--d[b(k)]<0)return;
   }
  }
 }
}
bool cover(int mask,U used){
 if(!mask)return true;
 int best=0,sz=1<<30;
 for(int j=0;j<9;j++)if(mask>>j&1){
  int n=0;for(U z:solutions[j])if(!(z&used))if(++n>=sz)break;
  if(n<sz){best=j;sz=n;}
 }
 if(!sz)return false;
 for(U z:solutions[best])if(!(z&used)&&cover(mask^(1<<best),used|z))return true;
 return false;
}
int single(){
 int g[9][9]={},crp[9],anch[27],occ[72]={},l=0;
 for(int i=0;i<9;i++){int q=i/3;crp[i]=q==0?i:P[q==1?it/6:it%6][i%3];occ[T[i]]=1;
  for(U k=B[T[i]];k;k&=k-1)anch[b(k)]=i;
 }
 for(int i=0;i<9;i++)for(int j=0;j<9;j++)g[i][j]=(i!=j)&&(i/3==j/3||crp[i]==crp[j]);
 for(int i=0;i<72;i++)if(!occ[i]){out[l]=B[i];oid[l++]=i;}
 if(l!=63)abort();memset(col,0,sizeof(col)); memset(conf,0,sizeof(conf));memset(avail,0,sizeof(avail));
 for(int x=0;x<63;x++){
  for(U k=out[x];k;k&=k-1)col[b(k)]|=bit(x);
  for(int z=0;z<63;z++)if(z!=x&&pc(out[z]&out[x])>=2)conf[x]|=bit(z);
  for(int u=0;u<9;u++){
   bool ok=aa[oid[x]][T[u]];for(int z=0;z<9&&ok;z++)if(pc(out[x]&B[T[z]])+g[u][z]>2-(u==z))ok=false;
   if(ok)avail[u]|=bit(x);
  }
 }
 U total=0;for(int u=0;u<9;u++)total|=avail[u];if(pc(total)!=63)return 0;
 for(int u=0;u<9;u++){solutions[u].clear();int n=0;
  for(int y=0;y<27;y++){D[u][y]=2-((B[T[u]]>>y)&1)-pc(N[y]&B[T[u]])-g[u][anch[y]];if(D[u][y]<0)return 0;n+=D[u][y];}
  if(n!=21)abort();
 }
 for(int u=0;u<9;u++){
  array<int,27>d;copy(D[u],D[u]+27,d.begin()); generate(u,avail[u],0,d);
  
  if(solutions[u].empty())return 0;
 }
 
 if(cover(511,0))return 2;
 return 1;
}
vector<int> group[9];long long counts[4],trans;
void scan(int j,M used){
 if(j<9){
  for(int x:group[j]){
   M v=B[x];if(v&used)continue;
   bool yes=true;for(int k=j-j%3;k<j;k++)if(!aa[T[k]][x])yes=false;
   if(yes){T[j]=x;scan(j+1,used|v);}
  }return;
 }
 if(pc(used)!=27)abort();trans++;
 for(it=0;it<36;it++){
  bool ok=true;int c[9];for(int i=0;i<9;i++)c[i]=i<3?i:P[i<6?it/6:it%6][i%3];
  for(int i=0;i<9&&ok;i++)for(int k=i+1;k<9;k++)if(c[i]==c[k]&&!aa[T[i]][T[k]]){ok=false;break;}
  if(!ok)continue;
  int s=single();counts[s]++;
  if(s>=2){for(int i=0;i<9;i++)cout<<T[i]<<' ';cout<<it<<" ROWOK "<<s<<'\n';}
 }
}
int kt,kr,layer,rows[6],rm[6],outside8[48];M S;
int checkgrid(){
 int g[6][6]={},occ[72]={},l=0;
 for(int i=0;i<6;i++){occ[T[i]]=1;
  for(int j=0;j<6;j++)g[i][j]=(i!=j)&&(i/3==j/3||rm[i]==rm[j]);
 }
 for(int i=0;i<6;i++)for(int j=0;j<i;j++)if(g[i][j]&&!aa[T[i]][T[j]])return 0;
 for(int i=0;i<72;i++)if(!(B[i]&S)){out[l]=B[i];oid[l++]=i;}
 if(l!=48)abort();memset(col,0,sizeof(col));memset(conf,0,sizeof(conf));memset(avail,0,sizeof(avail));
 for(int x=0;x<48;x++){
  for(U k=out[x];k;k&=k-1)col[b(k)]|=bit(x);
  for(int z=0;z<48;z++)if(z!=x&&pc(out[z]&out[x])>=2)conf[x]|=bit(z);
  for(int u=0;u<6;u++){
   bool ok=aa[oid[x]][T[u]];for(int z=0;z<6&&ok;z++)if(pc(out[x]&B[T[z]])+g[u][z]>2-(u==z))ok=false;
   if(ok)avail[u]|=bit(x);
  }
 }
 U total=0;for(int u=0;u<6;u++)total|=avail[u];if(pc(total)!=48)return 0;
 for(int u=0;u<6;u++){solutions[u].clear();int n=0;
  for(int y=0;y<27;y++){
   int c=0;for(int z=0;z<6;z++)if(g[u][z]&&((B[T[z]]>>y)&1))c++;
   D[u][y]=2-((B[T[u]]>>y)&1)-pc(N[y]&B[T[u]])-c;if(D[u][y]<0)return 0;n+=D[u][y];}
  if(n!=24)abort();
 }
 for(int u=0;u<6;u++){
  array<int,27>d;copy(D[u],D[u]+27,d.begin());generate(u,avail[u],0,d);
  if(solutions[u].empty())return 0;
 }
 if(cover(63,0))return 2;return 1;
}
void generate_rows(int j,M used,M otherused){
 if(j<6){
  for(int x:group[rows[j]]){
   M v=B[x];if(!(v&S))continue;
   if((j%3!=0)&&(v&used))continue;
   M next=j%3==0?v:used|v;
   T[j]=x;rm[j]=b(v&S)%3;
   if(j==5&& ((next&(~S))&(otherused&(~S))))continue;
   generate_rows(j+1,next,j==2?next:otherused);
  }
  return;
 }
 trans++;int s=checkgrid();counts[s]++;
 if(s>=2){cout<<"GRID "<<layer<<" "<<kr;for(int i=0;i<6;i++)cout<<" "<<T[i];cout<<" ROWOK "<<s<<'\n';}
}
void scan_shared(){
 for(layer=1;layer<3;layer++)for(kr=0;kr<3;kr++){
  S=M(7)<<(9*layer+3*kr);
  int j=0;for(int q=0;q<9;q++)if(q/3!=kr)rows[j++]=q;
  generate_rows(0,0,0);
 }
}

int main(int ac,char**av){
 array<int,3>v={0,1,2};do{P.push_back(v);}while(next_permutation(v.begin(),v.end()));
 ifstream in(av[1]);int id;while(in>>id){
 for(auto&x:N)in>>x;
 for(auto&g:group)g.clear();
 for(int i=0;i<72;i++){int p,q,r;in>>p>>q>>r;B[i]=M(1)<<p|M(1)<<q|M(1)<<r;group[p].push_back(i);}
 for(int x=0;x<72;x++)for(int z=0;z<72;z++){
 bool ok=pc(B[x]&B[z])<=1;
 for(U k=B[z];k&&ok;k&=k-1){int y=b(k);if(pc(N[y]&B[x])+((B[x]>>y)&1)>=2)ok=false;}
 for(U k=B[x];k&&ok;k&=k-1){int y=b(k);if(pc(N[y]&B[z])+((B[z]>>y)&1)>=2)ok=false;}
 aa[x][z]=ok;
 }
 fill(counts,counts+4,0);nodes=0;trans=0;cout<<"BEGIN "<<id<<'\n';if(string(av[2])=="shared"){target=8;scan_shared();}else{target=7;scan(0,0);}cout<<"DONE "<<id<<" "<<trans<<" ";for(auto k:counts)cout<<k<<' ';cout<<" nodes "<<nodes<<endl;
 }
}
