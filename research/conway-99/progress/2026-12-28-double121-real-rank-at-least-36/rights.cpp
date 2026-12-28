#define main wiresmain
#include "wires.cpp"
#undef main
using Col=unsigned long long;using A39=array<Col,39>;
int pop(Col x){return __builtin_popcountll(x);}int ind(Col x){return __builtin_ctzll(x);}
A39 make39(ll u,ll v,int w0,int w1){A39 a{};auto edge=[&](int i,int j){a[i]|=1ULL<<j;a[j]|=1ULL<<i;};edge(0,1);edge(0,2);edge(1,2);for(int d:{0,6})for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(i!=j)edge(27+d+i,30+d+j);array<vector<int>,4>ss[2];
for(int t=0;t<2;t++){Col h=t?v:u;int z=(t?15:3);for(int i=0;i<36;i++)if(h>>i&1){int c=2*(i/18)+(i%6/3);ss[t][c].push_back(z);edge(t,z);edge(z,27+i/6);edge(z,33+i%6);z++;}}
for(int j=0;j<2;j++){int w=j?w1:w0;int p[4]={w/216,w/36%6,w/6%6,w%6};for(int i=0;i<3;i++){edge(ss[0][j][i],ss[0][3-j][par[p[0]][i]]);edge(ss[1][j][i],ss[1][3-j][par[p[1]][i]]);edge(ss[0][j][i],ss[1][3-j][par[p[2]][i]]);edge(ss[0][3-j][i],ss[1][j][par[p[3]][i]]);}}return a;}
int md(int x,int p){x%=p;return x<0?x+p:x;}
int nulls(const A39&a,int p,vector<array<int,39>>&nu){int E[39][39];int inv[1040]={};inv[1]=1;for(int i=2;i<p;i++)inv[i]=p-(p/i)*inv[p%i]%p;for(int i=0;i<39;i++)for(int j=0;j<39;j++)E[i][j]=md(27*(i==j)+1-9*int(a[i]>>j&1),p);
vector<int>pk,free;int r=0;for(int j=0;j<39;j++){int k=r;while(k<39&&!E[k][j])k++;if(k==39){free.push_back(j);continue;}if(k!=r)for(int i=0;i<39;i++)swap(E[k][i],E[r][i]);int w=inv[E[r][j]];for(int i=0;i<39;i++)E[r][i]=E[r][i]*w%p;
for(int s=0;s<39;s++)if(s!=r&&E[s][j]){int v=E[s][j];for(int i=0;i<39;i++)E[s][i]=md(E[s][i]-v*E[r][i],p);}pk.push_back(j);r++;}
nu.clear();for(int j:free){array<int,39>c{};c[j]=1;for(int h=0;h<r;h++)c[pk[h]]=md(-E[h][j],p);nu.push_back(c);}return r;}
struct Sig{Col mask;vector<int> bs,sums;};struct Dark{Col mask;int sa,sb;};
int eval(A39 a,int rk,int*outN){int p=0;vector<array<int,39>>nu;for(int pr:{1009,1013,1019,1021,1031})if(nulls(a,pr,nu)==29+rk){p=pr;break;}if(!p)return 4;int d=nu.size(),inv9=0;assert(d<=6);for(int i=1;i<p;i++)if(i*9%p==1)inv9=i;
array<Col,39>B{};for(int i=0;i<39;i++)for(int j=0;j<i;j++){int cn=2-int(a[i]>>j&1)-pop(a[i]&a[j]);assert(cn>=0);if(!cn)B[i]|=1ULL<<j,B[j]|=1ULL<<i;}
auto valid=[&](Col v){for(Col t=v;t;t&=t-1){auto q=ind(t);if((B[q]&v)||pop(a[q]&v)>1)return false;}return true;};auto hash=[&](const vector<int>&q){Col k=0;for(int x:q)k=k*p+md(x,p);return k;};
vector<int> rhs(d);for(int l=0;l<d;l++)rhs[l]=md(accumulate(nu[l].begin(),nu[l].end(),0)*inv9,p);
unordered_map<Col,vector<Dark>>ds;for(int m=0;m<4096;m++){Col mask=Col(m)<<27;if(!valid(mask))continue;vector<int> c(d);for(Col v=mask;v;v&=v-1){int k=ind(v);for(int l=0;l<d;l++)c[l]+=nu[l][k];}ds[hash(c)].push_back({mask,pop(m&7)-pop(m&56),pop(m&448)-pop(m&3584)});}
vector<Sig>uv[2];for(int s=0;s<2;s++)for(int m=1;m<4096;m++)if(pop(m)<=2){Col mask=Col(m)<<(s?15:3);if(!valid(mask))continue;vector<int>bs,su(d+2);for(Col t=mask;t;t&=t-1){int k=ind(t);bs.push_back(k);for(int l=0;l<d;l++)su[l]+=nu[l][k];for(int g=0;g<2;g++)su[d+g]+=(a[k]>>(30+6*g)&7)?1:-1;}uv[s].push_back({mask,bs,su});}if(uv[0].size()!=60||uv[1].size()!=60){cerr<<uv[0].size()<<" "<<uv[1].size()<<"\n";abort();}
Col Bmatch[60]={};for(int i=0;i<60;i++)for(int j=0;j<60;j++){auto&l=uv[0][i];auto&r=uv[1][j];if(l.bs.size()!=r.bs.size())continue;int cap=l.bs.size()==1;Col w=l.mask|r.mask|(cap?4:0);if(!valid(w))continue;vector<int>tar(d);for(int h=0;h<d;h++)tar[h]=rhs[h]-l.sums[h]-r.sums[h]-cap*nu[h][2];auto tt=ds.find(hash(tar));if(tt==ds.end())continue;for(auto&z:tt->second){if(l.sums[d]+r.sums[d]+2*z.sa||l.sums[d+1]+r.sums[d+1]+2*z.sb||!valid(w|z.mask))continue;Bmatch[i]|=1ULL<<j;break;}}
int nz=0;for(auto w:Bmatch)nz+=pop(w);*outN=nz;Col seen=0;for(Col w:Bmatch){if(!w)return 1;seen|=w;}if(pop(seen)<60)return 1;
int mt[60];fill(mt,mt+60,-1);function<bool(int,Col&)>dfs=[&](int x,Col&s){for(Col t=Bmatch[x]&~s;t;t&=t-1){int y=ind(t);if((s>>y)&1)continue;s|=1ULL<<y;if(mt[y]<0||dfs(mt[y],s)){mt[y]=x;return true;}}return false;};for(int i=0;i<60;i++){Col s=0;if(!dfs(i,s))return 2;}return 3;}
int main(int ac,char**av){ini();int k,x,y,m,r,n=0,ct=0;ll u,v;map<pair<int,int>,int>z;while(cin>>k>>u>>v>>x>>y>>m>>r){int co=eval(make39(u,v,x,y),r,&n);z[{r,co}]++;ct++;if(ac>1)cout<<k<<" "<<u<<" "<<v<<" "<<x<<" "<<y<<" "<<m<<" "<<r<<" "<<co<<" "<<n<<"\n";}cerr<<"Cases "<<ct<<": ";for(auto [t,v]:z)cerr<<t.first<<"/"<<t.second<<":"<<v<<" ";cerr<<"\n";}
