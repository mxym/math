#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
const int n=47,g=9;
U A[n],Q[g];int mask[n],req[n];long long nodes,ans,seen,totc,minc,maxc,neg=0;
int deg(U x){return __builtin_popcountll(x);}
int nxt(U x){return __builtin_ctzll(x);}
#define EACH(i,m) for(U rem##i=(m),i=0;rem##i&&((i=nxt(rem##i)),1);rem##i&=rem##i-1)
int c(int a,int b){return deg(A[a]&A[b])+int((A[a]>>b)&1);}
vector<U> catalog;
void covers(int M,U t){
 if(!M){assert(deg(t)>=2&&deg(t)<=9);catalog.push_back(t);return;}
 EACH(i,Q[nxt(M)])if(!(mask[i]&~M))covers(M^mask[i],t|(1ull<<i));
}
int demand[n][n],cnt[n][n];
int supported(){
 U stop[n];
 for(int x=0;x<n;x++){stop[x]=0;
   for(int y=0;y<n;y++){int d=(x==y?14-deg(A[x]):2-c(x,y));if(d<0){neg++;return -1;}
     demand[x][y]=d;if(!d)stop[x]|=1ull<<y;
     cnt[x][y]=0;
   }
 }
 int N=0;
 for(auto t:catalog){
    bool ok=true;
    EACH(i,t){if(stop[i]&t){ok=false;break;}}
    if(!ok)continue;
    N++;EACH(i,t)EACH(j,t)cnt[i][j]=1;
 }
 totc+=N;minc=min<long long>(minc,N);maxc=max<long long>(maxc,N);
 for(int x=0;x<n;x++)for(int y=0;y<n;y++)if(!cnt[x][y]&&demand[x][y])return 0;
 return 1;
}
bool edge(int x,int y){
 if((mask[y]&~req[x])||(mask[x]&~req[y])||c(x,y)>=2)return false;
 EACH(i,A[x])if(c(i,y)>=2)return false;EACH(i,A[y])if(c(i,x)>=2)return false;return true;
}
void dfs(){
 nodes++;int m=10,I=-1;U B=0;
 for(int i=0;i<n;i++)if(req[i]){
    U P=0;EACH(y,Q[nxt(req[i])])if(edge(i,y))P|=1ull<<y;
    int k=deg(P);if(!k)return;if(k<m){I=i;m=k;B=P;if(m==1)break;}
 }
 if(I<0){
    ans++;
    if(ans==1){for(U v:A)cout<<v<<' ';cout<<'\n';}
    if(supported()>0)seen++;
    return;
 }
 EACH(y,B){
    A[I]^=1ull<<y;A[y]^=1ull<<I;req[I]^=mask[y];req[y]^=mask[I];dfs();
    A[I]^=1ull<<y;A[y]^=1ull<<I;req[I]^=mask[y];req[y]^=mask[I];
 }
}
void testcase(){
 for(int i=0;i<n;i++){
  req[i]=(1<<g)-1-mask[i];
  EACH(j,A[i]){int d=mask[j]&~mask[i];if(d&~req[i])return;req[i]^=d;}
  for(int j=0;j<i;j++)if(c(i,j)>2)return;
 }
 dfs();
}
int main(){
 int t,entries=0,survivors=0;while(cin>>t){
    assert(t==entries++);
    for(auto&v:Q)cin>>v;for(auto&v:mask)cin>>v;for(auto&v:A)cin>>v;
    assert(cin);catalog.clear();covers((1<<g)-1,0);
    nodes=ans=seen=totc=maxc=neg=0;minc=100000;
    testcase();survivors+=seen;
    cerr<<t<<" cat "<<catalog.size()<<" nodes "<<nodes<<" charts "<<ans<<" neg "<<neg<<" support "<<seen<<" traces "<<minc<<" "<<maxc<<" "<<totc<<"\n";
 }
 if(entries!=16||survivors!=0)return 4;
}
