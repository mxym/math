#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
using namespace std;using U=unsigned long long;
struct set3{U s[3]{};bool any()const{return s[0]||s[1]||s[2];}int pop(){for(int i=0;i<3;i++)if(s[i]){int b=__builtin_ctzll(s[i]);s[i]&=s[i]-1;return i*64+b;}return -1;}void put(int i){s[i/64]|=1ull<<(i%64);}void del(int i){s[i/64]&=~(1ull<<(i%64));}set3 meet(const set3&t){set3 o;for(int i=0;i<3;i++)o.s[i]=s[i]&t.s[i];return o;}void minus(const set3&t){for(int i=0;i<3;i++)s[i]&=~t.s[i];}};
int n=0;set3 nei[180];unsigned long long nodes=0;vector<int> q;int A[180][180]{};
int det3(int a,int b,int c){int x=A[a][b],y=A[a][c],z=A[b][c];return 8-2*(x*x+y*y+z*z)+2*x*y*z;}
int delta(int *v,int n){
 if(n<=2)return n==1?2:4-A[v[0]][v[1]]*A[v[0]][v[1]];if(n==3)return det3(v[0],v[1],v[2]);
 int id[5]={0,1,2,3,4},p=0;
 do {int w=1;for(int i=0;i<n;i++){w*=A[v[i]][v[id[i]]];for(int j=0;j<i;j++)if(id[j]>id[i])w=-w;}p+=w;}while(next_permutation(id,id+n));return p;}
bool extend(int *v,int l,int j,int need){
 if(l==need)return true;for(int i=j;i<=(int)q.size()+l-need;i++){
  v[l]=q[i];bool ok=true;for(int m=1;m<(1<<l);m++){int t[5],n=0;for(int k=0;k<l;k++)if(m>>k&1)t[n++]=v[k];t[n++]=v[l];if(delta(t,n)<0){ok=false;break;}}
  if(ok&&extend(v,l+1,i+1,need))return true;
 }return false;}
bool certify_square(){
 const int m=(int)q.size();assert(8<=m&&m<=11);
 long long b[11][11]{};for(int i=0;i<m;i++)for(int j=0;j<m;j++)b[i][j]=A[q[i]][q[j]];
 long long prev=1;int neg=0;
 for(int k=0;k<m;k++){
  int p=k;while(p<m&&!b[p][p])p++;
  // An all-zero diagonal with a nonzero off-diagonal needs an exact fallback.
  if(p==m){for(int i=k;i<m;i++)for(int j=k;j<i;j++)if(b[i][j])return false;break;}
  if(p!=k){for(int i=k;i<m;i++)swap(b[k][i],b[p][i]);for(int i=k;i<m;i++)swap(b[i][k],b[i][p]);}
  const long long pivot=b[k][k];if((pivot<0)!=(prev<0))neg++;
  if(m-k-1+neg<=5)return true;
  for(int i=k+1;i<m;i++)for(int j=i;j<m;j++){
   long long u=pivot*b[i][j]-b[i][k]*b[k][j];
   assert(u%prev==0);b[i][j]=b[j][i]=u/prev;
  }
  prev=pivot;
 }
 return neg<=5;
}
bool covered(){if(n==168 && q.size()<=11)return q.size()<=7 || certify_square();if(q.size()<=8)return true;if(q.size()>=12)return false;int v[5];return extend(v,0,0,q.size()-6);}
long long cnt[180]{};int th=0;
void maximal(set3 p,set3 x){nodes++;
 if(!p.any()&&!x.any()){cnt[q.size()]++;if(!covered()){for(int a:q)printf("%d ",a);puts("");}return;}
 set3 all=p;for(int j=0;j<3;j++)all.s[j]|=x.s[j];
 int i,bp=-1,bb=-1;while((i=all.pop())>=0){auto z=p.meet(nei[i]);int sz=0;for(auto row:z.s)sz+=__builtin_popcountll(row);if(sz>bb){bb=sz;bp=i;}}
 set3 cand=p;if(bp>=0)cand.minus(nei[bp]);int j;
 while((j=cand.pop())>=0){q.push_back(j);maximal(p.meet(nei[j]),x.meet(nei[j]));q.pop_back();p.del(j);x.put(j);}
}
int main(int argc,char**argv){int e=argc>1?atoi(argv[1]):3;vector<array<int,4>> v;
 for(int k=0;k<2401;k++){array<int,4>a{};int m=k,first=0;for(auto&i:a){i=m%7;m/=7;if(i&&!first)first=i;}if(first&&first<=3&&(a[0]*a[0]+a[1]*a[1]+a[2]*a[2]+e*a[3]*a[3])%7==2)v.push_back(a);}
 n=v.size();for(int i=0;i<n;i++)for(int j=0;j<i;j++){int p=0;for(int a=0;a<4;a++)p+=v[i][a]*v[j][a]*(a==3?e:1);p%=7;A[i][j]=A[j][i]=(p+3)%7-3;if(p!=3&&p!=4){nei[i].put(j);nei[j].put(i);}}
 for(int i=0;i<n;i++)A[i][i]=2;assert(n==(e==1?168:175));th=argc>2?atoi(argv[2]):99;q={0};set3 empty;maximal(nei[0],empty);for(int i=0;i<178;i++)if(cnt[i])fprintf(stderr,"%d:%lld ",i,cnt[i]);fprintf(stderr,"nodes %llu\n",nodes);}
