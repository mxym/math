#include <array>
#include <vector>
#include <algorithm>
#include <sstream>
#include <iostream>
#include <cassert>
using namespace std;using U=unsigned long long;
struct Opt{int v[5],t[4];};struct Q{int u,v;vector<Opt>o;};vector<Q>B;
int A[12],idx[12][12],tri[12][12][12],m,s,g,hh[6],mn,mx,ed[36+3],useT[220],n[38],wH[12],Qdone[35],ex[64],ntag[66];
long long visited,all;int bN;
bool compatible(const Opt&a){for(int i:a.v)if(n[i]>=mx)return false;for(int i:a.t)if(useT[i])return false;return true;}
bool matchable(int budget,U mask){if(budget<0)return false;int incidence[12]={};for(U v=mask;v;v&=v-1){int i=__builtin_ctzll(v);auto&t=B[i];
 for(int z:{t.u,t.v}){if(incidence[z]){int j=incidence[z]-1;return budget>0&&(matchable(budget-1,mask^(U(1)<<i))||matchable(budget-1,mask^(U(1)<<j)));}incidence[z]=i+1;}}
 return true;}
bool rec(int rem,int chosen,U skipped){visited++;if(chosen>m||chosen+rem<m)return false;if(!rem){int out[6]={};for(int i=0;i<s;i++)out[n[i]]++;for(int i=0;i<=5;i++)if(out[i]!=hh[i])return false;return chosen==m&&matchable(g,skipped);}
 int poss[38]={},wi=-1,deg=100,available=0;vector<const Opt*> opts;bool wskip=0;
 for(int j=0;j<bN;j++)if(!Qdone[j]){int cnt=0;U touched=0;vector<const Opt*> o;
  if(chosen<m)for(auto &x:B[j].o)if(compatible(x)){o.push_back(&x);cnt++;for(int i:x.v)touched|=U(1)<<i;}
  available+=!!cnt;for(U y=touched;y;y&=y-1)poss[__builtin_ctzll(y)]++;
  bool sk=chosen+rem>m&&matchable(g,skipped|(U(1)<<j));cnt+=sk;if(!cnt)return false;
  if(cnt<deg){deg=cnt;wi=j;opts.swap(o);wskip=sk;}
 }
 if(available+chosen<m)return false;
 for(int hi=1;hi<=mx;hi++){int least=0,most=0,target=0;for(int i=hi;i<=mx;i++)target+=hh[i];
  for(int i=0;i<s;i++){least+=(n[i]>=hi);most+=(n[i]+poss[i]>=hi);}if(least>target||most<target)return false;}
 Qdone[wi]=1;for(auto p:opts){for(int i:p->v)n[i]++;for(int i:p->t)useT[i]++;bool done=rec(rem-1,chosen+1,skipped);for(int i:p->v)n[i]--;for(int i:p->t)useT[i]--;if(done){Qdone[wi]=0;return true;}}
 if(wskip&&rec(rem-1,chosen,skipped|(U(1)<<wi))){Qdone[wi]=0;return true;}Qdone[wi]=0;return false;}
bool solve(){int f=0,z=0;B.clear();for(int i=0;i<12;i++)for(int j=i+1;j<12;j++){
  if(A[i]>>j&1)idx[i][j]=f++;else{idx[i][j]=--z;B.push_back({i,j,{}});}}
 assert(f==s);for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)for(int k=j+1;k<12;k++)for(int l=k+1;l<12;l++){
 int es[]={idx[i][j],idx[i][k],idx[i][l],idx[j][k],idx[j][l],idx[k][l]};int neg=0,ii=0,ne=-1;Opt o;for(int e:es)if(e<0){neg++;ne=-e-1;}else if(ii<5)o.v[ii++]=e;
 if(neg!=1)continue;o.t[0]=tri[i][j][k];o.t[1]=tri[i][j][l];o.t[2]=tri[i][k][l];o.t[3]=tri[j][k][l];B[ne].o.push_back(o);}
 bN=B.size();return rec(bN,0,0);}
int main(int ac,char**av){m=atoi(av[1]);s=atoi(av[2]);g=61-s-m;mn=5;for(int i=1;i<=5;i++){hh[i]=atoi(av[i+2]);if(hh[i]){mx=i;mn=min(mn,i);}}
 int a=0;for(int i=0;i<12;i++)for(int j=i+1;j<12;j++)for(int k=j+1;k<12;k++)tri[i][j][k]=a++;
 string l;int survived=0;while(getline(cin,l)){istringstream p(l);string s;p>>s;if(s!="H")continue;for(int&i:A)p>>i;all++;if(solve()){cout<<l<<"\n";survived++;}}
 cerr<<"hosts "<<all<<" exact nodes "<<visited<<" survivors "<<survived<<"\n";return survived?1:0;}
