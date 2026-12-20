#include<cstdio>
#include<climits>
#include<vector>
#include<algorithm>
#include<map>
using namespace std;
const int Q=43,P3=Q*Q*Q,P2=Q*Q,N=Q*Q*Q*Q,INF=999999;
int phi(int d){return d>2?d-2*(d%2):-(d==1);}
struct A{int b,z,h,p,c,code;};
int main(int argc,char**argv){
 int w=argc>1?atoi(argv[1]):0,alpha=57,use=1;vector<A>a;for(int b=0;b<=6;b++)for(int z=0;b+z<=6;z++)for(int h=0;b+z+h<=6;h++)for(int p=0;b+z+h+p<=6;p++){
 int base=2*z+h;if(b+base==1&&p==0)continue;int lo=INF;
 for(int i=0;i<=b;i++)for(int j=0;j<=p;j++){
 int U[]={base+i+2*j,base+b-i+2*(p-j)},v[]={b-i,i},t[]={h+i,h+b-i};
 int F=0,free=0;int c=b==2&&(i==0||i==2),n=(i==2&&b-i>0)+(b-i==2&&i>0);
 for(int k=0;k<2;k++){F+=phi(U[k]);if(U[k]>=3)free+=2*(t[k]/2)-2*(c&&v[k]==0);}
 int val=-w*((U[0]==4)+(U[1]==4))-57*F+2*alpha*(c-n)+(use?114*free:0);bool bad=b==1&&((v[0]==1&&U[0]==1&&U[1]>=4)||(v[1]==1&&U[1]==1&&U[0]>=4));bool split=!b&&!z&&!h&&p==2&&j==1;val-=4*bad+8*split;lo=min(lo,val);
 }
 a.push_back({b,z,h,p,lo,b*P3+z*P2+h*Q+p});}
 vector<int> f(N,INF),g(N,INF),keys(1,0),nxt;f[0]=0;
 for(int i=0;i<7;i++){nxt.clear();for(int q:keys){int b=q/P3,z=q/P2%Q,h=q/Q%Q,p=q%Q;
 for(auto A:a){int j=q+A.code;int cost=f[q]+A.c;if(g[j]==INF)nxt.push_back(j);if(cost<g[j])g[j]=cost;}}
 for(int q:keys)f[q]=INF;f.swap(g);keys.swap(nxt);}
 map<pair<int,int>,int> weak;for(int q:keys){int B=q/P3,Z=q/P2%Q,h=q/Q%Q,p=q%Q;if(B%2||Z%2||h!=p)continue;int v=B/2,r=2*Z+2*h;if(!v&&!r)continue;int m=(292-2*alpha-2*w/3)*v+(198-w/2)*r-1128+2*w+f[q];auto k=make_pair(v,r);if(!weak.count(k)||weak[k]>m)weak[k]=m;}
 int cnt=0;for(auto [k,v]:weak){printf("%d %d %d\n",k.first,k.second,v);cnt+=(v<0);}printf("\nnegative bins %d on %zu; alpha=%d use=%d\n",cnt,weak.size(),alpha,use);}


