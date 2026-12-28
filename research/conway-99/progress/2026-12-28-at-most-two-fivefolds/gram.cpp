#include <array>
#include <vector>
#include <cstdio>
#include <map>
#include <algorithm>
#include <cassert>
#include <bitset>
#include <numeric>
#include <sstream>
#include <iostream>
#include <string>
using namespace std;
const int MAXD=2048;using Set=bitset<MAXD>;
bool BUDGET=false;
struct St{array<int,5>b;int t,sum;};
int mod(int a){int z=a%7;return z<0?z+7:z;}
constexpr int fixed4=1<<4, soft24=(1<<2)|(1<<4), free0125=1|2|4|32;
map<pair<array<int,5>,int>,vector<St>>cache;
const vector<St>& menu(array<int,5> aa,int c){auto key=make_pair(aa,c);auto it=cache.find(key);if(it!=cache.end())return it->second;
 auto&ret=cache[key];for(int z=0;z<16807;z++){int x=z,ss=0,d=0;St row{};bool ok=true;for(int i=0;i<5;i++){int y=x%7;x/=7;if(!(aa[i]>>y&1)){ok=false;break;}row.b[i]=y;d+=y*y;ss+=y;}if(!ok)continue;
 for(int t=0;t<7;t++)if(mod(3*(d-ss*ss)+c*t*t)==2){row.t=t;row.sum=ss;ret.push_back(row);}
 }assert(ret.size()<MAXD);return ret;}
int prod(const St&a,const St&b,int c){int v=0;for(int i=0;i<5;i++)v+=a.b[i]*b.b[i];return mod(3*(v-a.sum*b.sum)+c*a.t*b.t);}
struct Search{
 vector<int>fs;int n,N,c;long long nodes=0,sol=0;int w[18][18],oc[12]{};
 vector<const vector<St>*>D;vector<Set> co[15][15];int sel[15],used=0,debt[18]{};
 int cost(int i,int j,int z){return ((fs[i]&fs[j])?4:2)-(z==5?-2:z);}
 void visit(const array<Set,15>&A,int mask){
  nodes++;if(!mask){sol++;return;}
  int j=-1;size_t best=MAXD+1;for(int i=0;i<N;i++)if(mask>>i&1){size_t q=A[i].count();if(q<best)j=i,best=q;}
  int nm=mask^(1<<j);
  for(int k=A[j]._Find_first();k<MAXD;k=A[j]._Find_next(k)){
   array<Set,15>B; bool ok=true;for(int i=0;i<N;i++)if(nm>>i&1){B[i]=A[i]&co[j][i][k];if(B[i].none()){ok=false;break;}}
   if(ok){
    if(!BUDGET){sel[j]=k;visit(B,nm);}
    else{
     int plus[18]{};const auto &a=D[j]->at(k);
     for(int i=0;i<5;i++){plus[i]=cost(j+5,i,a.b[i]);plus[j+5]+=plus[i];}
     for(int i=0;i<N;i++)if(used>>i&1){
      plus[i+5]=cost(j+5,i+5,prod(a,D[i]->at(sel[i]),c));plus[j+5]+=plus[i+5];}
     bool within=true;for(int i=0;i<n;i++)if(debt[i]+plus[i]>8)within=false;
     if(within){for(int i=0;i<n;i++)debt[i]+=plus[i];used^=1<<j;sel[j]=k;
      visit(B,nm);used^=1<<j;for(int i=0;i<n;i++)debt[i]-=plus[i];}
    }
    if(sol)return;
   }
  }
 }
 void run(vector<int> F,int cc){
  c=cc;n=F.size();N=n-5; int best=1<<30;
  for(int f:F)for(int i=0;i<12;i++)oc[i]+=(f>>i)&1;
  int hard=0;for(int i=0;i<12;i++){assert(oc[i]<=5);if(oc[i]==5)hard|=1<<i;}
  auto relation=[&](int f,int h){int a=f&h;return a&hard?fixed4:a?soft24:free0125;};
  for(int i=0;i<12;i++)if(hard>>i&1){vector<int>H,G;for(int f:F)((f>>i&1)?H:G).push_back(f);if(H.size()!=5)abort();
   int score=0;for(int v:G){array<int,5>a;for(int k=0;k<5;k++)a[k]=relation(v,H[k]);int m=menu(a,c).size();score+=m*m;}
   if(score<best){best=score;fs=H;fs.insert(fs.end(),G.begin(),G.end());}}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)w[i][j]=relation(fs[i],fs[j]);
  array<Set,15>A;for(int i=0;i<N;i++){
   array<int,5>m;for(int j=0;j<5;j++)m[j]=w[5+i][j];
   D.push_back(&menu(m,c));for(int j=0;j<(int)D[i]->size();j++)A[i].set(j);}
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
   auto&u=co[i][j];auto&v=co[j][i];u.resize(D[i]->size());v.resize(D[j]->size());int h=w[5+i][5+j];
   for(int a=0;a<(int)D[i]->size();a++)for(int b=0;b<(int)D[j]->size();b++)if(h>>prod(D[i]->at(a),D[j]->at(b),c)&1)u[a].set(b),v[b].set(a);
  }visit(A,(1<<N)-1);
 }
};
int main(int ac,char**av){BUDGET=(ac>=4 && atoi(av[3])==1);int lo=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):100000000,l=0;string line;
 while(getline(cin,line)){if(line.size()==0||line[0]=='#')continue;l++;if(l<lo||l>=hi)continue;
  istringstream s(line);int n;s>>n;vector<int> F(n);for(int&x:F)if(!(s>>x))abort();printf("%d %d",l,n);for(int c:{1,3}){Search Z;Z.run(F,c);printf(" %lld %lld",Z.nodes,Z.sol);}puts("");fflush(stdout);
 }}
