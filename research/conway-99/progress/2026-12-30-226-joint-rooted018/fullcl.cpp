#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;using M=__uint128_t;
M readM(){U a,b;cin>>a>>b;return M(a)+(M(b)<<64);}int bit(M x,int k){return (x>>k)&1;}
int ix[14][14],par[99][2],V[14][12];M near[15];
vector<array<int,12>> mats;void mt(array<int,12>& b,int u){if(!u){mats.push_back(b);return;}int i=__builtin_ctz(u);u^=1<<i;int v=u;while(v){int j=__builtin_ctz(v);v^=1<<j;b[i]=j;b[j]=i;mt(b,u^(1<<j));}}
struct field{int p,q;M n;};
int main(){int l=15;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if((i^1)!=j)ix[i][j]=ix[j][i]=l,par[l][0]=i,par[l++][1]=j;
for(int i=0;i<14;i++){int k=0;near[i+1]=M(1)|(M(1)<<(1+(i^1)));for(int j=0;j<14;j++)if(j!=i&&j!=(i^1)){V[i][k++]=ix[i][j];near[i+1]|=M(1)<<ix[i][j];}}near[0]=((M(1)<<15)-2);array<int,12>b; mt(b,4095);int tot;cin>>tot;map<pair<int,int>,int>hs;for(int z=0;z<tot;z++){int id,n,s;cin>>id>>n>>s;M P=readM(),N=readM();vector<field> fs(s);for(auto&f:fs){cin>>f.p>>f.q;f.n=readM();}bool ok=true;vector<int> cur={0};int mneed=0;for(int a=0;a<14&&ok;a++){int st[12][12]={};int flags[12][12]={};int owners=0;int fct[10]={};int hi=__builtin_popcountll(U(P&near[a+1]))+__builtin_popcountll(U((P&near[a+1])>>64));bool aons=bit(P|N,a+1);int req=(hi==3&&!aons)?1:0;
for(int i=0;i<12;i++)for(int j=i+1;j<12;j++){int x=V[a][i],y=V[a][j]; bool X=bit(P|N,x),Y=bit(P|N,y);
if(X&&Y&&(bit(P,x)==bit(P,y)||aons))st[i][j]=1;if(req&&X!=Y)st[i][j]=1;
for(int u=0;u<s;u++){auto f=fs[u];int i0=f.p,j0=f.q;bool own=a==i0||a==j0;if(own)owners|=1<<u;int h=ix[i0][j0];bool X=bit(f.n,x),Y=bit(f.n,y);
if(own&&((x==h&&!Y)||(y==h&&!X)))st[i][j]=1;if(!X||!Y)continue;for(int v:{x,y}){int v1=par[v][0],v2=par[v][1];int res=(v1==i0||v1==j0)+(v2==i0||v2==j0)-bit(f.n,v1+1)-bit(f.n,v2+1);if(res==0)st[i][j]=1;}
if(own)flags[i][j]|=1<<u;}}
set<int> cn;for(auto&ma:mats){int ct[10]={};bool yes=true;for(int i=0;i<12;i++){int j=ma[i];if(j<i)continue;if(st[i][j]){yes=false;break;}int o=flags[i][j];while(o){int k=__builtin_ctz((unsigned)o);o^=1<<k;ct[k]++;}}if(!yes)continue;int b=0;for(int u=0;u<s;u++)if(owners>>u&1){if(ct[u]==2)b|=1<<u;else if(ct[u]!=1)yes=false;}if(yes)cn.insert(b);}
set<int> ss;for(int b:cn)for(int m:cur)if(!((m^b)&owners&mneed))ss.insert(m|b);cur.assign(ss.begin(),ss.end());mneed|=owners;ok=!ss.empty();}
hs[{n,ok}]++; if(ok)cout<<id<<" "<<n<<" "<<s<<"\n";
}for(auto [k,n]:hs)cerr<<k.first<<" "<<k.second<<" "<<n<<"\n";}
