#define main namecanon
#include "n13canon.cpp"
#undef main
#include <cstdint>
#include <numeric>
#include <cstdlib>
using W=__int128_t;using i64=long long;int H[13][13],J[13][13];i64 V[10][10],D;struct Site{int b,hi,lo;bool full;};
void adj(){W T[10][20]{};for(int i=0;i<10;i++)for(int j=0;j<10;j++){T[i][j]=H[i][j];T[i][j+10]=(i==j);}W old=1;for(int j=0;j<10;j++){W p=T[j][j];assert(p>0);for(int i=0;i<10;i++)if(i!=j){for(int k=0;k<20;k++)if(k!=j){auto a=T[i][k]*p-T[i][j]*T[j][k];assert(a%old==0);T[i][k]=a/old;}T[i][j]=0;}old=p;}assert(old<30000000000000LL);D=old;for(int i=0;i<10;i++)for(int j=0;j<10;j++)V[i][j]=T[i][10+j];}
struct Bnd{vector<int> z;int l,u;};int work(const Graph&G){for(int i=0;i<13;i++)for(int j=0;j<13;j++){H[i][j]=i==j?22:G.A[i]>>j&1?-5:4;J[i][j]=(H[i][j]*7+44)/9;}adj();i64 extra[3][10]{};for(int h=0;h<3;h++)for(int j=0;j<10;j++)for(int k=0;k<10;k++)extra[h][j]+=V[j][k]*H[k][h+10];for(int h=0;h<3;h++)for(int j=0;j<3;j++){i64 s=0;for(int k=0;k<10;k++)s+=extra[h][k]*H[k][10+j];if(s!=D*H[10+h][10+j])return 0;}
 vector<int>T3;for(int i=0;i<13;i++)for(int j=0;j<i;j++)if(J[i][j]==1)for(int k=0;k<j;k++)if(J[i][k]==1&&J[j][k]==1)T3.push_back((1<<i)|(1<<j)|(1<<k));
 vector<Site>Z;static i64 eproj[1024][10];int start[3]={};i64 bases[3]{};for(int i=0;i<3;i++)for(int j=0;j<10;j++)bases[i]-=2*extra[i][j];
 for(int w=0;w<1024;w++){int b=w,low=w&(w-1),id=w?__builtin_ctz(w):0;for(int i=0;i<10;i++){i64 t;if(w)t=eproj[low][i]+9*V[i][id];else{t=0;for(int j=0;j<10;j++)t-=2*V[i][j];}eproj[w][i]=t;}
 bool ok=true;for(int i=0;i<3;i++){i64 d=bases[i]+2*D;for(int x=w;x;x&=x-1)d+=9*extra[i][__builtin_ctz(x)];if(d==9*D)b|=1<<(10+i);else if(d)ok=false;}if(!ok)continue;
 i64 e=0;for(int j=0;j<10;j++)e+=eproj[w][j]*((w>>j&1)?7:-2);if(e>28*D)continue;int hi=e<=D?99:min(99LL,27*D/(e-D));if(!hi)continue;
 for(int p:T3)if((p&b)==p){if(e!=28*D){ok=false;break;}int t[13];bool any=false;for(int j=0;j<13;j++){t[j]=18+7*(b>>j&1);for(int x=p;x;x&=x-1)t[j]-=J[j][__builtin_ctz(x)];if(t[j]!=1&&t[j]!=8)any=true;}
 if(any){bool same=false;for(int j=0;j<13;j++)if(equal(t,t+13,J[j]))same=true;if(!same){ok=false;break;}}}
 if(ok)Z.push_back({b,hi,0,e==28*D});}
 if(Z.empty())return 1;
 int col=0;for(int i=0;i<10;i++)if(!extra[0][i]&&!extra[1][i]&&!extra[2][i])col|=1<<i;
 auto inheritance=[&](){int bad=0;for(int t:T3){int common=8191;for(int a=t;a;a&=a-1)common&=G.A[__builtin_ctz(a)];
 for(auto&z:Z)if(z.hi&&(z.b&t)==t){int f=z.b&common;
 if(!f)bad|=col&~t;else if(!(f&(f-1)))bad|=col&f;}}
 return !!(col&~bad);};if(col&&inheritance())return 5;
vector<Bnd>ds;
 auto put=[&](int t,int a,int l,int u){vector<int>x;for(int i=0;i<(int)Z.size();i++)if((Z[i].b&t)==a)x.push_back(i);ds.push_back({x,l,u});};
 put(0,0,99,99);for(int i=0;i<13;i++)for(int j=0;j<i;j++){int t=(1<<i)|(1<<j),s=J[i][j];put(t,t,s,s);put(t,1<<i,22-s,22-s);put(t,1<<j,22-s,22-s);put(t,0,55+s,55+s);}
 for(int i=0;i<13;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){int u=J[i][j],v=J[i][k],s=J[j][k],t=(1<<i)|(1<<j)|(1<<k),bot=(u+v+s==24)?3:0,top=(bot==3)?4:1;put(t,t,bot,top);put(t,t^(1<<i),s-top,s-bot);put(t,t^(1<<j),v-top,v-bot);put(t,t^(1<<k),u-top,u-bot);
 // avoid all-zero/all-single wide rows at first
 }
 for(int rnd=0;rnd<25;rnd++){bool change=false;for(auto&h:ds){int sl=0,su=0;for(int i:h.z){sl+=Z[i].lo;su+=Z[i].hi;}if(sl>h.u||su<h.l)return 2;for(int i:h.z){auto&v=Z[i];int q=max(v.lo,v.hi+h.l-su),p=min(v.hi,v.lo+h.u-sl);if(q>p)return 2;if(q!=v.lo||p!=v.hi)change=true;v.lo=q;v.hi=p;}}if(!change)break;}
 if(col&&inheritance())return 5;
 // necessary integer column span; use finite-field mod3/5 and sparse binary reductions, all fixed cells peeled
 vector<pair<int,int>> pairs;for(int i=0;i<10;i++)for(int j=0;j<=i;j++)pairs.push_back({i,j});
 for(int p:{2,3,5,7}){constexpr int n=56;int piv[n][n]={};int rhs[n];rhs[0]=99;for(int a=0;a<55;a++)rhs[a+1]=J[pairs[a].first][pairs[a].second];for(auto v:Z){int a[n];a[0]=1;for(int j=0;j<55;j++){int mask=1<<pairs[j].first|1<<pairs[j].second;a[j+1]=((v.b&mask)==mask);}for(int j=0;j<n;j++)rhs[j]-=a[j]*v.lo;if(v.hi<=v.lo)continue;
 for(int j=0;j<n;j++)if(a[j]){if(!piv[j][j]){int inv=1;while(a[j]*inv%p!=1)inv++;for(int k=j;k<n;k++)piv[j][k]=a[k]*inv%p;break;}int d=p-a[j];for(int k=j;k<n;k++)a[k]=(a[k]+d*piv[j][k])%p;}}
 for(int j=0;j<n;j++){int v=(rhs[j]%p+p)%p;if(v){if(!piv[j][j])return 3;for(int k=j;k<n;k++)rhs[k]=(rhs[k]+(p-v)*piv[j][k])%p;}}}
 return 4;}
int main(int ac,char**av){int cnt[6]={};FILE*fp=fopen(av[1],"r");assert(fp);char s[256];while(fgets(s,sizeof(s),fp)){long long g;int x,a,b,c,t,u,v,k;assert(sscanf(s,"%lld %d %d %d %d %d %d %d %d",&g,&x,&a,&b,&c,&t,&u,&v,&k)==9);Graph G{};for(int j=0;j<9;j++)for(int i=0;i<j;i++)G.edge(i,j,g>>(j*(j-1)/2+i)&1);int ar[]={x,a,b,c};for(int j=9;j<13;j++)for(int i=0;i<min(j,10);i++)G.edge(i,j,ar[j-9]>>i&1);G.edge(10,11,t);G.edge(10,12,u);G.edge(11,12,v);int id=work(G);cnt[id]++;if(id==4)printf("%s",s);}for(int c:cnt)fprintf(stderr," %d",c);fprintf(stderr,"\n");}
