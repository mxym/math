
#define main bin14_main
#include "binary14.cpp"
#undef main
#include <numeric>
using i64=long long;
struct Z{int b,l,u;};struct Bound{vector<int>ix;int l,h;};
int test(U g){
 int H[N][N],M[N][N],ind[N];I T[N][N];iota(ind,ind+N,0);
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){H[i][j]=i==j?22:(g>>pos(i,j)&1)?-5:4;M[i][j]=i==j?22:H[i][j]==4?8:1;T[i][j]=H[i][j];}
 int r=0;I ds=1;for(int i=0;i<N;i++){int j=i;while(j<N&&!T[j][j])j++;if(j==N)break;assert(T[j][j]>0);if(j!=i){for(int k=0;k<N;k++)swap(T[k][i],T[k][j]);for(int k=0;k<N;k++)swap(T[i][k],T[j][k]);swap(ind[i],ind[j]);}I p=T[i][i];for(int k=i+1;k<N;k++)for(int l=i+1;l<N;l++)T[k][l]=(T[k][l]*p-T[k][i]*T[i][l])/ds;ds=p;r++;}
 if(r<11)return 0;assert(r==11);
 I A[11][22]{};for(int i=0;i<r;i++)for(int j=0;j<r;j++){A[i][j]=H[ind[i]][ind[j]];A[i][r+j]=i==j;}
 I prev=1;for(int j=0;j<r;j++){I p=A[j][j];assert(p>0);for(int i=0;i<r;i++)if(i!=j){I b=A[i][j];for(int k=0;k<2*r;k++)if(k!=j){I v=A[i][k]*p-b*A[j][k];assert(v%prev==0);A[i][k]=v/prev;}A[i][j]=0;}prev=p;}
 assert(prev<600000000000000LL);i64 D=prev,V[11][11];for(int i=0;i<11;i++)for(int j=0;j<11;j++)V[i][j]=(i64)A[i][j+11];
 vector<int>K3;for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(M[i][j]==1)for(int k=0;k<j;k++)if(M[i][k]+M[j][k]==2)K3.push_back((1<<i)|(1<<j)|(1<<k));
 vector<Z>Zs;static i64 y[2048][11];for(int w=0;w<2048;w++){int b=0;for(int j=0;j<11;j++)if(w>>j&1)b|=1<<ind[j];for(int j=0;j<11;j++){if(!w){i64 t=0;for(int k=0;k<11;k++)t-=2*V[j][k];y[0][j]=t;}else y[w][j]=y[w&(w-1)][j]+9*V[j][__builtin_ctz(w)];}
 bool ok=true;for(int k=11;k<N;k++){i64 t=2*D;for(int j=0;j<11;j++)t+=H[ind[k]][ind[j]]*y[w][j];if(t==9*D)b|=1<<ind[k];else if(t){ok=false;break;}}if(!ok)continue;
 i64 e=0;for(int j=0;j<11;j++)e+=y[w][j]*((w>>j&1)?7:-2);if(e>28*D)continue;int h=e<=D?99:min(99LL,27*D/(e-D));if(!h)continue;
 for(int tr:K3)if((b&tr)==tr){if(e!=28*D){ok=false;break;}int v[N];bool bad=false;for(int j=0;j<N;j++){v[j]=18+7*((b>>j)&1);for(int t=tr;t;t&=t-1)v[j]-=M[j][__builtin_ctz(t)];bad|=(v[j]!=1&&v[j]!=8);}if(bad){bool same=false;for(int j=0;j<N;j++)same|=equal(v,v+N,M[j]);if(!same){ok=false;break;}}}
 if(ok)Zs.push_back({b,0,h});}
 vector<Bound>rows;
 auto put=[&](int t,int a,int l,int h){vector<int>z;for(int i=0;i<(int)Zs.size();i++)if((Zs[i].b&t)==a)z.push_back(i);rows.push_back({move(z),l,h});};
 put(0,0,99,99);for(int i=0;i<N;i++){put(1<<i,1<<i,22,22);for(int j=0;j<i;j++){int t=(1<<i)|(1<<j),s=M[i][j];put(t,t,s,s);put(t,1<<i,22-s,22-s);put(t,1<<j,22-s,22-s);put(t,0,55+s,55+s);
 for(int k=0;k<j;k++){int m=t|(1<<k),u=M[i][k],v=M[j][k],b0=(s+u+v==24)?3:0,b1=b0==3?4:1;for(int a=0;a<8;a++){int set=((a&1)>0)*(1<<i)+((a&2)>0)*(1<<j)+((a&4)>0)*(1<<k);int per=pop(set),lo=b0,hi=b1;
 if(per==2){int f=a==3?s:a==5?u:v;lo=f-b1;hi=f-b0;}
 if(per==1){int f=22-(a==1?s+u:a==2?s+v:u+v);lo=f+b0;hi=f+b1;}
 if(!per){int f=33+s+u+v;lo=f-b1;hi=f-b0;}
 put(m,set,lo,hi);}}}}
 for(int round=0;round<40;round++){bool ch=false;for(const auto&q:rows){int lo=0,hi=0;for(int j:q.ix){lo+=Zs[j].l;hi+=Zs[j].u;}if(lo>q.h||hi<q.l)return 1;for(int j:q.ix){auto&v=Zs[j];int a=max(v.l,q.l-hi+v.u),b=min(v.u,q.h-lo+v.l);if(a>b)return 1;ch|=a!=v.l||b!=v.u;v.l=a;v.u=b;}}if(!ch)break;}
 return 2;}
int main(){L a,b;long long c[3]={};while(scanf("%llu%llu",&a,&b)==2){U g=(U(a)<<64)|b;int r=test(g);c[r]++;if(r==2)printf("%llu %llu\n",a,b);}fprintf(stderr,"low-rank %lld interval %lld preserved %lld\n",c[0],c[1],c[2]);}

