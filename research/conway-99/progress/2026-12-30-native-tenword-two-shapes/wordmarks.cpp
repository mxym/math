#include <cstdio>
#include <cassert>
#include <vector>
#include <cstdlib>
#include <cmath>
#include <algorithm>
using namespace std;using L=unsigned long long;
int main(int ac,char**av){assert(ac==2);int n=atoi(av[1]);assert(n==9||n==10);L g;while(scanf("%llu",&g)==1){int m=__builtin_popcountll(g),S=1<<n;vector<char>ok(S);for(int b=0;b<S;b++)ok[b]=__builtin_parity(b)==0;
 for(int u=0;u<S;u++){int h=2*__builtin_popcount(u)-n;if(h<0)continue;int z=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)z+=(g>>(j*(j-1)/2+i)&1)*((u>>i^u>>j)&1);
 int q2=7*n+4*h*h-7*m+14*z;assert(q2%2==0);int q=q2/2;
 for(int b=0;b<S;b++)if(ok[b]){int v=__builtin_popcount(b&u)-__builtin_popcount(b)/2;
 for(int t=-3;t<=3;t++){int c=h-t,k=q+t*t*23+2*t*(7*v-2*h),y=v+3*t;int low=y*y+abs(11*c-y);
 if(k<low||(!c&&k>0&&k<28)||(abs(c)==1&&k<21)){ok[b]=0;break;}
 }}}
 printf("%llu",g);for(int b=0;b<S;b++)if(ok[b])printf(" %d",b);puts("");}}
