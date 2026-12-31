#include <iostream>
#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <map>
using namespace std;
struct P{int t;array<int,4>v;};
vector<P>X;
int dp(P x,P y){return (x.v[0]*y.v[0]+x.v[1]*y.v[1]+x.v[2]*y.v[2]+3*x.v[3]*y.v[3])%7;}
int norm(int q){q%=7;return min(q,7-q);}
char blue[700][700],strong[700][700];long long counts[30]={};
void go(vector<int>&c,int k){counts[k]++;for(int u:c)for(int v:c)if(v>u&&strong[u][v]){
 vector<int>z;for(int w:c)if(w>u&&blue[u][w]&&blue[v][w])z.push_back(w);go(z,k+1);}}
int main(){for(int t:{3,4})for(int b=0;b<2401;b++){P x{t,{}};int v=b;for(int &w:x.v){w=v%7;v/=7;}if((dp(x,x)+4*t)%7==0)X.push_back(x);}
 if(X.size()!=700)return 2;
 for(int i=0;i<700;i++)for(int j=0;j<i;j++){int q=norm(dp(X[i],X[j])+2*(X[i].t+X[j].t));blue[i][j]=blue[j][i]=q==2;strong[i][j]=strong[j][i]=q==3;}
 set<int>T;int starts=0;for(int i=0;i<700;i++)if(T.insert(X[i].t).second){map<array<int,3>,int>R;
 for(int j=0;j<700;j++)if(strong[i][j]){int mul=0;for(int s=1;s<=6;s++){bool ok=true;for(int l=0;l<4;l++)if(X[j].v[l]!=s*X[i].v[l]%7)ok=false;if(ok)mul=s;}R[{X[j].t,dp(X[i],X[j]),mul}]=j;}
 for(auto p:R){int j=p.second;vector<int>c;
 for(int v=0;v<700;v++)if(blue[i][v]&&blue[j][v])c.push_back(v);go(c,2);starts++;}}
 cout<<"starts "<<starts;for(int i=2;i<12;i++)cout<<' '<<counts[i];cout<<endl;
}
