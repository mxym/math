#include <array>
#include <cstdio>
#include <cstdlib>
#include <utility>
#include <algorithm>
using namespace std;
using Mat=array<array<int,11>,11>;
Mat G; pair<int,int> edges[55];int ns,best;long long cnt,admit;int rankhist[7];
void test(){
 ++cnt;Mat a=G;int r=0;
 static const int iv[7]={0,1,4,5,2,3,6};
 for(int j=0;j<11;++j){int t=r;while(t<11&&!a[t][j])++t;if(t==11)continue;
  swap(a[t],a[r]);for(int i=r+1;i<11;++i)if(a[i][j]){
   int h=(7-a[i][j])*iv[a[r][j]]%7;
   for(int k=j;k<11;++k)a[i][k]=(a[i][k]+a[r][k]*h)%7;
  }if(++r>6)return;
 }
 ++admit;++rankhist[r];
 int cap=1;for(int j=0;j<(6-r)/2;j++)cap*=7;
 int total=0;
 for(int i=0;i<11;i++){
  bool first=true;for(int j=0;j<i;j++)if(G[i]==G[j])first=false;
  if(!first)continue;
  int n=0;for(int j=i;j<11;j++)n+=G[i]==G[j];int v=n/cap;total+=cap*v*(v-1)/2+v*(n%cap);
 }
 best=min(best,total);
}
void rec(int idx,int n2,int n3){
 if(!n2&&!n3){test();return;}
 for(int i=idx;i<ns;++i){auto [p,q]=edges[i];if(n2){G[p][q]=G[q][p]=2;rec(i+1,n2-1,n3);}if(n3){G[p][q]=G[q][p]=3;rec(i+1,n2,n3-1);}G[p][q]=G[q][p]=4;}
}

int main(){for(int e7=1;e7<=2;e7++)for(int tt=0;tt<e7;++tt){
 for(auto&v:G)v.fill(4);G[0][1]=G[1][0]=0;
 if(e7==2){int x=tt?2:0,y=tt?3:2;G[x][y]=G[y][x]=0;}
 ns=0;for(int i=0;i<11;i++)for(int j=i+1;j<11;j++)if(G[i][j])edges[ns++]={i,j};
 for(int e2=0;2*e2<=3*e7-2;e2++)for(int e3=0;e3+2*e2<=3*e7-2;++e3){
  admit=cnt=0;best=1000;fill(rankhist,rankhist+7,0);
  rec(0,e2,e3);
  printf("%d %d %d %d %lld %lld %d\n",e7,tt,e2,e3,cnt,admit,best);
 }
}}

