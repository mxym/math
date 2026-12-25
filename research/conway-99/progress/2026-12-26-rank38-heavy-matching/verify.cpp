#include <iostream>
#include <vector>
#include <array>
#include <map>
#include <algorithm>
#include <cassert>
using namespace std;
using V=array<int,6>;
int w(V x,V y){int s=0;for(int i=0;i<6;i++)s+=x[i]*y[i];return 4*s%7;}
int main(int argc,char**argv){assert(argc==2);int n,m;cin>>n>>m;int k=atoi(argv[1]),vmax=(m==14?225:m==15?226:212),L=(m==14?50:m==15?51:46);vector<V> all;
 for(int j=0;j<117649;j++){int y=j;V a;for(int &x:a){x=y%7;y/=7;}if(w(a,a)==2)all.push_back(a);}
 map<int,int> profile,base;vector<int> sols;
 for(int b=0;b<n;b++){vector<V> C(m);for(auto &x:C)for(int &i:x)cin>>i;
 vector<int> row(m);int W=0;for(int i=0;i<m;i++)for(int j=0;j<i;j++){auto g=w(C[i],C[j]);row[i]+=g;row[j]+=g;W+=g;}
 vector<array<int,19>> cost(m);for(auto &c:cost)c.fill(1000);
 for(auto z:all){vector<int> h(m);int t=0;for(int i=0;i<m;i++){h[i]=w(z,C[i]);t+=h[i];}
 for(int i=0;i<m;i++){int d=t-h[i]-row[i];if(d<0||W+d>L)continue;
 for(int r=7;r<=18;r++)if((r+2)%7==h[i]&&!(r==7&&z==C[i]))cost[i][r]=min(cost[i][r],r+d);}}
 vector<int> M;for(auto &c:cost)M.push_back(*min_element(c.begin()+7,c.end()));sort(M.begin(),M.end());int p=4*W;for(int i=0;i<k;i++)p+=M[i];base[p]++;
 if(p<=vmax)sols.push_back(b);
 }
 cout<<"m/k "<<m<<" "<<k<<" charts "<<n<<" low "<<base.begin()->first<<" surviving "<<sols.size()<<" income ";for(auto j:sols)cout<<j<<",";cout<<"\n";
 for(auto [p,c]:base)if(p<vmax+5)cout<<" "<<p<<":"<<c;cout<<endl;
}
