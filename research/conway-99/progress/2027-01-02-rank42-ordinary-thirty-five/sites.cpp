// Zhang, Yongxian. Exact rank and square tests for physical site rows.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cmath>
#include <numeric>
#include <vector>
using namespace std;using ll=long long;using W=__int128_t;
int r,T[9],D[9][9],id,root,m,n,e,f,Q,vals[9][12],num[9],v[9];ll de[10],ad[10][9][9],gc;
void rec(int j){for(int l=0;l<num[j];l++){v[j]=vals[j][l];W q=(W)Q*de[j+1];for(int i=0;i<=j;i++)for(int k=0;k<=j;k++)q-=(W)v[i]*v[k]*ad[j+1][i][k];if(q<0)continue;if(j+1<r){rec(j+1);continue;}if((r==8||m==3&&n==3)&&q)continue;assert(q%gc==0);W rr=q/gc;assert(rr<((W)1<<63));if(r==7&&q){W a=(ll)sqrtl((long double)q);while((a+1)*(a+1)<=q)a++;while(a*a>q)a--;if(a*a!=q)continue;}printf("%d %d %d %d %lld",m,n,e,f,(ll)rr);for(int i=0;i<r;i++)printf(" %d",v[i]);puts("");}}
int main(int argc,char**argv){assert(argc==2);id=0;int small=atoi(argv[1]);for(int k=0;k<=id;k++){if(scanf("%d",&r)!=1)return 1;assert(r>=1&&r<=8);for(int i=0;i<r;i++)scanf("%d",T+i);for(int i=0;i<r;i++){D[i][i]=212;for(int j=0;j<i;j++){scanf("%d",&D[i][j]);D[j][i]=D[i][j];}}scanf("%lld",&gc);}
de[0]=1;for(int k=0;k<r;k++){ll t[9];W dd=(W)212*de[k];for(int i=0;i<k;i++){W z=0;for(int j=0;j<k;j++)z+=(W)ad[k][i][j]*D[k][j];t[i]=(ll)z;dd-=z*D[k][i];}assert(dd>0);de[k+1]=(ll)dd;for(int i=0;i<k;i++){for(int j=0;j<k;j++)ad[k+1][i][j]=(ll)((dd*ad[k][i][j]+(W)t[i]*t[j])/de[k]);ad[k+1][k][i]=ad[k+1][i][k]=-t[i];}ad[k+1][k][k]=de[k];}assert(de[r]==gc);for(int i=0;i<r;i++)for(int j=0;j<r;j++)gc=gcd(gc,ad[r][i][j]);
for(m=0;m<=6;m++)for(n=0;n<=6;n++){Q=(56-9*(m+n))*25+9*(m*m+n*n);if(Q<0||(small&&(m!=3||n!=3)))continue;for(e=-1;e<=1;e+=2)for(f=-1;f<=1;f+=2){for(int k=0;k<r;k++){int a=e*(T[k]&1?-1:1),b=f*(T[k]&2?-1:1);vector<int>w;for(int h=0;h<2;h++)for(int i=0;i<=min(3,m);i++)for(int j=0;j<=min(3,n);j++){if(h&&(a>0&&i||b>0&&j)||!h&&(a>0&&i>2||b>0&&j>2))continue;int z=50-450*h-225*(a*i+b*j)+27*(a*m+b*n);if(z*z<=212*Q)w.push_back(z);}sort(w.begin(),w.end());w.erase(unique(w.begin(),w.end()),w.end());assert(w.size()<=12);num[k]=w.size();copy(w.begin(),w.end(),vals[k]);}rec(0);}}}
