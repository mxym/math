#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <fstream>
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;using L=unsigned long long;using U=__uint128_t;int pos(int i,int j){if(i>j)swap(i,j);return j*(j-1)/2+i;}int pop(int t){return __builtin_popcount(t);}
int C[12],A[16],perm[12],order0[12];bool valid[4096];int n,part;vector<array<int,12>>emb;
void rec(int a,int used){if(a==12){array<int,12> v;copy(perm,perm+12,v.begin());emb.push_back(v);return;}int i=order0[a];for(int t=part&~used;t;t&=t-1){int j=__builtin_ctz(t);bool ok=true;for(int k=0;k<a;k++){int u=order0[k];if(((C[u]>>i)^(A[perm[u]]>>j))&1){ok=false;break;}}if(ok){perm[i]=j;rec(a+1,used|(1<<j));}}}
int main(int ac,char**av){assert(ac==2);ifstream q(av[1]);L hi,lo;q>>hi>>lo;U g=U(hi)<<64|lo;int u;while(q>>u)valid[u]=true;for(int i=0;i<12;i++)for(int j=0;j<12;j++)if(i!=j&&((g>>pos(i,j))&1))C[i]|=1<<j;int v=0;for(int k=0;k<12;k++){int best=-1;for(int j=0;j<12;j++)if(!(v>>j&1)&&(best<0||pop(v&C[j])>pop(v&C[best])))best=j;order0[k]=best;v|=1<<best;}
 int id,sz;while(cin>>id>>n>>hi>>lo>>sz){U G=U(hi)<<64|lo;memset(A,0,sizeof(A));for(int i=0;i<n;i++)for(int j=0;j<i;j++)if((G>>pos(i,j))&1){A[i]|=1<<j;A[j]|=1<<i;}emb.clear();int subsets=0;for(part=0;part<(1<<n);part++)if(pop(part)==12){bool ok=true;for(int k=part;k;k&=k-1)if(pop(part&A[__builtin_ctz(k)])!=4){ok=false;break;}if(ok){auto old=emb.size();rec(0,0);subsets+=emb.size()!=old;}}
 vector<int>keep(sz,1);long long em=0;int loerr=0,nk=0;for(int i=0;i<sz;i++){int b,l,h;cin>>b>>l>>h;for(auto&p:emb){int t=0;for(int j=0;j<12;j++)t|=((b>>p[j])&1)<<j;if(!valid[t]){if(l)loerr=1;keep[i]=0;break;}}nk+=keep[i];}cout<<id<<' '<<subsets<<' '<<emb.size()<<' '<<loerr<<' '<<nk;for(int i=0;i<sz;i++)if(keep[i])cout<<' '<<i;cout<<'\n';}}

