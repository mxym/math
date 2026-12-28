#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U m){return __builtin_popcountll(m);}const int hx[10]={3,12,5,5,10,10,9,9,6,6};struct Board{
 U a[36],conf[36]={};int space[36][36]={},dO[36],dx[36][4],pos[4][4],poolN=0;vector<U>pro[4][4];vector<array<U,4>>group[4];long long joins=0;
 bool base(){for(int i=0;i<36;i++){int di=0;for(int x=0;x<4;x++){
   dx[i][x]=2+12*(i==x)-int(a[i]>>x&1)-pc(a[i]&a[x]);if(dx[i][x]<0||dx[i][x]>4)return false;di+=dx[i][x];
  }dO[i]=14-pc(a[i])-di;if(dO[i]<0)return false;
  int six=pc((a[i]>>14)&63);if(di!=(i>=14&&i<20?0:4-six))return false;
  for(int j=0;j<36;j++)if(i!=j){int r=2-int(a[i]>>j&1)-pc(a[i]&a[j]);if(r<0)return false;space[i][j]=r;if(!r)conf[i]|=1ull<<j;}
  for(int f=0;f<2;f++){U ps=15|(7ull<<(14+3*f)),ns=(1023ull<<4)|(255ull<<(20+8*f));int y=int(ps>>i&1)-int(ns>>i&1);if(pc(a[i]&ps)-pc(a[i]&ns)!=-4*y-2)return false;}
 }return true;}
 bool cand(int x,U m){
  for(int i=0;i<36;i++){int q=2-int(m>>i&1)-pc(m&a[i]);if(q<0||q>dO[i])return false;if(m>>i&1){if(!dx[i][x]||(conf[i]&m))return false;}}
  return true;
 }
 bool make(int x){int k=0;for(int h=2;h<10;h++)if(hx[h]>>x&1){pos[x][k]=h;
  U availH=0;int aa=0,bb=0;for(int j=0;j<10;j++)if(!(hx[j]>>x&1)&&dx[4+j][x])availH|=1u<<j;
  for(int i=0;i<8;i++){if(dx[20+i][x])aa|=1<<i;if(dx[28+i][x])bb|=1<<i;}
  for(U hh=availH;;hh=(hh-1)&availH){int ct=pc(hh)+1;if(ct<=3){
    U b=(1ull<<x)|((hh|1ull<<h)<<4);int left=3-ct;
    for(int u=aa;;u=(u-1)&aa){if(pc(u)==left)for(int v=bb;;v=(v-1)&bb){if(pc(v)==left){
      U m=b|(U(u)<<20)|(U(v)<<28);if(cand(x,m))pro[x][k].push_back(m);
    }if(!v)break;}if(!u)break;}
   }if(!hh)break;}
  if(pro[x][k].empty())return false;poolN+=pro[x][k].size();k++;
 }return true;}
 void quart(int x){array<int,4>ord={0,1,2,3};sort(ord.begin(),ord.end(),[&](int i,int j){return pro[x][i].size()<pro[x][j].size();});
  int need[36];for(int i=0;i<36;i++)need[i]=dx[i][x];array<U,4>m;
  function<void(int)>rec=[&](int q){if(q==4){group[x].push_back(m);return;}U must=0,forbid=0;for(int i=0;i<36;i++){if(need[i]>4-q)return;if(need[i]==4-q)must|=1ull<<i;if(!need[i])forbid|=1ull<<i;}
   int j=ord[q];for(U mm:pro[x][j]){
    if((must&mm)!=must||(forbid&mm))continue;bool ok=true;for(int h=0;h<q;h++)if(pc(mm&m[ord[h]])>2)ok=false;
    for(U w=mm;w&&ok;w&=w-1){int i=__builtin_ctzll(w);for(U v=w&(w-1);v;v&=v-1)if(!space[i][__builtin_ctzll(v)]){ok=false;break;}}
    if(!ok)continue;m[j]=mm;
    for(U w=mm;w;w&=w-1){int i=__builtin_ctzll(w);need[i]--;for(U v=w&(w-1);v;v&=v-1)space[i][__builtin_ctzll(v)]--;}
    rec(q+1);
    for(U w=mm;w;w&=w-1){int i=__builtin_ctzll(w);need[i]++;for(U v=w&(w-1);v;v&=v-1)space[i][__builtin_ctzll(v)]++;}
   }
  };rec(0);
 }

 array<U,16>slots;long long raw52=0,code52=0;int index;
 void comb(array<int,4>&order,int lv){
  if(lv==4){raw52++;
   // only O remains; commoner residual bounded by both O-degrees.
   for(int i=0;i<36;i++)for(int j=i+1;j<36;j++)if(space[i][j]>min(dO[i],dO[j]))return;
   code52++;printf("B %d %lld",index,code52);for(U u:slots)printf(" %llx",(unsigned long long)u);putchar(10);return;
  }
  int x=order[lv];for(auto &q:group[x]){
   bool ok=true;for(U u:q)for(int h=0;h<lv;h++)for(int i=0;i<4;i++)if(pc(u&slots[4*order[h]+i])>2)ok=false;
   if(!ok)continue;int done=0;
   for(U m:q){for(U w=m;w;w&=w-1){int i=__builtin_ctzll(w);for(U zz=w&(w-1);zz;zz&=zz-1)if(--space[i][__builtin_ctzll(zz)]<0)ok=false;}done++;if(!ok)break;}
   if(ok){for(int j=0;j<4;j++)slots[4*x+j]=q[j];comb(order,lv+1);}
   for(int j=0;j<done;j++)for(U w=q[j];w;w&=w-1){int i=__builtin_ctzll(w);for(U zz=w&(w-1);zz;zz&=zz-1)space[i][__builtin_ctzll(zz)]++;}
  }
 }
 string run(){if(!base())return "base";for(int x=0;x<4;x++)if(!make(x))return "empty";
  for(int x=0;x<4;x++){quart(x);if(group[x].empty())return "quart";}
  array<int,4>order={0,1,2,3};sort(order.begin(),order.end(),[&](int i,int j){return group[i].size()<group[j].size();});comb(order,0);return code52?"live":"join";
 }
};
int main(){int ix=0;for(;;){Board b;int n=0;for(U &u:b.a){unsigned long long w;if(scanf("%llx",&w)!=1)break;u=w;n++;}if(!n)break;assert(n==36);b.index=ix;auto st=b.run();printf("C %d %s %d",ix++,st.c_str(),b.poolN);if(st=="live")for(auto& g:b.group)printf(" %zu",g.size());puts("");fflush(stdout);}}
