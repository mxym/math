// Rebuild; all fixed integer adjacency and codegree tests. e(D)=3 only here.
#include <bits/stdc++.h>
using namespace std;
using T=array<int,7>; using U=uint32_t; int pc(U a){return __builtin_popcount(a);} 
const int E[][2]={{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{1,5},{3,5},{2,6},{4,6},{5,6}};
const int P[][2]={{1,4},{1,5},{2,3},{2,6},{3,5},{4,6},{5,6}};
vector<T> readp(string name){ifstream f(name+"perm.txt");vector<T> u;T a;while(f>>a[0]){for(int i=1;i<7;i++)f>>a[i];u.push_back(a);}return u;}
U A[28];int rem(int i,int j){return 2-((A[i]>>j)&1U)-pc(A[i]&A[j]);}
void add(int i,int j){A[i]|=1U<<j;A[j]|=1U<<i;}
vector<T>M; void makem(T t){int f=-1;for(int i=0;i<7;i++)if(t[i]==-1){f=i;break;}if(f<0){M.push_back(t);return;}for(int j=f+1;j<7;j++)if(t[j]==-1){auto u=t;u[f]=j;u[j]=f;makem(u);}}
int caps[3][7][7], R[7],D[7]; array<int,3> tr[343]; vector<array<int,3>> trip;
long long Cnt[10]; 
int unary(int s[3][7]){
 int to=accumulate(s[0],s[0]+7,0),h=0; for(int i=0;i<7;i++)if(s[0][i])h=i;
 if(!to)return 1;
 for(int j=0;j<7;j++)if(s[1][j]&&caps[0][h][j])for(int k=0;k<7;k++)if(s[2][k]&&caps[1][h][k]&&caps[2][j][k]){
 s[0][h]--;s[1][j]--;s[2][k]--;caps[0][h][j]--;caps[1][h][k]--;caps[2][j][k]--;
 int good=unary(s);s[0][h]++;s[1][j]++;s[2][k]++;caps[0][h][j]++;caps[1][h][k]++;caps[2][j][k]++;if(good)return 1;}
 return 0;
}
int main(int argc,char**v){int be=argc>1?atoi(v[1]):0,en=argc>2?atoi(v[2]):330;auto B=readp("B"),C=readp("C");assert(B.size()==330&&C.size()==1260);for(int i=0;i<7;i++){T m;m.fill(-1);m[i]=i;makem(m);}assert(M.size()==105);
 int ee=argc>3?atoi(v[3]):0;vector<pair<int,int>> es;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)es.emplace_back(i,j);vector<int> graphs;for(int m=0;m<(1<<21);m++)if(pc(m)==ee)graphs.push_back(m);
 for(int b=be;b<en;b++)for(int c=0;c<(int)C.size();c++){Cnt[0]++;memset(A,0,sizeof(A));for(int l=0;l<3;l++)for(auto e:E)add(7*l+e[0],7*l+e[1]);add(0,7);add(0,14);add(7,14);
 for(int i=0;i<7;i++){R[i]=0;int r[]={i,B[b][i],C[c][i]};for(int l=0;l<3;l++)for(int u:P[r[l]]){add(i+21,7*l+u);R[i]+=u<=4;}}
 bool ok=true;for(int i=0;i<28&&ok;i++)for(int j=0;j<i;j++)if(rem(i,j)<0){ok=false;break;}if(!ok)continue;Cnt[1]++;
 for(int i=0;i<7;i++)for(int j=0;j<7;j++){caps[0][i][j]=rem(i,j+7);caps[1][i][j]=rem(i,j+14);caps[2][i][j]=rem(i+7,j+14);}
 for(auto em:graphs){ok=true;int deg[7]={};for(int k=0;k<21;k++)if(em>>k&1){auto [i,j]=es[k];if(!rem(21+i,21+j)){ok=false;break;}deg[i]++;deg[j]++;}
 if(!ok)continue;for(int i=0;i<7;i++)if(2*deg[i]>R[i])ok=false;if(!ok)continue;Cnt[2]++;
 for(int k=0;k<21;k++)if(em>>k&1){auto [i,j]=es[k];add(21+i,21+j);}
 int ss[7][3][7];for(int i=0;i<7;i++){for(int j=0;j<i;j++)if(rem(21+i,21+j)<0)ok=false;
 for(int l=0;l<3;l++){int n=0;for(int u=0;u<7;u++){ss[i][l][u]=rem(21+i,7*l+u);n+=ss[i][l][u];if(ss[i][l][u]<0)ok=false;}assert(n==6-2*deg[i]);}}if(ok){Cnt[3]++;for(int i=0;i<7;i++)if(!unary(ss[i])){ok=false;break;}
 if(ok){Cnt[4]++;cout<<b<<" "<<c<<" "<<em<<"\n";}}
 for(int i=0;i<7;i++)A[21+i]&=(1U<<21)-1;
 }}cerr<<"e="<<ee<<" RANGE "<<be<<" "<<en<<": ";for(int i=0;i<5;i++)cerr<<Cnt[i]<<" ";cerr<<"\n";}

