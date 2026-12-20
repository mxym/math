#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <vector>
#include <set>
using namespace std;
using U=uint64_t;using V=array<int,7>;using Mat=array<V,7>;int md(int a){a%=3;return a<0?a+3:a;}int B(int p,int n){return __builtin_parity(p&n);}
int rr(vector<vector<int>>&a,int n,vector<int>&piv){int r=0,m=a.size();for(int j=0;j<n;j++){int t=r;while(t<m&&!a[t][j])t++;if(t==m)continue;swap(a[r],a[t]);int v=a[r][j];for(int k=j;k<(int)a[r].size();k++)a[r][k]=a[r][k]*v%3;for(int i=0;i<m;i++)if(i!=r&&a[i][j]){v=3-a[i][j];for(int k=j;k<(int)a[i].size();k++)a[i][k]=(a[i][k]+v*a[r][k])%3;}piv.push_back(j);r++;}return r;}
struct Cou{int m,a,b;array<U,7>add;};
int main(int ac,char**av){if(ac<4)return 2;ifstream fin(av[1]);assert(fin);set<int> filter;if(ac>4){int s;ifstream ff(av[4]);assert(ff);while(ff>>s)filter.insert(s);}int lo=atoi(av[2]),hi=atoi(av[3]),geo=-1,weight,pp[7][2],M[14],tr[14]{},c=0,jj=0,p[14]{},n[14]{},label[7]={1,2,3,4,5,6,7};
unsigned msk=2908840579u;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int k=j+1;k<7;k++,c++)if(msk>>c&1)tr[jj++]=(1<<i)|(1<<j)|(1<<k);
vector<vector<int>> T(7,vector<int>(14));for(int i=0;i<7;i++)for(int j=0;j<14;j++)T[i][j]=(tr[j]>>i)&1;vector<int>I,J;assert(rr(T,14,I)==6);for(int j=0;j<14;j++)if(find(I.begin(),I.end(),j)==I.end())J.push_back(j);assert(J.size()==8);int X[14][7]{};
for(int j=0;j<7;j++){X[J[j]][j]=1;for(int a=0;a<6;a++)X[I[a]][j]=md(-T[a][J[j]]);} // omitted eighth free column is replaced by the everywhere-one radical
long long totalvis[8]{},failr[8]{},faild[8]{},complete=0,pass=0;int disc2=0;
while(fin>>weight){++geo;for(auto&z:pp)for(int &j:z)fin>>j;for(int &j:M)fin>>j;if(geo<lo||geo>=hi||(!filter.empty()&&!filter.count(geo)))continue;
 do{
  if(label[0]!=1||label[1]!=2||!(label[2]==3||label[2]==4)||(label[2]==3&&label[3]!=4))continue;
  for(int g=0;g<7;g++)for(int i:pp[g])p[i]=label[g];vector<Cou> allowed[8];
  for(int k=1;k<=7;k++)for(int i=0;i<14;i++)for(int j=i+1;j<14;j++){
   if(__builtin_popcount(tr[i]&tr[j])+(M[i]==j)+(p[i]==p[j])>=2)continue;
   if((p[i]==p[M[i]]&&B(p[i],k))||(p[j]==p[M[j]]&&B(p[j],k)))continue;
   if(p[i]==p[j]&&B(p[i],k))continue;if(M[i]==j&&(B(p[i],k)||B(p[j],k)))continue;
   allowed[k].push_back({(1<<i)|(1<<j),i,j,{}});
  }
  int ord[7]={1,2,3,4,5,6,7};stable_sort(ord,ord+7,[&](int i,int j){return allowed[i].size()<allowed[j].size();});int base=ord[6];int Q[8][7]{};
  for(int k=1;k<=7;k++)for(int j=0;j<7;j++){for(int i=0;i<14;i++)if(B(p[i],k))Q[k][j]+=X[i][j];Q[k][j]%=3;}
  // Choose an invertible change of coordinates C so all unassigned q-q_base are supported on their first suffixRank axes.
  vector<vector<int>>rows;int suffix[8]{};auto insert=[&](vector<int>v){auto A=rows;A.push_back(v);vector<int>o;int d=rr(A,7,o);if(d>(int)rows.size())rows.push_back(v);};
  for(int k=5;k>=0;k--){vector<int>v(7);for(int a=0;a<7;a++)v[a]=md(Q[ord[k]][a]-Q[base][a]);insert(v);suffix[k]=rows.size();}
  for(int a=0;a<7;a++){vector<int>v(7);v[a]=1;insert(v);}assert(rows.size()==7);for(int a=0;a<7;a++){rows[a].resize(14);rows[a][7+a]=1;}vector<int>zz;assert(rr(rows,7,zz)==7);
  int Y[14][7]{},qq[8][7]{};for(int i=0;i<14;i++)for(int a=0;a<7;a++){for(int j=0;j<7;j++)Y[i][a]+=X[i][j]*rows[j][7+a];Y[i][a]%=3;}
  for(int k=1;k<=7;k++)for(int a=0;a<7;a++){for(int j=0;j<7;j++)qq[k][a]+=Q[k][j]*rows[j][7+a];qq[k][a]%=3;}
  array<U,7>acc{};int sums[7]{};for(int a=0;a<7;a++)for(int i=0;i<14;i++)sums[a]+=Y[i][a];
  for(int a=0;a<7;a++)for(int b=0;b<7;b++){int v=sums[a]*sums[b]-sums[a]*qq[base][b]-qq[base][a]*sums[b];for(int i=0;i<14;i++)v-=Y[i][a]*Y[M[i]][b];acc[a]|=U(md(v))<<(8*b);}
  for(int k=0;k<6;k++)for(auto &z:allowed[ord[k]])for(int a=0;a<7;a++)for(int b=0;b<7;b++){
   int x=-(Y[z.a][a]+Y[z.b][a])*(qq[ord[k]][b]-qq[base][b])-(Y[z.a][b]+Y[z.b][b])*(qq[ord[k]][a]-qq[base][a]);z.add[a]|=U(md(x))<<(8*b);
  }
  struct Gate{int r,d;};static array<unsigned short,65536>lut=[](){array<unsigned short,65536>v{};for(int i=0;i<65536;i++){int a=(i&255)%3,b=(i>>8)%3;v[i]=(a==1)+2*(b==1)+256*(a==2)+512*(b==2);}return v;}();
  auto gate=[&](int first){unsigned char P[7],N[7];int id[3],rank=0;
   for(int i=first;i<7;i++){U v=acc[i];unsigned t=lut[v&65535]|(lut[(v>>16)&65535]<<2)|(lut[(v>>32)&65535]<<4)|(lut[(v>>48)&65535]<<6);P[i]=t;N[i]=t>>8;}
   for(int j=first;j<7;j++){unsigned b=1u<<j;int i=first+rank;while(i<7&&!((P[i]|N[i])&b))++i;if(i==7)continue;if(rank==3)return Gate{4,0};
    swap(P[i],P[first+rank]);swap(N[i],N[first+rank]);if(N[first+rank]&b)swap(P[first+rank],N[first+rank]);
    for(int h=first+rank+1;h<7;h++)if((P[h]|N[h])&b){unsigned a=P[h],f=N[h],c=P[first+rank],e=N[first+rank];if(a&b)swap(c,e);unsigned l=~(a|f),r=~(c|e);P[h]=(a&r)|(l&c)|(f&e);N[h]=(f&r)|(l&e)|(a&c);}
    id[rank++]=j;
   }int d=1;if(rank==3){int a=id[0],b=id[1],c=id[2];auto s=[&](int i,int j){return int((acc[i]>>(8*j))&255)%3;};d=md(s(a,a)*(s(b,b)*s(c,c)-s(b,c)*s(c,b))-s(a,b)*(s(b,a)*s(c,c)-s(b,c)*s(c,a))+s(a,c)*(s(b,a)*s(c,b)-s(b,b)*s(c,a)));assert(d);}return Gate{rank,d};
  };
  bool baseOK[1<<14]{};for(auto&z:allowed[base])baseOK[z.m]=1;
  auto walk=[&](auto&& self,int k,int used)->void{++totalvis[k];if(k==6&&!baseOK[16383^used])return;
   if(k>0 || suffix[k]<=4){auto g=gate(suffix[k]);if(g.r>3){failr[k]++;return;}if(g.r==3&&g.d==2){faild[k]++;return;}if(k==6){int pair=16383^used;while(pair){int i=__builtin_ctz(pair);pair&=pair-1;n[i]=base;}pass++;cout<<"PASS "<<geo<<" 0 "<<g.r<<" "<<g.d<<" p";for(int x:p)cout<<" "<<x;cout<<" n";for(int x:n)cout<<" "<<x;cout<<'\n';return;}}
   for(auto&z:allowed[ord[k]])if(!(z.m&used)){n[z.a]=n[z.b]=ord[k];for(int a=0;a<7;a++)acc[a]+=z.add[a];self(self,k+1,used|z.m);for(int a=0;a<7;a++)acc[a]-=z.add[a];}
  };walk(walk,0,0);
 }while(next_permutation(label,label+7));
 cout<<"geometry finished "<<geo<<" 0 cumulative pass "<<pass<<endl;
}cout<<"FINAL pass "<<pass<<" nodes";for(auto q:totalvis)cout<<" "<<q;cout<<" reject-rank";for(auto q:failr)cout<<" "<<q;cout<<" reject-disc";for(auto q:faild)cout<<" "<<q;cout<<endl;}


