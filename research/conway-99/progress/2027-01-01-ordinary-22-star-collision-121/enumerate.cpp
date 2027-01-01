#include <cstdio>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
struct Tip{int c,b,g,a,h;};vector<Tip> bank[2];Tip q[12];
int tot=0,rem=0;int pop[13][13]={};
int C2(int x){return x*(x-1)/2;}int L(int x){return C2(x)-max(0,x-6);}
void rec(int pos,int first,int a,int b,int c,int w,int g){int left=12-pos;
 if(a>88||b>44||c+4*left>70||w>10||g>8)return;
 if(!left){if(a!=88||b!=44||c!=70||w!=10||g!=8)return;
  int lo=0,hi=0,md=0,mx=0;for(auto t:q){
   if(t.c==4){assert(t.a==6&&t.b==6);lo++;}else if(t.c>=7)hi++;else{md+=t.a-t.b;mx=max(mx,t.a-t.b);}}
  if(lo&&hi<4)return;tot++;
  int free=22-6*lo+C2(lo);if(free<0||mx>free||md>2*free)return;
  rem++;pop[lo][hi]++;return;}
 auto&v=bank[pos>=2];for(int k=first;k<(int)v.size();k++){auto t=v[k];q[pos]=t;
  rec(pos+1,pos==1?0:k,a+t.a,b+t.b,c+t.c,w+t.h,g+t.g);}}
int main(){for(int e=0;e<2;e++)for(int c=2;c<=11-e;c++)for(int b=0;b+c<=11-e;b++){
 int g=11-e-c-b;if(g>4)continue;
 for(int h=0;h<=min(5,c);h++){int u=3*c+h+b;if(u%3)continue;int a=u/3;
  if(a<b||3*a>L(c+b)||3*a-2*b>L(c))continue;
  if((c-h)*max(0,7-c)+h*max(0,9-c)>2*b)continue;
  if((h&&9-c>4)||(c>h&&7-c>3))continue;
  assert(c>=4);bank[e].push_back({c,b,g,a,h});}}
 printf("tip types %lu+%lu\n",bank[0].size(),bank[1].size());
 rec(0,0,0,0,0,0,0);printf("after degree-four-neighbour filter %d; after block-spine filter %d\n",tot,rem);
 for(int i=0;i<13;i++)for(int j=0;j<13;j++)if(pop[i][j])printf("%d low, %d high: %d\n",i,j,pop[i][j]);
 assert(tot==470&&rem==117&&pop[5][7]==5&&pop[6][6]==68&&pop[7][5]==44);}
