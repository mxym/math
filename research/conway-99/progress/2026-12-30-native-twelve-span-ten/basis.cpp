#include <algorithm>
#include <cstdio>
#include <numeric>
#include <vector>
#include <array>
#include <set>
#include <cassert>
#include <cstdlib>
#include <map>
using namespace std;using ll=long long;
int n; int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}
int edge(ll G,int i,int j){return i!=j && (G>>pos(i,j)&1);}
ll canon(ll G){int col[10]={},c[10]={},a[10]={}; int k=1;
 while(true){array<ll,10> sig{}, vals{};for(int i=0;i<n;i++){sig[i]=col[i]*(1LL<<40);for(int j=0;j<n;j++) if(edge(G,i,j)) sig[i]+=1LL<<(4*col[j]);vals[i]=sig[i];}
 sort(vals.begin(),vals.begin()+n);int kk=unique(vals.begin(),vals.begin()+n)-vals.begin();for(int i=0;i<n;i++)c[i]=lower_bound(vals.begin(),vals.begin()+kk,sig[i])-vals.begin();copy(c,c+n,col);if(k==kk)break;k=kk;}
 for(int i=0;i<n;i++)a[i]=i;sort(a,a+n,[&](int i,int j){return make_pair(c[i],i)<make_pair(c[j],j);});
 ll best=1LL<<50;auto rec=[&](auto&self,int st,ll now)->void{if(st==n){best=min(best,now);return;}int end=st+1;while(end<n&&c[a[st]]==c[a[end]])end++;do{ll b=now;for(int j=st;j<end;j++)for(int i=0;i<j;i++)b|=(ll)edge(G,a[i],a[j])<<pos(i,j);if(b<best)self(self,end,b);}while(next_permutation(a+st,a+end));};rec(rec,0,0);return best;}
using wide=__int128;bool posdef(int M[10][10]){wide A[10][10];for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=M[i][j];wide last=1;for(int i=0;i<n;i++){wide t=A[i][i];if(t<=0)return false;for(int j=i+1;j<n;j++)for(int k=i+1;k<n;k++){wide z=A[j][k]*t-A[j][i]*A[i][k];assert(z%last==0);A[j][k]=z/last;}last=t;}return true;}
int imod(int a,int p){return(a%p+p)%p;}
int power(int a,int k,int p){int out=1;while(k){if(k&1)out=out*a%p;a=a*a%p;k>>=1;}return out;}
bool inverse(int M[10][10],int p,int V[10][10]){int A[10][20]={};for(int i=0;i<n;i++)for(int j=0;j<n;j++){A[i][j]=imod(M[i][j],p);A[i][j+n]=(i==j);}
 for(int j=0;j<n;j++){int i=j;while(i<n&&!A[i][j])i++;if(i==n)return false;for(int u=0;u<2*n;u++)swap(A[i][u],A[j][u]);int d=power(A[j][j],p-2,p);for(int u=0;u<2*n;u++)A[j][u]=A[j][u]*d%p;for(i=0;i<n;i++)if(i!=j){int z=A[i][j];for(int u=0;u<2*n;u++)A[i][u]=imod(A[i][u]-z*A[j][u],p);}}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i][j]=A[i][j+n];return true;}
FILE *out; int main(int argc,char**argv){out=fopen("native12profs.tsv","w");assert(out && argc==2);int lim=atoi(argv[1]);assert(lim==9);set<ll> L={0};for(n=2;n<=lim;n++){set<ll> C;for(ll g:L)for(int a=0;a<(1<<(n-1));a++)C.insert(canon(g|((ll)a<<((n-1)*(n-2)/2))));L.swap(C);printf("n%d graphs%zu\n",n,L.size());fflush(stdout);}n=lim;int good=0,best=0,ip[512][10],vec[512][10];map<int,int> hist;for(int a=0;a<(1<<n);a++)for(int j=0;j<n;j++)vec[a][j]=(a>>j&1)?-5:4;
 for(ll g:L){int M[10][10],V[10][10],p=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++) M[i][j]=i==j?22:edge(g,i,j)?-5:4;if(!posdef(M))continue;good++;
 for(int q:{1009,1013,1019,1021,1031})if(inverse(M,q,V)){p=q;break;}assert(p);
 vector<int>X,cur;for(int a=0;a<(1<<n);a++){int q=0;for(int i=0;i<n;i++){int t=0;for(int j=0;j<n;j++)t+=V[i][j]*vec[a][j];ip[a][i]=imod(t,p);q+=ip[a][i]*vec[a][i];}if(imod(q,p)==22)X.push_back(a);}
 int mmax=0;auto cl=[&](auto& self,const vector<int>&left)->void{mmax=max(mmax,(int)cur.size());
 if(cur.size()==3){assert(left.empty());fprintf(out,"%lld %d %d %d",g,cur[0],cur[1],cur[2]);
 for(int i=0;i<3;i++)for(int j=0;j<i;j++){int t=0;for(int u=0;u<n;u++)t+=ip[cur[i]][u]*vec[cur[j]][u];fprintf(out," %d",imod(t,p)==4?0:1);}fputc(10,out);return;}
 for(int j0=0;j0<(int)left.size();j0++){int a=left[j0];vector<int>ne;for(int qi=j0+1;qi<(int)left.size();qi++){int b=left[qi],t=0;for(int i=0;i<n;i++)t+=ip[a][i]*vec[b][i];t=imod(t,p);if(t==4||t==p-5)ne.push_back(b);}cur.push_back(a);self(self,ne);cur.pop_back();}};cl(cl,X);hist[mmax]++;}for(auto z:hist)printf(" %d:%d",z.first,z.second);puts("");assert(good==208715 && L.size()==274668 && hist[3]==3886);fclose(out);}