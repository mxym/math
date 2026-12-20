#define main links_program_main
#include "links.cpp"
#undef main
#include <random>
#include <iostream>
// Ten planted rows = 5 horizontal and 5 vertical lines on the 5x5 grid.
// Hence each used margin demands two rows, and every horizontal/vertical pair intersects once.
// Four same-orientation disjoint pairs are the true matched pairs, with two marked caps.
int main(){
 std::mt19937 rng(194569); unsigned long long tested=0,total=0;
 for(int trial=0;trial<60;trial++){
  const int nn=14;N=nn;nw=1;B=35;nodes=solved=rankH=depN=geo=0;bound=6000000;
  std::fill(need,need+36,0);for(int i=0;i<36;i++)sites[i]={};
  array<int,25> labels; iota(labels.begin(),labels.end(),0);shuffle(labels.begin(),labels.end(),rng);
  array<int,nn> order; iota(order.begin(),order.end(),0);shuffle(order.begin(),order.end(),rng);
  array<Mask,nn> mask{};int tp[nn],Y[nn][4],t[nn],mate[nn];fill(mate,mate+nn,-1);
  for(int q=0;q<5;q++)for(int r=0;r<5;r++){mask[q]|=1ULL<<labels[5*q+r];mask[5+r]|=1ULL<<labels[5*q+r];}
  for(int a=10;a<nn;a++)while(pop(mask[a])<5)mask[a]|=1ULL<<labels[rng()%25];
  for(int q:{0,2,5,7}){mate[q]=q+1;mate[q+1]=q;} Rows all;
  for(int i=0;i<nn;i++){
   int j=order[i];tp[i]=j;m[i]=mask[j];conf[i]={};sig[i]=(j!=4&&j!=9);
   if(j<10){for(Mask z=m[i];z;z&=z-1)need[__builtin_ctzll(z)]++;}
   for(Mask z=m[i];z;z&=z-1)sites[__builtin_ctzll(z)].a[0]|=1ULL<<i;
   for(int g=0;g<4;g++){h[i][g]=(trial%2?rng()%7:0);Y[i][g]=rng()%7;}
   t[i]=1+rng()%6;all.a[0]|=1ULL<<i;
  }
  for(int i=0;i<nn;i++)for(int j=0;j<nn;j++){
   if(pop(m[i]&m[j])>=2)conf[i].a[0]|=1ULL<<j;
   int x=(mate[tp[i]]==tp[j])+t[i]*t[j];for(int g=0;g<4;g++)x+=h[i][g]*Y[j][g]+h[j][g]*Y[i][g];
   R[i][j]=x%7;
  }
  if(trial%3==0){for(int i=0;i<nn;i++){std::fill(h[i],h[i]+4,0);for(int j=0;j<nn;j++)R[i][j]=(i==j?0:2);}}
  dfs(0,all);assert(nodes<bound && (solved!=0)==(trial%3!=0));tested++;total+=nodes;
 }
 std::cout<<"planted full-link tests "<<tested<<" positive 40 impossible 20 visited "<<total<<'\n';
}
