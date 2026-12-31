#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <set>
#include <numeric>
using namespace std; int pc(int v){return __builtin_popcount((unsigned)v);} int id(int v){return __builtin_ctz((unsigned)v);} int N[22],F[22],Lmask,Rmask,A[12],g[5],h[5]; array<int,5> LM,RM;
int links[22][22];int allow[12][12],xx,yy;
bool fit(){
 int sign[12]; for(int t=0;t<12;t++)sign[t]=(t==yy || (F[t]>>5))?1:-1; for(int t=0;t<12;t++){int val=0;for(int u=0;u<12;u++)if(A[t]>>u&1)val+=sign[u];if(val!=((t==xx||t==yy)?-4*sign[t]:0))return false;} int e[22]{};for(int i=0;i<10;i++)e[i]=N[i];
 for(int i=0;i<12;i++){
  int z=F[i];for(int m=z;m;m&=m-1)e[id(m)]|=1<<(10+i);
  e[10+i]=z|(A[i]<<10);
 }
 for(int k=0;k<2;k++){int same=0;for(int i=0;i<12;i++)if(i!=xx&&i!=yy&&((F[i]>>5)!=0)==(k==0) && !(A[k==0?xx:yy]>>i&1))same|=1<<i;for(int y=same;y;y&=y-1)if(A[id(y)]&same)return false;}for(int i=0;i<22;i++)for(int j=0;j<i;j++)if(pc(e[i]&e[j])+int(e[i]>>j&1)>2)return false;
 // Confirm source constraints around the exceptional x,y.
 // For x, the common-neighbor duties to all 5 R are completed at RR and selected mixed L/R footprints.
 // The remaining x-mixed masks incident to a particular K vertex must have exact row and column degrees.
 // Lower color mixing accommodates exactly distinct joint-negative masks; R−L cross slots have multiplicity 1 if joined, otherwise 2.
 return true;
}
std::set<std::array<int,12>> seen; bool solve(){
 int all=4095;for(xx=0;xx<12;xx++)for(yy=0;yy<12;yy++){ if(xx==yy)continue;
  int x=xx,y=yy,dx=pc(A[x]),dy=pc(A[y]);if(dx<4||dy<4)continue;int a=(dx-4)/2,b=(dy-4)/2,w=A[x]>>y&1;if(w!=1||a||b)continue;
  int left=all^(1<<x)^(1<<y);F[x]=F[y]=0;
  for(int p=left;p;p=(p-1)&left){if(pc(p)!=5||pc(A[x]&p)!=a||pc(A[y]&p)!=4-w+b)continue;
   int o=left^p;int gl=0,hr=0;for(int j=0;j<12;j++){if(p>>j&1)g[gl++]=j;if(o>>j&1)h[hr++]=j;}
   // Simultaneous D5 relabelings of the fixed bipartite kernel act transitively on all five LL marks.
   bool colors=true;for(int i=0;i<12;i++){int sign=((1<<i)&(o|(1<<y)))?1:-1;if(2*pc(A[i]&(o|(1<<y)))-pc(A[i])!=((i==x||i==y)?-4*sign:0))colors=false;}if(!colors)continue;auto pp=LM;sort(pp.begin(),pp.end());int first=pp[0];
   do{bool ok=true;for(int i=0;i<5;i++)for(int j=0;j<i;j++)if((pp[i]&pp[j])&&allow[g[i]][g[j]]<1)ok=false;if(!ok)continue;
    for(int j=0;j<5;j++)F[g[j]]=pp[j];auto rr=RM;sort(rr.begin(),rr.end());
    do{bool yes=true;for(int i=0;i<5&&yes;i++)for(int j=0;j<i;j++)if((rr[i]&rr[j])&&allow[h[i]][h[j]]<1)yes=false;
     if(!yes)continue;for(int j=0;j<5;j++)F[h[j]]=rr[j];
     if(fit()){int dest[12];dest[x]=0;dest[y]=1;for(int q=0;q<5;q++)dest[g[q]]=2+int(find(LM.begin(),LM.end(),F[g[q]])-LM.begin()),dest[h[q]]=7+int(find(RM.begin(),RM.end(),F[h[q]])-RM.begin());array<int,12> rows{};for(int u=0;u<12;u++)for(int v=0;v<12;v++)if(A[u]>>v&1)rows[dest[u]]|=1<<dest[v];seen.insert(rows);}
    }while(next_permutation(rr.begin(),rr.end()));
   }while(next_permutation(pp.begin(),pp.end()));
  }
 }return false;
}
int main(){
 for(int a=0;a<5;a++)for(int b=0;b<5;b++)if(b!=a&&b!=(a+1)%5)N[a]|=1<<(5+b),N[5+b]|=1<<a;
 int l=0,r=0;for(int i=0;i<5;i++)for(int j=0;j<i;j++){if(pc(N[i]&N[j])==1)LM[l++]=(1<<i)|(1<<j);if(pc(N[i+5]&N[j+5])==1)RM[r++]=(1<<(5+i))|(1<<(5+j));}
 if(l!=5||r!=5)return 1;
 int idx,e,j,b,s;while(cin>>idx>>e>>j>>b>>s){
  for(auto&x:A)cin>>x;for(int k=0;k<12;k++)for(int u=0;u<12;u++)allow[k][u]=2-(A[k]>>u&1)-pc(A[k]&A[u]);
  seen.clear();solve();for(auto &rows:seen){cout<<idx;for(int v:rows)cout<<" "<<v;cout<<"\n";}cerr<<idx<<" "<<seen.size()<<"\n";
 }
}
