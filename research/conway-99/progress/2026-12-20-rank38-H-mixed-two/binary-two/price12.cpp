#include <array>
#include <algorithm>
#include <vector>
#include <cstdio>
#include <cassert>
using namespace std;
struct Side{int d,W[3][18]{},D[18][18],id[18][18],G[18][18];vector<array<int,3>>tr;vector<int>z,sh;};Side L,R;
int addv[343][343],dotv[343][343],mul[7][343],idX[18][18],rhs[635],rows;
struct Col{array<int,15> ix;int i,j;};vector<Col>C;
void read(Side&S,FILE*f){assert(fscanf(f,"%d",&S.d)==1);for(int k=0;k<S.d;k++)for(int &j:S.W[k])assert(fscanf(f,"%d",&j)==1);for(auto&r:S.D)for(auto&j:r)assert(fscanf(f,"%d",&j)==1);
 for(int i=0;i<18;i++)for(int j=0;j<i;j++)if(S.D[i][j]){S.id[i][j]=S.id[j][i]=rows;rhs[rows++]=S.D[i][j];}
 int n;assert(fscanf(f,"%d",&n)==1);for(int o=0;o<n;o++){array<int,3>a;int h=0,k=0;for(int&j:a){assert(fscanf(f,"%d",&j)==1);h=addv[h][S.W[0][j]+7*S.W[1][j]+49*S.W[2][j]];k+=j<6?1:j<12?3:9;}S.tr.push_back(a);S.z.push_back(h);S.sh.push_back(k);}
 for(auto&r:S.G)for(int&j:r)assert(fscanf(f,"%d",&j)==1);
}
void input(FILE*f){for(int i=0;i<343;i++)for(int j=0;j<343;j++){addv[i][j]=(i%7+j%7)%7+7*((i/7%7+j/7%7)%7)+49*((i/49+j/49)%7);dotv[i][j]=(i%7*(j%7)+i/7%7*(j/7%7)+i/49*(j/49))%7;}for(int i=0;i<343;i++)for(int j=1;j<7;j++)mul[j][i]=addv[mul[j-1][i]][i];read(L,f);read(R,f);
 for(int i=0;i<18;i++)for(int j=0;j<18;j++){idX[i][j]=rows;rhs[rows++]=2-(i/6==j/6);}assert(rows<635);}
void init(int n,int a,int b){int u=n<49?1+49*(n%7):n<56?1+7*(n-49):7,v=n<49?7+49*(n/7):49;
 if(n<0){u=a;v=0;a=b;b=0;} vector<int>r[27][49];for(int j=0;j<(int)R.tr.size();j++){int s=R.z[j];r[R.sh[j]][(7-dotv[a][s])%7+7*((7-dotv[b][s])%7)].push_back(j);}
 C.clear();for(int i=0;i<(int)L.tr.size();i++){int s=L.z[i];for(int j:r[26-L.sh[i]][dotv[u][s]+7*dotv[v][s]]){
 Col c;c.i=i;c.j=j;auto x=L.tr[i],y=R.tr[j];for(int k=0;k<3;k++){c.ix[k]=L.id[x[k]][x[(k+1)%3]];c.ix[3+k]=R.id[y[k]][y[(k+1)%3]];for(int m=0;m<3;m++)c.ix[6+3*k+m]=idX[x[k]][y[m]];}C.push_back(c);}}
}
long long highest(vector<int>a){if(a.size()<60)return -1000000000LL;std::nth_element(a.begin(),a.begin()+59,a.end(),std::greater<int>());long long s=0;for(int x=0;x<60;x++)s+=a[x];return s;}
bool exact(vector<int>&u,bool emit){long long b=0;for(int i=0;i<rows;i++)b+=1LL*rhs[i]*u[i];vector<int>v,h(L.tr.size(),-1000000000),k(R.tr.size(),-1000000000);for(auto&c:C){int z=0;for(int s:c.ix)z+=u[s];v.push_back(z);h[c.i]=max(h[c.i],z);k[c.j]=max(k[c.j],z);}
 long long hi=min({highest(v),highest(h),highest(k)});if(b<=hi)return false;if(emit){printf("certificate %lld %lld",b,hi);for(auto q:u)printf(" %d",q);puts("");}return true;}
int solve(int lim,bool emit){int n=C.size(),S=1<<20;vector<int>x(n,60*S/max(1,n)),y=x,r(rows),deg(rows);vector<long long>raw(rows);
 for(auto&c:C)for(int k:c.ix)deg[k]++;for(int t=1;t<=lim;t++){for(int i=0;i<rows;i++)raw[i]=1LL*S*rhs[i];for(int j=0;j<n;j++)for(int k:C[j].ix)raw[k]-=y[j];for(int i=0;i<rows;i++)r[i]=raw[i]/max(1,deg[i]);
 if((t==1||t==2||t%32==0||t==lim)&&exact(r,emit))return t;
 int fac=(t-1)*4096/(t+2);for(int j=0;j<n;j++){int p=0;for(int k:C[j].ix)p+=r[k];int z=max(0,min(S,y[j]+p/15));y[j]=z+int((1LL*(z-x[j])*fac)/4096);x[j]=z;}
 }return 0;}
int main(int ac,char**av){FILE*f=fopen(av[1],"r");assert(f);input(f);fclose(f);f=fopen(av[2],"r");assert(f);int n,a,b,count=0,time=atoi(av[3]);while(fscanf(f," rep %d %d %d",&n,&a,&b)==3){init(n,a,b);int j=solve(time,ac>4);printf("%d %d %d %d %zu %d\n",count++,n,a,b,C.size(),j);fflush(stdout);}return 0;}
