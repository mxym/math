#include <bits/stdc++.h>
using namespace std;int bc(int x){return __builtin_popcount(unsigned(x));}
struct St{int c,h,m,w,cls;}; struct Pack{int w[4],h[4],p,o;};
int main(){ios::sync_with_stdio(false);cin.tie(0);int L,s;
while(cin>>L){vector<vector<int>> E(L,vector<int>(L));vector<St> V;vector<int>N(L);vector<vector<int>> W(4);
for(int i=0;i<L;i++){int n,c,h,m,w;cin>>n>>c>>h>>m>>w;N[i]=n;for(int a=0;a<n;a++){int z=V.size();V.push_back({c,h,m,w,i});if(z>=8&&bc(c)==1)W[__builtin_ctz(c)].push_back(z);}}
for(auto&r:E)for(int&i:r)cin>>i;vector<int>F,B,emit;for(int i=0;i<99;i++)if(i>=8&&!V[i].c){if(V[i].m)F.push_back(i);else B.push_back(i);}
cout<<"F "<<F.size()<<" ";for(int i:F)cout<<i<<" ";cout<<"\n";
for(int i=0;i<99;i++){auto v=V[i];int T=v.h;bool name=find(F.begin(),F.end(),i)!=F.end();
if(i>=8&&!name&&i&&V[i-1].cls==v.cls)continue;
if(i<8){int r=0,p=0;for(int x=8;x<99;x++)if(i<4&&(V[x].c>>i&1)){r+=abs(V[x].w)%2;p+=V[x].w==1;}cout<<i<<" 0 "<<r/2<<" "<<p<<"\n";continue;}
int Bcap[11][81]{};Bcap[0][0]=1;
for(int j:B)if(i!=j && (E[v.cls][V[j].cls]&2)&&bc(T&V[j].h)<2){
 int add=0;for(int z=0,u=1;z<4;z++,u*=3)add+=u*(V[j].h>>z&1);
 for(int k=9;k>=0;k--)for(int m=0;m<81;m++)if(Bcap[k][m]){bool ok=1;for(int z=0,u=1;z<4;z++,u*=3)if((m/u)%3+(V[j].h>>z&1)>2)ok=0;if(ok)Bcap[k+1][m+add]=1;}
}
int req[4],maxneg[4],porto[4];vector<array<int,10>> P[4];
for(int c=0;c<4;c++){
 int nearcor=bc(v.c&((1<<((c+1)%4))|(1<<((c+3)%4)))),nearle=bc(v.h&((1<<c)|(1<<((c+3)%4))));
 req[c]=2-(v.c>>c&1)-nearcor-nearle;
 maxneg[c]=4*(1-(v.m>>c&1))+nearcor-(v.c>>((c+2)%4)&1)-bc(v.h);
 porto[c]=2-(v.h>>c&1)-bc(v.c&((1<<c)|(1<<((c+1)%4))));
 assert(req[c]>=0&&req[c]<=2&&maxneg[c]>=0&&porto[c]>=0);
 for(int mask=0;mask<1024;mask++)if(bc(mask)==req[c]){array<int,10>a{};bool good=1;int pre=-1;
 for(int g=0;g<10;g++)if(mask>>g&1){int z=W[c][g];auto u=V[z];if(z==i || !(E[u.cls][v.cls]&2) || (v.m&u.m)&&(v.c==0|| v.c&v.m&u.m || (u.c&v.m&u.m)))good=0;
 if(pre>=0 && !(E[u.cls][V[pre].cls]&1))good=0;pre=z;
 for(int k=0;k<4;k++)a[k]+=u.m>>k&1,a[k+4]+=u.h>>k&1;a[8]+=u.w==1;a[9]+=abs(u.w)%2;}
 if(good)P[c].push_back(a);}
 sort(P[c].begin(),P[c].end());P[c].erase(unique(P[c].begin(),P[c].end()),P[c].end());
}
int far=14-bc(v.c)-bc(v.h)-accumulate(req,req+4,0);assert(far<=10);
map<int,vector<array<int,7>>>ledger;
for(int M=0;M<(1<<F.size());M++)if(bc(M)<=far){bool good=true;int su[4]={},of=0;
 for(int z=0;z<F.size();z++){auto y=V[F[z]];if(i==F[z]){if(M>>z&1)good=false;continue;}if(!(E[v.cls][y.cls]>>(M>>z&1)&1))good=false;
 if(M>>z&1){if(v.m&y.m)good=false;for(int d=0;d<4;d++)su[d]+=y.m>>d&1;of+=abs(y.w)%2;}}
 if(!good)continue;int key=0;for(int d=0;d<4;d++){int num=maxneg[d]-su[d];if(num<0||num>=8){good=false;break;}key=8*key+num;}if(good)ledger[key].push_back({M,of,far-bc(M),0,0,0,0});}
set<array<int,3>>out;
for(auto&a:P[0])for(auto&b:P[1])for(auto&c:P[2])for(auto&d:P[3]){int key=0;bool ok=true;for(int k=0;k<4;k++){int v=a[k]+b[k]+c[k]+d[k];if(v>maxneg[k]){ok=false;break;}key=key*8+v;}
 if(!ok||!ledger.count(key))continue;int bm=0;
 for(int k=0;k<4;k++){int r=porto[k]-a[k+4]-b[k+4]-c[k+4]-d[k+4];if(r<0||r>2){ok=false;break;}bm+=r*(k==0?1:k==1?3:k==2?9:27);}
 if(!ok)continue;int pl=a[8]+b[8]+c[8]+d[8],own=a[9]+b[9]+c[9]+d[9];
 for(auto& x:ledger[key]){int nO=own+x[1];if(nO>4||(nO&1)||!Bcap[x[2]][bm])continue;int di=4+2*v.w+pl-nO/2;
 if(di<0||v.w==-2&&di>1)continue;out.insert({x[0],nO/2,pl});}}
for(auto&o:out)cout<<i<<" "<<o[0]<<" "<<o[1]<<" "<<o[2]<<"\n";
}
cout<<"END\n";
}}
