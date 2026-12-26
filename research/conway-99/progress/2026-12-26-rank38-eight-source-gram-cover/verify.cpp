#include <bits/stdc++.h>
using namespace std; using ull=uint64_t;
struct G{int n=0,a[8][8]{};};
int nmax=8,rmax=7; bool slow=false; long long seen[10]{},at[10]{};
struct Row{array<int,8>c;int t;};
vector<Row> cs[9];

bool exactPSD(const G&g){
 // symmetric integer LDL via Bareiss, exact; 9*(raw−11/9)/7 entries 28,-8,1,10. principal minors <=28^8.
 long long a[8][8];int n=g.n;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=(9*g.a[i][j]-11)/7;
 long long den=1;int r=0;
 for(int i=0;i<n;i++){
  if(a[i][i]<0)return false;
  if(a[i][i]==0){for(int j=i+1;j<n;j++)if(a[i][j])return false;continue;}
  ++r;for(int j=i+1;j<n;j++)for(int k=j;k<n;k++){auto x=((__int128)a[j][k]*a[i][i]-(__int128)a[j][i]*a[i][k])/den;a[k][j]=a[j][k]=(long long)x;}den=a[i][i];
 }
 return r<=rmax;
}
int addlow(G&g, const array<int,8>&v){int n=g.n;for(int j=0;j<n;j++)if(v[j]==23){for(int t=0;t<n;t++)if(v[t]!=g.a[j][t])return -1;return 0;}
 for(int j=0;j<n;j++)if(v[j]!=2&&v[j]!=9&&v[j]!=-5)return -1;
 if(n==nmax)return -1;for(int j=0;j<n;j++)g.a[j][n]=g.a[n][j]=v[j];g.a[n][n]=23;g.n++; return 1;
}
int triples(G&g){int n=g.n;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(g.a[i][j]==-5)for(int k=0;k<n;k++)if(g.a[i][k]==9&&g.a[j][k]==9){array<int,8>v{};for(int p=0;p<n;p++)v[p]=g.a[i][p]+g.a[j][p]-g.a[k][p];int res=addlow(g,v);if(res)return res;}
 return 0;
}
int gate(G&g,int depth){
 int n=g.n;int v[8]={};for(auto&c:cs[n]){
 int t=c.t,norm=0;for(int i=0;i<n;i++){int x=0;for(int j=0;j<n;j++)x+=c.c[j]*g.a[i][j];v[i]=x;norm+=c.c[i]*x;}
 for(int z=-1;z<=1;z++){int tt=t-9*z,nn=norm-22*z*t+99*z*z;
 if(nn<11*abs(tt)||(tt==0&&nn==14)||(abs(tt)==2&&nn==22))return -1;
 if(nn==23&&abs(tt)==1){array<int,8>vl{};for(int i=0;i<n;i++)vl[i]=tt*(v[i]-11*z);int w=addlow(g,vl);if(w)return w;}
 }
 }
 return 0;
}
ull canon(const G&g){
 int n=g.n;array<int,8>p{};for(int i=0;i<n;i++)p[i]=i;
 long long sig[8]{};for(int i=0;i<n;i++)for(int j=0;j<n;j++)sig[i]+=(g.a[i][j]==9?20:g.a[i][j]==2);
 for(int it=0;it<3;it++){map<long long,int> mm;for(int i=0;i<n;i++)mm[sig[i]]=0;int v=0;for(auto&pr:mm)pr.second=v++;
 long long ss[8]{}; for(int i=0;i<n;i++){ss[i]=17+mm[sig[i]];for(int j=0;j<n;j++)if(i!=j)ss[i]+= (long long)(g.a[i][j]==9?4:g.a[i][j]==2?2:1)<<(4+3*mm[sig[j]]);}copy(ss,ss+n,sig);}
 sort(p.begin(),p.begin()+n,[&](int x,int y){return sig[x]<sig[y]||(sig[x]==sig[y]&&x<y);});
 vector<pair<int,int>> ran;for(int a=0,b;a<n;a=b){for(b=a;b<n&&sig[p[b]]==sig[p[a]];b++);if(b-a>1)ran.push_back({a,b});}
 ull low=~0ull;auto go=[&](auto&&self,int k)->void{if(k==(int)ran.size()){ull q=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)q=q*3+(g.a[p[i]][p[j]]+5)/7;low=min(q,low);return;}auto [i,j]=ran[k];do{self(self,k+1);}while(next_permutation(p.begin()+i,p.begin()+j));};go(go,0);return low;
}
unordered_set<ull> memo[9],quick[9];vector<G> lev[9];
const int prime=1009;
int invmod(int x){int y=1;for(int e=prime-2;e;e>>=1,x=x*x%prime)if(e&1)y=y*x%prime;return y;}
struct Fast{int u[8][16]{},v[8]{},ord[8]{};G a;bool setup(const G&g){a=g;int n=g.n;for(int i=0;i<n;i++)for(int j=0;j<2*n;j++)u[i][j]=(j==n+i?1:j<n?((9*g.a[i][j]-11)/7+prime)%prime:0);
 for(int i=0;i<n;i++){int k=i;while(k<n&&!u[k][i])k++;if(k==n)return false;if(k!=i)for(int j=0;j<2*n;j++)swap(u[i][j],u[k][j]);int s=invmod(u[i][i]);for(int j=0;j<2*n;j++)u[i][j]=u[i][j]*s%prime;for(int k=0;k<n;k++)if(k!=i){int q=u[k][i];for(int j=0;j<2*n;j++)u[k][j]=(u[k][j]+(prime-q)*u[i][j])%prime;}}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)u[i][j]=u[i][n+j];return true;}
 void enumall(int i,int q);};
