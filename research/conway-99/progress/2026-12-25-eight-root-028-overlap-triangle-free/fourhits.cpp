#include <iostream>
#include <bit>
#include <array>
#include <algorithm>
#include <vector>
#include <set>
using U8=std::array<int,8>;std::set<U8> each;
using namespace std;
int a[28],Z[4][4][4];vector<int> prevs;
int pop(int v){return __builtin_popcount(v);}
int form(int i,int j,int k,int l){return 1<<i|1<<(4+j)|1<<(8+k)|1<<(12+l);}
long long visits,solutions,yes,total; bool more=false;
bool solve(int t){visits++; if(t==8){solutions++;
 U8 z;for(int i=0;i<8;i++)z[i]=prevs[i];sort(z.begin(),z.end());
 for(int a=0;a<4;a++)for(int b=0;b<4;b++)for(int q=0;q<2;q++){int pair=q?(1<<(4+a)|1<<(12+b)):(1<<a|1<<(8+b)),n=0;for(int v:z)n+=(v&pair)==pair;if(n>2)return false;}
 each.insert(z);return true;}
 int best=100;vector<array<int,4>> opts;
 for(int q=0;q<4;q++)for(int u=0;u<4;u++)for(int v=0;v<4;v++)if(Z[q][u][v]){
 vector<array<int,4>> cur;
 for(int c=0;c<4;c++)for(int d=0;d<4;d++){int i,j,k,l;
 if(q==0){i=u;j=v;k=c;l=d;}else if(q==1){i=u;l=v;k=c;j=d;}else if(q==2){k=u;j=v;i=c;l=d;}else{k=u;l=v;i=c;j=d;}
 if(!Z[0][i][j]||!Z[1][i][l]||!Z[2][k][j]||!Z[3][k][l])continue;int m=form(i,j,k,l);bool ok=true;
 for(auto b:prevs)if(pop(b&m)>2){ok=false;break;} if(ok)cur.push_back({i,j,k,l});}
 if((int)cur.size()<Z[q][u][v])return false;
 if(int(cur.size())<best){best=cur.size();opts=cur;}
 }
 for(auto o:opts){auto [i,j,k,l]=o;prevs.push_back(form(i,j,k,l));
 Z[0][i][j]--;Z[1][i][l]--;Z[2][k][j]--;Z[3][k][l]--;
 bool y=solve(t+1);
 Z[0][i][j]++;Z[1][i][l]++;Z[2][k][j]++;Z[3][k][l]++;prevs.pop_back();if(y&&more)return true;}
 return false;}
int main(int argc,char**argv){
 bool existence=argc>1;
 while(cin>>a[0]){
 for(int t=1;t<28;t++)cin>>a[t];total++;
 for(int q=0;q<4;q++)for(int u=0;u<4;u++)for(int v=0;v<4;v++){int i=(q/2?8:0)+u,j=(q%2?12:4)+v;
 Z[q][u][v]=2-((a[i]>>j)&1)-pop(a[i]&a[j]);}
 each.clear();more=existence;solve(0);
 if(existence){if(!each.empty()){for(int v:a)cout<<v<<' ';cout<<'\n';}}
 else for(auto &z:each){cout<<(total-1);for(int w:z)cout<<' '<<w;cout<<'\n';}
 }
}