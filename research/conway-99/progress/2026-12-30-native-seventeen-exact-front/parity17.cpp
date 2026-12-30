#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <cassert>
using namespace std;using L=unsigned long long;
const int n=17;int pop(int i){return __builtin_popcount(i);}int A[n],row[n];L T[n][n];int piv[n];
int key(){int fix=0;bool used[n]{};for(int s=0;s<55&&fix<n;s++){
 for(int i=fix;i<n;i++){int r=-1,j0=-1;for(int j=0;j<n&&r<0;j++)if(!used[j])for(int k=i;k<n;k++)if(T[k][j]&1){r=k;j0=j;break;}if(r<0)break;
 swap(T[i],T[r]);piv[i]=j0;used[j0]=true;L odd=T[i][j0];for(int k=i+1;k<n;k++){L a=T[k][j0];for(int j=0;j<n;j++)T[k][j]=odd*T[k][j]-a*T[i][j];}fix=i+1;}
 if(fix>=14)break;for(int i=fix;i<n;i++)for(int j=0;j<n;j++){assert(!(T[i][j]&1));T[i][j]>>=1;}
}return fix;}
int price(int mask){int m=pop(mask);if(m%2)return 1;int tot=0;for(int i=0;i<n;i++)if(mask>>i&1)tot+=pop(A[i]&mask);tot/=2;
for(int p=mask;p;p=(p-1)&mask){int h=2*pop(p)-m;if(h<0)continue;int q=mask^p,cross=0;for(int t=q;t;t&=t-1)cross+=pop(A[__builtin_ctz(t)]&p);int f2=7*m+4*h*h-7*tot+14*cross;
 if(f2%4!=2*((11*h)&1)||f2<22*h||(h==0&&f2&&f2<56))return 2;
 if(f2==44&&h==2){bool found=false;for(int i=0;i<n;i++){int z=2*((p>>i&1)-(q>>i&1))-pop(A[i]&p)+pop(A[i]&q);if(z==4)found=true;else if(z!=-2&&z!=0)return 3;}if(!found)return 4;}
}return 0;}
int main(int argc,char**v){L l,m,h,cts[10]{},num=0;while(scanf("%llu%llu%llu",&h,&m,&l)==3){fill(A,A+n,0);for(int i=0;i<n;i++)T[i][i]=22;for(int j=1,k=0;j<n;j++)for(int i=0;i<j;i++,k++){bool e=((k>=128?h:k>=64?m:l)>>(k%64))&1;T[i][j]=T[j][i]=e?-5:4;if(e)A[i]|=1<<j,A[j]|=1<<i;}
 int r=key(),bad=0;if(r!=14){bad=5;}else{int ps=0,free[3];for(int i=0;i<r;i++){row[i]=0;for(int j=0;j<n;j++)if(T[i][j]&1)row[i]|=1<<j;ps|=1<<piv[i];}int f=0;for(int i=0;i<n;i++)if(!(ps>>i&1))free[f++]=i;assert(f==3);
 for(int d=1;d<8&&!bad;d++){int b=0;for(int j=0;j<3;j++)if(d>>j&1)b|=1<<free[j];for(int i=r-1;i>=0;i--)if(pop(row[i]&b)&1)b|=1<<piv[i];bad=price(b);}}
 cts[bad]++;num++;if(!bad||bad==5)printf("%llu %llu %llu\n",h,m,l);}
fprintf(stderr,"parity total %llu, pass odd badcost overlap new undecided ",num);for(int i=0;i<=5;i++)fprintf(stderr,"%llu ",cts[i]);fprintf(stderr,"\n");}
