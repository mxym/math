#include<cstdio>
#include<algorithm>
#include<vector>
#include<array>
#include<cassert>
#include<string>
#include<unordered_map>
#include<map>
#include<cstdlib>
using namespace std;
int n,cap,m,Z[256];
int pc(int x){return __builtin_popcount((unsigned)x);}
int beta(int W,int U){if(U<=0)return 1e8;int q=W/U,r=W%U;return U*q*q+(2*q+1)*r;}
bool deeper(int p,int U,int c[]){
 int q=Z[p],a[10]={q},d[10]={14*q+2*q*(q-1)},rd[10]={14*q},num=1;
 for(int i=p;i;i&=i-1){
  int j=i&-i,z=Z[p^j]-q;if(!z)continue;if(!c[j])return false;
  a[num]=z; d[num]=14*z+2*z*(z-1)-beta(4*z,c[j]);rd[num++]=10*z;
 }
 int W=15*n;
 auto check=[&](auto&&rec,int ix,int A,int AA,int y)->bool{
 if(ix<num){return rec(rec,ix+1,A,AA,y)&&rec(rec,ix+1,A+rd[ix],AA+d[ix]+4*y*a[ix],y+a[ix]);}
 if(!A)return true;
 int de=U*AA-A*A,Y=3*n*y;if(de<0)return false;
 if(U*Y<A*W && 1LL*AA*W*W-2LL*A*W*Y+1LL*U*Y*Y>1LL*de*cap)return false;
 for(int j=1;j<6;j++)if(cap+2*j*Y+j*j*AA<beta(W+j*A,U))return false;
 return true;};
 return check(check,0,0,0,0);
}
using row=std::string;
unordered_map<row,vector<int>> rules[10];
vector<row> cur,nxt;
int under[257][257],nb[257];
// Native-coclique capacity for exterior intersection cells obeying all selected memberships.
bool capN(int p,const int*c){
 for(int i=1;i<=p;i<<=1){
  int Q[256]={}; // Q[S]: available C_i sites disjoint from S
  for(int s=1;s<=p;s++)if(!(s&i)&&c[s]){
   for(int t=1;t<=p;t++)if((t&i)&&!(s&t))Q[s]+=c[t];
   if(Q[s]<4)return false;
  }
  // V is the intersection of C_i with the complement of the union of chosen membership labels.
  for(int S=(p^i);S;S=(S-1)&(p^i)){
   int v=0;for(int t=1;t<=p;t++)if((t&i)&&!(t&S))v+=c[t];
   long long dl=0,du=0,e=0;int up[5]={};
   for(int s=0;s<=p;s++)if(!(s&i)&&c[s]){
    int a=0,b=0;for(int t=1;t<=p;t++)if((t&i)&&!(t&s)){if(t&S)b+=c[t];else a+=c[t];}
    int l=max(0,4-b),u=min(4,a);if(l>u)return false;
    dl+=c[s]*l;du+=c[s]*u;e+=c[s]*l*(l-1)/2;
    for(int j=l;j<u;j++)up[j]+=c[s];
   }
   int need=14*v-dl;if(need<0||du<14*v)return false;
   for(int j=0;j<4;j++){int a=min(need,up[j]);e+=a*j;need-=a;}
   if(need||e>v*(v-1))return false;
  }
 }return true;
}
bool accept(const row&Z,int m){
 int N=1<<m,p=N-1,U=99,c[256]={};
 for(int a=1;a<=p;a++)U+=(pc(a)%2?-1:1)*Z[a-1];
 if(U<=0||beta(15*n,U)>cap)return false;
 int norm=cap-90*n+9*U;
 if(norm<=7&&beta(5*n,U)*9>cap)return false;
 for(int a=1;a<=p;a++){
  int count=0;for(int b=p^a;;b=(b-1)&(p^a)){count+=(pc(b)%2?-1:1)*Z[(a|b)-1];if(!b)break;}c[a]=count;if(count<0)return false;
 }
 c[0]=U;if(!capN(p,c))return false;for(int j=1;j<=p;j++)::Z[j]=Z[j-1];
 return m<3||deeper(p,U,c);
}
void ext(row&v,int j){
 int B=1<<(m-2),mask=3*B+j,k=pc(mask);
 if(j==B-1){int lo=0,hi=99;for(int i=1;i<=mask;i*=2)hi=min(hi,(int)v[(mask^i)-1]);if(m==2){lo=1;hi=8;}if(m==3&&hi==8){lo=3;hi=4;}
 for(int x=lo;x<=hi;x++){if(m==2&&x!=1&&x!=8)continue;v.back()=x;if(accept(v,m))nxt.push_back(v);}return;}
 row key;for(int i=0;i<nb[mask];i++)key.push_back(v[under[mask][i]-1]);
 auto it=rules[k].find(key);if(it==rules[k].end())return;
 for(int x:it->second){v[mask-1]=x;ext(v,j+1);}
}
int main(int argc,char**argv){
 if(argc!=3)return 2; n=atoi(argv[1]);int maxm=atoi(argv[2]);if(!((n==9&&maxm==4)||(n==8&&maxm==5)||(n==7&&maxm==6)))return 2;int h=3*n/2;while(beta(2*h,n)>n*(n-1))h--;
 cap=15*n+3*n*(n-1)+4*h-2*max(0,n-11);cur={row(1,22)};rules[1][""]={22};
 for(int mask=1;mask<256;mask++)for(int i=1;i<mask;i++)if(!(i&~mask))under[mask][nb[mask]++]=i;
 for(m=2;m<=maxm;m++){
  int B=1<<(m-2);unordered_map<string,vector<int>> d;
  for(unsigned i=0;i<cur.size();i++)d[cur[i].substr(0,B-1)].push_back(i);
  nxt.clear();
  for(auto &v:cur){for(int i:d.at(v.substr(0,B-1))){auto&w=cur[i];row z=v+w.substr(B-1);z.resize(4*B-1);ext(z,0);}}
  rules[m].clear();for(auto&v:nxt)rules[m][v.substr(0,v.size()-1)].push_back(v.back());cur.swap(nxt);
  map<int,int> u;for(auto&v:cur){int U=99;for(int a=1;a<4*B;a++)U+=(pc(a)%2?-1:1)*v[a-1];u[U]++;}
  printf("n%d J%d labelled %zu, U",n,m,cur.size());for(auto [k,v]:u)printf(" %d:%d",k,v);puts("");fflush(stdout);
  if(cur.empty())break;
 }
 if(!cur.empty()) return 1; puts("PASS selected chart empty");
}
