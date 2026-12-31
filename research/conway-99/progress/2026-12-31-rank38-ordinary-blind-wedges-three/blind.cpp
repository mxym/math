#include<bits/stdc++.h>
using namespace std;
using V=vector<int>;int pc(int m){return __builtin_popcount((unsigned)m);}int cv(int n){return n*(n-1)/2;}
int A[11],g[11],P[11],n; unsigned long long cnt,kept,full,Y3,Hg,iter;using E8=array<int,8>;
using BB=array<int,11>;bool stop=0;ofstream out;
bool feasible(int j,int a){for(int i=0;i<j;i++){int c=pc(P[i]&a);if(c>2-(A[j]>>i&1)-pc(A[j]&A[i]))return false;}return true;}
int T[8][11],YY[11][11],capX[8][8],X[8],aa[8];
void check(){
 full++;for(int i=0;i<8;i++){X[i]=0;aa[i]=6;for(int b=0;b<11;b++)if(P[b]>>i&1){X[i]|=1<<b;aa[i]-=g[b];}if(pc(X[i])!=4||aa[i]<0)return;}
 for(int i=0;i<8;i++){for(int j=0;j<i;j++)if((capX[i][j]=capX[j][i]=2-pc(X[i]&X[j]))<0)return;
 for(int b=0;b<11;b++)if((T[i][b]=2-pc(X[i]&(A[b]|1<<b)))<0)return;}
 for(int b=0;b<11;b++)for(int c=0;c<b;c++)YY[b][c]=YY[c][b]=2-(A[b]>>c&1)-pc(A[b]&A[c])-pc(P[b]&P[c]);
 kept++;
for(int j=0;j<11;j++)cout<<P[j]<<" ";cout<<char(10);
}
bool filliso(int j,int prior,int D[8]){
 if(j==11){check();return false;}
 for(int i=0;i<7;i++)if(D[i])for(int k=i+1;k<8;k++)if(D[k]){int v=1<<i|1<<k;if(v<prior||!feasible(j,v))continue;P[j]=v;D[i]--;D[k]--;bool ok=true;for(int u=0;u<8;u++)if(D[u]>10-j)ok=false;if(ok)filliso(j+1,v,D);D[i]++;D[k]++;}
 return false;}
void rec(int r,E8 C){
 if(r==n){cnt++;int need[8];for(int i=0;i<8;i++)need[i]=4-pc(C[i]);filliso(n,0,need);return;}
 for(int z=0;z<256;z++)if(pc(z)==g[r]+2&&feasible(r,z)){bool ok=true;E8 D=C;for(int i=0;i<8;i++){if(i&&C[i]==C[i-1]&&(z>>i&1)<(z>>(i-1)&1))ok=false;D[i]=2*C[i]+(z>>i&1);if(pc(D[i])>4)ok=false;}
 if(!ok)continue;for(int k=0;k<8;k++)for(int j=0;j<k;j++)if(pc(D[j]&D[k])>2)ok=false;
 if(!ok)continue;P[r]=z;for(int b=0;b<=r;b++)for(int i=0;i<8;i++){int v=P[b]>>i&1,s=0;for(int h=0;h<=r;h++)if((A[b]>>h&1)&&(P[h]>>i&1))s++;if(v+s>2)ok=false;}if(ok)rec(r+1,D);}
}
int main(int ac,char**av){while(cin>>n){fill(A,A+11,0);fill(g,g+11,0);for(int i=0;i<n;i++)cin>>A[i],g[i]=pc(A[i]);
 if(ac>1&&n!=atoi(av[1]))continue;cnt=kept=full=Y3=Hg=0; E8 C{};rec(0,C);cerr<<n<<" : "<<cnt<<" "<<full<<" "<<kept<<endl;}}

