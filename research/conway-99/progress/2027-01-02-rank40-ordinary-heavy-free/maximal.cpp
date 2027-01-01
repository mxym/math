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
int detn(const int *id,int n){
 int j[4],k[4]={0,1,2,3};int v=0;
 do {int sign=1,p=1;for(int a=0;a<n;a++){p*=A[id[a]][id[k[a]]];for(int b=0;b<a;b++)if(k[b]>k[a])sign=-sign;}v+=sign*p;}while(next_permutation(k,k+n));return v;
}
bool covered(){
 int t=q.size();if(t<=9)return true;if(t>=12)return false;
 for(int a=0;a<t;a++)for(int b=a+1;b<t;b++)for(int c=b+1;c<t;c++){
  int i=q[a],j=q[b],k=q[c];if(det3(i,j,k)<0)continue;
  if(t==10)return true;
  for(int z=c+1;z<t;z++){int l=q[z],v[4]={i,j,k,l};if(det3(i,j,l)>=0&&det3(i,k,l)>=0&&det3(j,k,l)>=0&&detn(v,4)>=0)return true;}
 }
 return false;
}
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
