#include <bits/stdc++.h>
using namespace std;int pc(int a){return __builtin_popcount((unsigned)a);}int A[11]={10,17,96,1,2,4,4},P[11],X[8],W[8],cap[8][8],YY[11][11],T[8][11],g[11];
struct Role{int I,J;};
vector<Role> hi[256];long long ng=0,le=0,du=0,tr=0;bool all=false;
bool go3(int I,int J){
 int need[8],C[8][8];memcpy(C,cap,sizeof C);for(int i=0;i<8;i++){need[i]=W[i]-2*(I>>i&1);if(need[i]<0)return false;
 for(int j=0;j<i;j++)if(I>>i&I>>j&1)--C[i][j];}
 for(int i=0;i<8;i++)for(int j=0;j<i;j++)if(C[i][j]<0)return false;
 vector<int>opts;for(int i=0;i<8;i++)if(need[i])for(int j=0;j<i;j++)if(need[j]&&C[i][j]>0)opts.push_back(1<<i|1<<j);
 vector<Role>sel;auto dfs=[&](auto&&f,int k,int st)->bool{
 if(k==3){int lo1=0;int cnt[11]={},req[11],es[11][11];memcpy(es,YY,sizeof es);
 for(int b=0;b<11;b++){for(auto&z:sel)cnt[b]+=z.J>>b&1;
 req[b]=cnt[b]+2*(J>>b&1)-2+g[b];for(int c=0;c<11;c++)if(A[b]>>c&1)req[b]+=g[c];
 int from=2-(J>>b&1)-pc(I&P[b])-pc(A[b]&J);if(req[b]+1<from||((lo1+=max(0,from-req[b]))>2))return false;}
 // Seven common neighbors are never interpreted as seven distinct assigned sites.
 for(auto z:sel)for(int i=0;i<11;i++)if(z.J>>i&1)for(int j=0;j<i;j++)if(z.J>>j&1)es[i][j]--;
 for(int b=0;b<11;b++)if(J>>b&1)for(int c=0;c<b;c++)if(J>>c&1)es[b][c]--;
 for(int i=0;i<11;i++)for(int j=0;j<i;j++)if(es[i][j]<0)return false;
 return true;}
 for(int q=st;q<(int)opts.size();q++){int i=__builtin_ctz(opts[q]),j=31-__builtin_clz(opts[q]);if(need[i]==0||need[j]==0||C[j][i]==0)continue;
 for(auto z:hi[opts[q]]){if(pc(z.I&I)+pc(z.J&J)>2)continue;bool ok=1;for(auto w:sel)if(pc(w.I&z.I)+pc(w.J&z.J)>2)ok=false;if(!ok)continue;
 need[i]--;need[j]--;C[j][i]--;sel.push_back(z);bool yes=f(f,k+1,q);sel.pop_back();need[i]++;need[j]++;C[j][i]++;if(yes)return true;}}
 return false;};return dfs(dfs,0,0);
}
int main(){int n=0;while(cin>>P[0]){for(int i=1;i<11;i++)cin>>P[i];int f=0,ok=0;for(int i=0;i<11;i++)g[i]=pc(A[i]);for(int i=0;i<8;i++){X[i]=0;W[i]=6;for(int b=0;b<11;b++)if(P[b]>>i&1){X[i]|=1<<b;W[i]-=g[b];}}
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)cap[i][j]=2-pc(X[i]&X[j]);for(int b=0;b<11;b++)for(int c=0;c<11;c++)YY[b][c]=2-(A[b]>>c&1)-pc(A[b]&A[c])-pc(P[b]&P[c]);
 vector<Role>trip;for(auto&u:hi)u.clear();
 for(int I=0;I<256;I++){int d=pc(I);if(d!=2&&d!=3)continue;bool ck=1;for(int i=0;i<8;i++)if(I>>i&1){if(W[i]<d-1)ck=0;for(int j=0;j<i;j++)if((I>>j&1)&&cap[i][j]<1)ck=0;}if(!ck)continue;
 for(int J=1;J<2048;J++)if(pc(J)==d+1){int w=10-3*d;bool yes=1;for(int b=0;b<11;b++){if(J>>b&1){w-=g[b];for(int c=0;c<b;c++)if((J>>c&1)&&!YY[b][c])yes=0;}
 if(pc(I&P[b])+pc(A[b]&J)>2-(J>>b&1))yes=0;}if(!yes||w<0)continue;
 for(int i=0;i<8;i++)if(pc(X[i]&J)>2-(I>>i&1))yes=0;if(!yes)continue;
 if(d==2)hi[I].push_back({I,J});else if(w==1)trip.push_back({I,J});
 }}
 for(auto z:trip){f++;if(go3(z.I,z.J)){ok++;cout<<n<<" "<<z.I<<" "<<z.J<<"\n";}}
 ng+=!!f;le+=f;du+=!!ok;tr+=ok;n++;}
 cerr<<n<<" hosts / "<<ng<<" with a triple "<<le<<" / "<<du<<" with 3 compatible doubles "<<tr<<"\n";}
