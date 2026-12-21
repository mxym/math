#include <algorithm>
#include <array>
#include <vector>
#include <numeric>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <sstream>
using namespace std;
using Perm=array<int,10>;int pc[1024];int n=10;
int rank7(int M[10][10]){
 int r=0;int inv[]={0,1,4,5,2,3,6};
 for(int j=0;j<n;j++){
  int i=r;while(i<n && M[i][j]==0)i++;if(i==n)continue;
  for(int k=j;k<n;k++)swap(M[i][k],M[r][k]);
  for(int t=r+1;t<n;t++)if(M[t][j]){int f=inv[M[r][j]]*M[t][j]%7;for(int k=j+1;k<n;k++)M[t][k]=(M[t][k]+42-f*M[r][k])%7;M[t][j]=0;}
  if(++r>7)break;
 }return r;
}
long long determinant(int X[10][10]){long long a[9][9];for(int i=0;i<9;i++)for(int j=0;j<9;j++)a[i][j]=X[i][j];long long pre=1;
 for(int k=0;k<8;k++){if(!a[k][k])return 0; for(int i=k+1;i<9;i++)for(int j=k+1;j<9;j++){__int128 tmp=(__int128)a[i][j]*a[k][k]-(__int128)a[i][k]*a[k][j];a[i][j]=(long long)(tmp/pre);}pre=a[k][k];}return a[8][8];}
int main(int argc,char**argv){for(int i=0;i<1024;i++)pc[i]=__builtin_popcount(i);int z=0;Perm P,Q;for(int k=1;k<argc;k++){int b=atoi(argv[k]);for(int i=0;i<b;i++)P[z+i]=z+(i+1)%b;z+=b;}if(z!=10)return 1;
 iota(Q.begin(),Q.end(),0);vector<Perm> cent;
 do {bool ok=1;for(int i=0;i<10;i++)if(Q[P[i]]!=P[Q[i]]){ok=0;break;}if(ok)cent.push_back(Q);}while(next_permutation(Q.begin(),Q.end()));
 // shuffle conjugates cheaply at leaf using t Q t^-1; preferring shuffles that move index zero.
 vector<pair<Perm,Perm>> cc;for(auto t:cent){Perm ti;for(int i=0;i<n;i++)ti[t[i]]=i;cc.push_back({t,ti});}sort(cc.begin(),cc.end(),[](auto a,auto b){return a.first[0]>b.first[0];});
 long long tot=0,canon=0,valid=0,kpass=0;map<long long,int>T;map<string,string> spectra;
 do {bool ok=1;for(int i=0;i<10;i++)if(Q[i]==i||Q[i]==P[i]){ok=0;break;}if(!ok)continue;tot++;
 for(auto &c:cc){auto &t=c.first;auto &ti=c.second;for(int j=0;j<n;j++){int v=t[Q[ti[j]]];if(v==Q[j])continue;if(v<Q[j])ok=0;break;}if(!ok)break;}if(!ok)continue;canon++;
 int row[10],col[10]{},L[10][10],M[10][10];for(int i=0;i<10;i++){row[i]=(1<<i)|(1<<P[i])|(1<<Q[i]);col[i]|=1<<i;col[P[i]]|=1<<i;col[Q[i]]|=1<<i;}
 for(int i=0;i<10&&ok;i++)for(int j=0;j<i;j++)if(row[i]==row[j]||col[i]==col[j])ok=0;if(!ok)continue;
 for(int i=0;i<10;i++)for(int j=0;j<10;j++){L[i][j]=9*(i==j)-pc[row[i]&row[j]];M[i][j]=(L[i][j]+7)%7;}
 valid++;if(rank7(M)>7)continue;long long tree=3*determinant(L);if(!tree)continue;
 kpass++;T[tree]++;
 long long temp=tree;for(int p:{2,3,5})while(temp%p==0)temp/=p;long long root=1;while(root*root<temp)root++;if(root*root!=temp)continue;
 int v5=0;for(long long t=tree;t%5==0;t/=5)v5++;if(v5%2==0)continue;
 ostringstream key,edge;key<<tree<<":";int counts[4]{};for(int i=0;i<10;i++)for(int j=0;j<i;j++)counts[pc[row[i]&row[j]]]++;key<<counts[2];
 for(int i:row)edge<<i<<',';spectra.emplace(key.str(),edge.str());
 }while(next_permutation(Q.begin(),Q.end()));
 cout<<tot<<" "<<canon<<" "<<valid<<" "<<kpass<<" "<<T.size()<<" passed\n";for(auto a:T)cout<<a.first<<":"<<a.second<<" ";cout<<"\n";for(auto&z:spectra)cout<<z.first<<" "<<z.second<<"\n";
}