void process(G g){
 while(1){if(!exactPSD(g))return;int q=triples(g);if(q<0)return;if(q)continue;
 ull code=canon(g);
 if(!quick[g.n].insert(code).second)return;
 q=gate(g,0);if(q<0)return;if(q)continue;
 memo[g.n].insert(code);lev[g.n].push_back(g);return;}
}
void Fast::enumall(int i,int q){
 int n=a.n; int b=0;for(int j=0;j<i;j++)b+=2*v[j]*u[i][j];
 for(int h=0;h<3;h++){int x=9*h-8;int t=q+x*b+x*x*u[i][i];v[i]=x;
 if(i+1<n){enumall(i+1,t);continue;}if((t-28)%prime==0){G y=a;for(int j=0;j<n;j++)y.a[n][j]=y.a[j][n]=7*((v[j]+8)/9)-5;y.a[n][n]=23;y.n++;process(y);}
 }}

int main(int ac,char**av){
 bool dump=false;
 for(int k=1;k<ac;k++){string t=av[k];if(t=="--bareiss-only")slow=true;else if(t=="--dump")dump=true;else return 2;}
 for(int n=1;n<=nmax;n++){int k=1;for(int i=0;i<n;i++)k*=3;
 for(int w=0;w<k;w++){int b=w,t=0,nz=0;Row e{};
 for(int i=0;i<n;i++){int c=b%3-1;b/=3;e.c[i]=c;t+=c;nz+=!!c;}if(nz<3||t<0)continue;
 if(t==0&&*find_if(e.c.begin(),e.c.begin()+n,[](int x){return x!=0;})<0)continue;
 e.t=t;cs[n].push_back(e);}}
 G g{};g.n=1;g.a[0][0]=23;process(g);
 for(int n=1;n<nmax;n++){
 cerr<<"prefix "<<n<<" "<<lev[n].size()<<"\n";int cnt=1;for(int i=0;i<n;i++)cnt*=3;
 for(auto&h:lev[n]){
 if(n==7&&!slow){Fast ff;if(ff.setup(h)){ff.enumall(0,0);continue;}}
 for(int w=0;w<cnt;w++){G x=h;x.n=n+1;int b=w;
 for(int i=0;i<n;i++){x.a[n][i]=x.a[i][n]=7*(b%3)-5;b/=3;}x.a[n][n]=23;process(x);}
 }}
 int ct[8]{},mat[8][5]{},iso[8][9]{},minh[8];fill(minh,minh+8,29);
 vector<string> charts;set<pair<int,int>> pk5,pk7noH;
 for(auto&g:lev[8]){
 int h=0,p=0,dd[8]{};for(int i=0;i<8;i++)for(int j=0;j<i;j++){int x=g.a[i][j];p+=x==2;if(x==9){h++;dd[i]++;dd[j]++;}}
 int dp[256]{};for(int mask=1;mask<256;mask++){int i=__builtin_ctz(mask),m=mask^(1<<i);dp[mask]=dp[m];for(int j=i+1;j<8;j++)if((m>>j&1)&&g.a[i][j]==9)dp[mask]=max(dp[mask],1+dp[m^(1<<j)]);}
 for(int r=7;r>=4;r--){rmax=r;if(!exactPSD(g))break;ct[r]++;mat[r][dp[255]]++;iso[r][count(dd,dd+8,0)]++;minh[r]=min(h,minh[r]);
 if(r==6&&dump){auto c=canon(g);string ss(28,'0');for(int i=27;i>=0;i--){ss[i]='0'+c%3;c/=3;}charts.push_back(ss);}
 if(r==5)pk5.insert({h,p});if(r==7&&!h)pk7noH.insert({h,p});}}
 int ex[8]={0,0,0,0,0,4,359,45323};for(int r=4;r<=7;r++)assert(ct[r]==ex[r]);
 assert(mat[6][3]==160&&mat[6][4]==199&&iso[6][0]==204&&iso[6][1]==103&&iso[6][2]==52&&minh[6]==6);
 assert(mat[5][4]==4&&minh[5]==14);assert((pk5==set<pair<int,int>>{{14,4},{16,0},{17,4},{24,0}}));assert((pk7noH==set<pair<int,int>>{{0,14},{0,16}}));
 sort(charts.begin(),charts.end());for(auto&s:charts)cout<<s<<"\n";
 cerr<<"PASS at rank caps 7/6/5/4: 45323/359/4/0. Cap 6: >=6 high pairs; maximum matching 3/4: 160/199. Isolated 0/1/2: 204/103/52. Cap 5 high/middle counts: 14/4,16/0,17/4,24/0.\n";
}
