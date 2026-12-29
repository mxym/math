#include <cstdint>
#include <cstdio>
#include <cassert>
#include <algorithm>
using namespace std;using U=uint64_t;const U ones=0x11111111111111ULL,high=8*ones;
U add(U x,U y){U z=x+y,w=((z+ones)&high)>>3;return z-7*w;}U field(U x,int d){U a=0;while(d-->0)a=add(a,x);return a;}
int rank7(U*a0){U a[14];copy(a0,a0+14,a);int rr=0;for(int j=0;j<14;j++){int i=rr;while(i<14&&!(a[i]>>(4*j)&7))i++;if(i==14)continue;swap(a[i],a[rr]);U mult[7]={};int q=int(a[rr]>>(4*j)&7);for(int b=1;b<=6;b++)mult[b*q%7]=add(mult[(b-1)*q%7],a[rr]);rr++;for(int k=rr;k<14;k++){int c=a[k]>>(4*j)&7;if(c)a[k]=add(a[k],mult[7-c]);}}return rr;}
int H[14],m[14],index13=-1;U a[14];long long hist[15],least=20;
void walk(int left){if(!left){int r=rank7(a);hist[r]++;if(r<least){least=r;fprintf(stderr,"min %d at H=%d\n",r,index13);}if(r<=10){printf("%d",index13);for(int x:m)printf(" %d",x);puts("");}return;}int i=__builtin_ctz(left);left^=1<<i;for(int w=left&~H[i];w;w&=w-1){int j=__builtin_ctz(w);m[i]=j;m[j]=i;a[i]|=4ULL<<(4*j);a[j]|=4ULL<<(4*i);walk(left^(1<<j));a[i]^=4ULL<<(4*j);a[j]^=4ULL<<(4*i);}}
int main(){while(scanf("%d",H)==1){for(int i=1;i<14;i++)assert(scanf("%d",H+i)==1);index13++;for(int i=0;i<14;i++){int mask=0;for(int j=0;j<14;j++)if(H[i]>>(13-j)&1)mask|=1<<j;H[i]=mask;a[i]=6ULL<<(4*i);for(int j=0;j<14;j++)if(mask>>j&1)a[i]|=6ULL<<(4*j);}walk(16383);}for(int i=0;i<=14;i++)if(hist[i])fprintf(stderr,"r%d %lld\n",i,hist[i]);}
