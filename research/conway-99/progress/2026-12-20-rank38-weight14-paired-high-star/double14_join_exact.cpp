#include<cstdio>
#include<array>
#include<vector>
#include<algorithm>
#include<cassert>
#include<cstdint>
using namespace std;
using M=array<int,8>;using U=uint64_t;
static const int es[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}};
int sup(int i){return i<4?i+1:5+(i-4)/2;}
unsigned pc(U b){return __builtin_popcountll(b);}
void link(U *G,int i,int j){G[i]|=1ull<<j;G[j]|=1ull<<i;}
bool ok(U *G,int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)
 if(pc(G[i]&G[j])+((G[i]>>j)&1)>2)return false;return true;}
void match(M p,vector<M>&C){int i=0;while(i<8&&p[i]>=0)i++;if(i==8){C.push_back(p);return;}for(int j=i+1;j<8;j++)if(p[j]<0 && sup(i)!=sup(j)){p[i]=j;p[j]=i;match(p,C);p[i]=p[j]=-1;}}

using E=array<int,2>; static const E H[7]={{1,4},{1,5},{2,3},{2,6},{3,5},{4,6},{5,6}};int hits[31][31];U bad[31];int A[4]={0,1,2,3};

#include<functional>
#include<cstdlib>
int p[7],adj[7],cm[7][7],initial[31][31];U G[38]{},Sbase[7],chosen[7];
int numchoices[7];vector<U> L[7];int orderd[7];unsigned long long nodes=0,term=0,trtest=0;int sl=99;
bool hall(int row[7],int col[7]){
 int su=0,sv=0;for(int i=0;i<7;i++){if(row[i]<0||col[i]<0)return false;su+=row[i];sv+=col[i];}if(su!=sv)return false;
 for(int mask=1;mask<128;mask++){int r=0,t[7]={};for(int j=0;j<7;j++)if(mask&(1<<j)){r+=row[j];for(int k=0;k<7;k++)t[k]+=(cm[j][k]>0);}int bound=0;for(int k=0;k<7;k++)bound+=min(t[k],col[k]);if(r>bound)return false;}return true;
}
int jid,nout=0;FILE*dump;bool finish(){trtest++;
 for(int i=14;i<38;i++){int row[7],col[7];for(int k=0;k<7;k++){row[k]=2-int((G[i]>>k)&1)-int(pc(G[i]&G[k]));col[k]=2-int((G[i]>>(7+k))&1)-int(pc(G[i]&G[7+k]));}if(!hall(row,col))return false;}
 nout++;fprintf(dump,"%d",jid);for(int i=0;i<38;i++)fprintf(dump," %llx",(unsigned long long)G[i]);fprintf(dump,"\n");return false;
}
bool rec(int n,int used,int two){
 nodes++;
 if(n==7){term++;return finish();}
 int i=orderd[n];U di=1ull<<(31+i);
 for(U m:L[i]){
  bool ok=1;int two2=two;
  for(int j=0;j<n;j++){int f=orderd[j];U inter=m&chosen[f];
   if(pc(inter)+pc(adj[i]&adj[f])+((adj[i]>>f)&1)>2){ok=0;break;}}
  if(!ok)continue;
  for(U s=m;s;s&=s-1){int k=__builtin_ctzll(s);
   if(k>=14){int num=pc(G[k]>>31);two2+=num;}
   for(U rest=s&(s-1);rest;rest&=rest-1){int j=__builtin_ctzll(rest);
    if(pc(G[k]&G[j])+((G[k]>>j)&1)>=2){ok=0;break;}}if(!ok)break;
  }
  if(!ok||two2>sl)continue;
  G[31+i]=m|(U(adj[i])<<31);
  for(U m2=m;m2;m2&=m2-1)G[__builtin_ctzll(m2)]|=di;
  for(int j=0;j<=n&&ok;j++){int f=orderd[j];for(int x=0;x<31;x++){
   if(pc(G[31+f]&G[x])+((G[31+f]>>x)&1)>2){ok=0;break;}}}
  chosen[i]=m;bool ans=ok&&rec(n+1,used|1<<i,two2);
  for(U m2=m;m2;m2&=m2-1)G[__builtin_ctzll(m2)]^=di;
  G[31+i]=0;chosen[i]=0;if(ans)return true;
 }
 return false;
}
int main(int argc,char**argv){assert(argc>=2);int tgt=atoi(argv[1]),lo=argc>2?atoi(argv[2]):0,hi=argc>3?atoi(argv[3]):999999;FILE*tab=fopen("double14-accepted.tsv","r");assert(tab);
 int id0=0,sz;
 while(fscanf(tab,"%d",p)==1){for(int i=1;i<7;i++)assert(fscanf(tab,"%d",p+i)==1);for(int i=0;i<7;i++)assert(fscanf(tab,"%d",adj+i)==1);assert(fscanf(tab,"%d",&sz)==1);if(id0++==tgt)break;}
 int e=0,ell=0;for(int v:adj){int d=pc(v);e+=d;ell+=d*(d-1)/2;}e/=2;sl=11-3*e-ell;
 M nul;nul.fill(-1);vector<M>C;match(nul,C);FILE*f=fopen("double14-tail31s.tsv","r");assert(f);array<array<int,4>,24>D{};int kw=0;do{copy(A,A+4,D[kw++].begin());}while(next_permutation(A,A+4));
 char name[128];sprintf(name,"double14-full38-%d-%d.tsv",tgt,lo);dump=fopen(name,"w");assert(dump);int a,b,c,ww,id=0,scope=0;unsigned long long pass=0,all=0,flow=0,nonempty=0;
 while(fscanf(f,"%d%d%d%d",&a,&b,&c,&ww)==4){
  if(id++<lo)continue;if(id>hi)break;jid=id-1;nout=0;scope++;
  fill(G,G+38,0);for(auto edge:es){link(G,edge[0],edge[1]);link(G,7+edge[0],7+edge[1]);}link(G,0,7);link(G,0,14);link(G,7,14);
  for(int j=0;j<8;j++){link(G,15+j,0);link(G,15+j,7+sup(j));link(G,23+j,7);link(G,23+j,sup(j));if(C[a][j]>j)link(G,15+j,15+C[a][j]);if(C[b][j]>j)link(G,23+j,23+C[b][j]);}
  for(int j=0;j<4;j++)link(G,19+j,27+D[c][j]);for(int j=0;j<31;j++){bad[j]=0;for(int k=0;k<31;k++){initial[j][k]=2-((G[j]>>k)&1)-pc(G[j]&G[k]);if(j!=k&&initial[j][k]==0)bad[j]|=1ull<<k;}}
  for(int i=0;i<7;i++)for(int j=0;j<7;j++)cm[i][j]=initial[i][7+j];
  bool any=1;for(int i=0;i<7;i++){int j=p[i];for(int q:H[i])for(int w:H[j]){assert(cm[q][w]>0);cm[q][w]--;}
   L[i].clear();U s0=(1ull<<H[i][0])|(1ull<<H[i][1])|(1ull<<(7+H[j][0]))|(1ull<<(7+H[j][1]));Sbase[i]=s0;
   for(int t=0;t<2;t++){int rl=2-pc(s0&G[0])-t,rr=2-pc(s0&G[7])-t;if(min(rl,rr)<0)continue;
    for(int x=0;x<256;x++)if(pc(x)==rl)for(int y=0;y<256;y++)if(pc(y)==rr){U m=s0|(U(t)<<14)|(U(x)<<15)|(U(y)<<23);bool okk=1;for(U z=m;z;z&=z-1)if(bad[__builtin_ctzll(z)]&m){okk=0;break;}if(!okk)continue;
      for(int k=0;k<31;k++)if(pc(m&G[k])+((m>>k)&1)>2){okk=0;break;}
      if(okk)L[i].push_back(m);
   }}
   orderd[i]=i;any&=!L[i].empty();
  }
  all+=ww;if(any){sort(orderd,orderd+7,[](int i,int j){return L[i].size()<L[j].size();});nonempty++;rec(0,0,0);if(nout){pass++;flow+=ww;}} printf("chart %d %d %llu %llu\n",jid,nout,nodes,term);fflush(stdout);
 }
 printf("%d scope %d all %llu nonempty %llu pass %llu labelledpass %llu nodes %llu term %llu hall %llu\n",tgt,scope,all,nonempty,pass,flow,nodes,term,trtest);
}
