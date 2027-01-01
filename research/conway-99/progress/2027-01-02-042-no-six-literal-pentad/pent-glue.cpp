// Enumerate physical labelled triangle incidences; no ambient symmetry assumed.
#include <bits/stdc++.h>
using namespace std;using U=unsigned long long;const int V=5;
struct T{int e,a[3],p[3][3];}; vector<T> ts;
int uv[10][2],pos[5],pm[6][3];int active[5],reps[5],word[5];int N;U G[33];long long count0[10],nl[10],sig[10];map<int,int>stats;bool save;
int pc(U v){return __builtin_popcountll(v);}
bool check(){
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])>2-int(G[i]>>j&1))return false;
 return true;
}
void note(int a,int b){G[a]|=1ULL<<b;G[b]|=1ULL<<a;}
void core(int n){
 N=15+3*n;fill(G,G+N,0);
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(i/3==j/3)note(i,j);
 for(int i=0;i<n;i++){auto&t=ts[i];
 for(int k=0;k<3;k++)for(int v=0;v<3;v++)note(15+3*i+v,3*t.a[k]+t.p[k][v]);
 for(int j=0;j<i;j++){
 auto&u=ts[j];if(uv[t.e][0]==uv[u.e][0]||uv[t.e][0]==uv[u.e][1]||uv[t.e][1]==uv[u.e][0]||uv[t.e][1]==uv[u.e][1])continue;
 for(int k=0;k<3;k++)for(int l=0;l<3;l++)if(t.a[k]==u.a[l])for(int v=0;v<3;v++)for(int w=0;w<3;w++)if(t.p[k][v]==u.p[l][w])note(15+3*i+v,15+3*j+w);
 }}
}
void label(int n);
void step(int n,int k,int fixed){
 auto&t=ts[n];
 if(k==3){
  ++count0[n];core(n+1);if(check()){++nl[n];label(n+1);}return;
 }
 const int i=t.a[k];if(active[i]){for(int j=0;j<(k==fixed?1:6);j++){memcpy(t.p[k],pm[j],3*sizeof(int));step(n,k+1,fixed);}}
 else{memcpy(t.p[k],pm[0],3*sizeof(int));active[i]=1;step(n,k+1,fixed);active[i]=0;}
}
#ifndef SUPPORT_ONLY
int main(int argc,char**av){
 int a[3]={0,1,2};int z=0;do{memcpy(pm[z++],a,3*sizeof(int));}while(next_permutation(a,a+3));
 int ctr=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){uv[ctr][0]=i;uv[ctr++][1]=j;}
 int mask=argc>1?atoi(av[1]):187;save=(argc>2);
 // Maximum overlap of added triples reduces free gauge assignments late.
 set<int>s;while(ts.size()<__builtin_popcount((unsigned)mask)){int best=-1,rank=-100;T a{};
 for(int i=0;i<10;i++)if(mask>>i&1){bool used=0;for(auto&t:ts)used|=(t.e==i);if(used)continue;
 int sc=0,h=0;T x{};x.e=i;for(int j=0;j<5;j++)if(j!=uv[i][0]&&j!=uv[i][1]){x.a[h++]=j;sc+=s.count(j);}
 if(best<0|| (sc>0&&sc<rank)){best=i;rank=sc;a=x;}
 }ts.push_back(a);for(int x:a.a)s.insert(x);}
 label(0);cerr<<"COUNT ";for(int i=0;i<ts.size();i++)cerr<<count0[i]<<"/"<<nl[i]<<" ";cerr<<"\n";for(auto[x,y]:stats)cerr<<x<<":"<<y<<" ";cerr<<"\n";
}
#endif
void label(int n){
 if(n==ts.size()){if(save){for(auto&t:ts){cout<<t.e;for(int k=0;k<3;k++){int j=0;while(!equal(t.p[k],t.p[k]+3,pm[j]))j++;cout<<j;}}cout<<'\n';}return;}
 int fix=-1;for(int k=0;k<3;k++)if(active[ts[n].a[k]]){fix=k;break;}step(n,0,fix);
}
