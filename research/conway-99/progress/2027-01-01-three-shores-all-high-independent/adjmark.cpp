#include <bits/stdc++.h>
using namespace std;using U=uint64_t;U bit(int i){return 1ULL<<i;}int pc(U a){return __builtin_popcountll(a);}int at(U a){return __builtin_ctzll(a);}
const U D=127ULL<<21,B=2047ULL<<28;int n,r,ex,nMark,src,par,nn,deg[42],mk[10],rr[42],M[42][42],R[10][10];U g[42],markMask;
#define DB D
#include "max-bbp.h"
#include "anchorB.h"
int ban[11];
#include "bddue.h"
struct Bank{int a[11];vector<int> rare;};vector<Bank> banks;
void addbank(vector<int> l){Bank b;b.rare=l;int t=99-n-(int)l.size();for(int i=0;i<nMark;i++){int k=R[i][i];for(int m:l)k-=m>>i&1;if(k<0)return;b.a[i]=k;t-=k;}if(t<0)return;b.a[nMark]=t;banks.push_back(b);}
void make(){banks.clear();vector<int>pairs;for(int i=0;i<nMark;i++)for(int j=0;j<i;j++)for(int k=0;k<R[i][j];k++)pairs.push_back((1<<i)+(1<<j));
 if(pairs.size()>3)return;addbank(pairs);if(pairs.size()==3){int t=pairs[0]|pairs[1]|pairs[2];if(pc(t)==3&&pc(t&127)<=1&&pairs[0]!=pairs[1]&&pairs[0]!=pairs[2]&&pairs[1]!=pairs[2])addbank({t});}}
int pack(U v){return int((v&D)>>21) | (int(v>>39)<<7);}
bool one(int i,U v,const Bank& b){
 int avail=14-pc(v);if(avail<0)return false;int a[10],m=pack(v);
 for(int j=0;j<nMark;j++){int k=mk[j];a[j]=(i==k?14:2-int(v>>k&1))-pc(g[k]&v);if(a[j]<0)return false;}
 // Class of unrevealed rows: named marked stations have precise binary column, including their own.
 int own=i>=21&&i<=27?1<<(i-21):i>=39?1<<(i-32):0;
 for(int mask=0;mask<(1<<(int)b.rare.size());mask++){
  int k=avail,need[10];copy(a,a+nMark,need);bool ok=true;
  for(int j=0;j<(int)b.rare.size();j++){
    int t=b.rare[j],yes=mask>>j&1;if(pc(t&m)+yes>2||(own&&yes!=bool(t&own))){ok=false;break;}
    k-=yes;for(int w=t;w&&yes;w&=w-1)need[at(w)]--;}
  for(int j=0;j<nMark&&ok;j++){
   int h=need[j];if(h<0||h>b.a[j]||(own&&h!=(bool(own>>j&1)?b.a[j]:0)))ok=false;k-=h;}
  if(ok&&k>=0&&k<=b.a[nMark]&&(!own||k==0))return true;
 }return false;
}
#include "mrowbank.h"
vector<int> opts[11];long long st[7]={};bool options(const Bank&b){
 for(int i=0;i<n;i++)if((i<28||i>=39)&&!one(i,g[i],b))return false;
 for(int bi=0;bi<11;bi++){int i=bi+28;opts[bi].clear();int k=pc(g[i]&D);for(int s=0;s<2048;s++)if(!(s>>bi&1)&&pc(s)==k){
 U v=(g[i]&~B)|(U(s)<<28);bool ok=true;for(int j=0;j<n;j++)if(j!=i&&pc(v&g[j])+int(v>>j&1)>2){ok=false;break;}
 if(ok&&one(i,v,b))opts[bi].push_back(s);}if(opts[bi].empty())return false;}
 return true;}
bool flow(const Bank&b){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
 int d=2+12*(i==j)-int(g[i]>>j&1)-pc(g[i]&g[j]);if(d<0)return false;M[i][j]=d;}
 for(int i=0;i<n;i++){int d=M[i][i],sig=14*d,tau=12*d+2*d*d,diag=0;
 for(int j=0;j<n;j++){int z=2*M[j][j]-M[i][j];for(U x=g[i];x;x&=x-1)z-=M[at(x)][j];if(z<0)return false;if(i==j)diag=z;sig-=M[i][j];tau-=M[i][j]*M[i][j];}
 tau-=diag;int b2=(tau-sig)/2,b1=2*sig-tau;if((tau-sig)%2||b2<0||diag>b1||diag>d||99-n-b1-b2<0)return false;}
 return true;}
int other;bool gotOne;void dfs(int done,int*selected,const Bank&b){
 int must[11]={},forb[11]={};int count=pc(done);if((count%2==0||count==11)&&(!bp.ok(done)||!biprop(done,must,forb)))return; if(done==2047){st[3]++;if(flow(b)&&feasibleMarks(b,true)){st[4]++;gotOne=true;cout<<src<<" "<<par<<" "<<other;for(int i=0;i<n;i++)cout<<" "<<g[i];cout<<"\n";}return;}
 int tar=-1;vector<int>ls;
 for(int i=0;i<11;i++)if(!(done>>i&1)){int need=0;for(int j=0;j<11;j++)if(done>>j&1&&selected[j]>>i&1)need|=1<<j;vector<int> q;for(int s:opts[i])if((s&done)==need&&(s&must[i])==must[i]&&!(s&forb[i]))q.push_back(s);if(q.empty())return;if(tar<0||q.size()<ls.size())tar=i,ls=std::move(q);}
 for(int s:ls){U old[11];copy(g+28,g+39,old);g[28+tar]=(g[28+tar]&~B)|(U(s)<<28);for(int i=0;i<11;i++)if(s>>i&1)g[28+i]|=bit(28+tar);selected[tar]=s;
 // Completed B rows can be tested for mutual codegree already; partial rows may be unsymmetric.
 bool ok=true;for(int j=0;j<11;j++)if(done>>j&1&&pc(g[28+j]&g[28+tar])+int(s>>j&1)>2)ok=false;
 if(ok)dfs(done|(1<<tar),selected,b);copy(old,old+11,g+28);}
}
int main(){while(cin>>src>>par>>other){r=2;n=39+r;nMark=7+r;for(int i=0;i<39;i++)cin>>g[i];for(int j=0;j<r;j++){U v;cin>>v;g[39+j]=v;for(U t=v;t;t&=t-1)g[at(t)]|=bit(39+j);}
 g[39]|=bit(40);g[40]|=bit(39);for(int j=0;j<nMark;j++)mk[j]=j<7?21+j:32+j;
 bool ok=true;for(int i=0;i<nMark;i++)for(int j=0;j<nMark;j++){int a=mk[i],c=mk[j];R[i][j]=(a==c?14:2-int(g[a]>>c&1))-pc(g[a]&g[c]);if(R[i][j]<0)ok=false;}
 st[0]++;if(!ok)continue;assert(r==RCNT);bp.prepare();if(!anchorB())continue;make();if(banks.empty())continue;assert(banks.size()==1&&(other?banks[0].rare==vector<int>{other}:banks[0].rare.size()<=1));st[1]++;gotOne=false;for(auto&b:banks)if(feasibleMarks(b,false)&&options(b)){int sel[11]={};st[2]++;dfs(0,sel,b);}if(gotOne)st[5]++;}
 cerr<<"END";for(auto s:st)cerr<<" "<<s;cerr<<"\n";}

