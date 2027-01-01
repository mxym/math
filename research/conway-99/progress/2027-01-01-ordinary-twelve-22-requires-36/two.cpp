#include <algorithm>
#include <array>
#include <cstdio>
#include <cstring>
#include <vector>
using namespace std;using U=unsigned;int pc(int x){return __builtin_popcount((U)x);}int at(int x){return __builtin_ctz((U)x);}
int H[10],tri[1024][4],PE[100],Tused[1024],go=0;vector<int>opts[18];struct Chart{int F,A;array<int,6> sig,v;};vector<Chart>chs[2];long long counts[2][8],visits;bool extra;int sel[12];
bool dfs(int R,int n){visits++;if(!n)return true;int best=-1,bn=100;for(int a=R;a;a&=a-1){int j=at(a),ns=0;for(auto b:opts[j]){auto& t=tri[b];if(!(Tused[t[0]]|Tused[t[1]]|Tused[t[2]]|Tused[t[3]]))ns++;}if(!ns){R^=1<<j;continue;}if(ns<bn){bn=ns;best=j;}}if(pc(R)<n)return false;
 R^=1<<best;
 for(auto b:opts[best]){auto&t=tri[b];if(Tused[t[0]]|Tused[t[1]]|Tused[t[2]]|Tused[t[3]])continue;for(int a:t)Tused[a]++;sel[n-1]=b;bool ok=dfs(R,n-1);for(int a:t)Tused[a]--;if(ok)return true;}
 return pc(R)>=n&&dfs(R,n);
}
void match(Chart&c,const vector<int>&es,int k,int avail,int m){
 if(k==6){chs[m].push_back(c);return;}
 if(es[k]==c.A){c.sig[k]=0;c.v[k]=-1;match(c,es,k+1,avail,m);return;}
 for(int a=avail;a;a&=a-1){int x=at(a);
  if((H[x]&es[k])!=es[k])continue;c.sig[k]=(1<<x)|es[k];c.v[k]=x;match(c,es,k+1,avail^(1<<x),m);
 }
}
void charts(){
 chs[0].clear();chs[1].clear();
 for(int F=0;F<1024;F++)if(pc(F)==4){bool cl=true;vector<int>es;
  for(int a=F;a;a&=a-1){int x=at(a),b=a^(1<<x);if((b&H[x])!=b){cl=false;break;}for(;b;b&=b-1)es.push_back((1<<x)|(1<<at(b)));}
  if(!cl)continue;Chart c;c.F=F;c.A=0;match(c,es,0,1023^F,0);
  for(auto e:es){c.A=e;match(c,es,0,1023^F,1);}
 }
}
void init(char*s){
 memset(H,0,sizeof(H));int k=0,l=0;for(int j=1;j<10;j++)for(int i=0;i<j;i++,k++){if((s[1+k/6]-63)>>(5-k%6)&1){H[i]|=1<<j;H[j]|=1<<i;}else PE[10*i+j]=l++;}
 for(auto&v:opts)v.clear();
 for(int b=0;b<1024;b++)if(pc(b)==4){int m=0,e=0,t=0;
  for(int a=b;a;a&=a-1){int x=at(a);tri[b][t++]=b^(1<<x);
   for(int c=(a^(1<<x))&~H[x];c;c&=c-1){m++;e=PE[10*x+at(c)];}}
  if(m==1)opts[e].push_back(b);
 }
 charts();
}
bool run(int typ){
 auto&v=chs[typ];if(v.size()<2)return false;counts[typ][1]++;
 for(size_t i=0;i<v.size();i++){
  auto&c=v[i];for(int s:c.sig)if(s)Tused[s]++;
  for(size_t j=i+1;j<v.size();j++){auto&d=v[j];if(d.A!=c.A)continue;
   bool bad=false;for(int s:d.sig)if(s&&Tused[s])bad=true;if(bad)continue;counts[typ][2]++;
   for(int s:d.sig)if(s)Tused[s]++;
   if(dfs((1<<18)-1,10+typ)){
    counts[typ][3]++;if(counts[typ][3]<=1){printf("model type%d F=%x,%x A=%x ",typ,c.F,d.F,c.A);for(int k=0;k<10+typ;k++)printf("%x ",sel[k]);puts("");fflush(stdout);}
    for(int s:d.sig)if(s)Tused[s]--;for(int s:c.sig)if(s)Tused[s]--;return true;
   }
   for(int s:d.sig)if(s)Tused[s]--;
  }
  for(int s:c.sig)if(s)Tused[s]--;
 }
 return false;
}
int main(){int T,p;char s[50];while(scanf("%d%d%49s",&T,&p,s)==3){init(s);counts[0][0]++;run(0);if(p){counts[1][0]++;run(1);}}
 for(int t=0;t<=1;t++){printf("role %d",t);for(int j=0;j<4;j++)printf(" %lld",counts[t][j]);puts("");}printf("visits %lld\n",visits);return (counts[0][3] || counts[1][3] || !counts[0][0] || !counts[1][0]);
}
