#include<bits/stdc++.h>
using namespace std;using V=uint64_t;int pc(V a){return __builtin_popcountll(a);}int lo(V a){return __builtin_ctzll(a);}V bit(int i){return 1ULL<<i;}
extern "C" void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
struct Form{int n=0;int D[45][45]{};double I[45][45]{};bool init(){int l=4096,ee=0;double a[2025],ev[45],wk[4096];for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i+n*j]=D[i][j];char v='V',u='U';dsyev_(&v,&u,&n,a,&n,ev,wk,&l,&ee);if(ee)return true;for(int k=0;k<n;k++){if(ev[k]<-1e-7){long long x[45],q=0;for(int i=0;i<n;i++)x[i]=llround(4096*a[i+k*n]);for(int i=0;i<n;i++)for(int j=0;j<n;j++)q+=x[i]*D[i][j]*x[j];if(q<0)return false;}double s=ev[k]>1e-7?1./ev[k]:1000.;for(int i=0;i<n;i++)for(int j=0;j<n;j++)I[i][j]+=s*a[i+k*n]*a[j+k*n];}return true;}
 bool ok(int const*z,int diag){double v[45]{},a=0;for(int i=0;i<n;i++){for(int j=0;j<n;j++)v[i]+=I[i][j]*z[j];a+=v[i]*z[i];}if(a<diag+1e-7)return true;long long x[45];__int128 q=diag*256*256;for(int i=0;i<n;i++){if(!isfinite(v[i])||abs(v[i])>100000)return true;x[i]=llround(256*v[i]);q-=2LL*x[i]*z[i]*256;}for(int i=0;i<n;i++)for(int j=0;j<n;j++)q+=(__int128)x[i]*D[i][j]*x[j];return q>=0;}};
extern "C" int filt(int n,V const*T,V fp,V fm,V hh,long long*stats){V f=fp|fm,d=65535,dp=255,dm=65280,all=bit(n)-1,ww=0,pb=0;for(int i=0;i<n;i++){if(!(bit(i)&f)&&!(T[i]&f))ww|=bit(i);if(!(bit(i)&d)&&!(T[i]&d))pb|=bit(i);}V cc=fm|ww;Form G[2];G[0].n=n+1;G[1].n=n;for(int i=0;i<n;i++){for(int j=0;j<n;j++){int a=(T[i]>>j)&1;G[0].D[i][j]=27*(i==j)-9*a+1;G[1].D[i][j]=44*(i==j)+11*a-2;}G[0].D[i][n]=G[0].D[n][i]=9*int(cc>>i&1)-2;}G[0].D[n][n]=22;if(!G[0].init()||!G[1].init())return 1;
 map<V,int> F,D;for(V p=fp;p;p&=p-1)for(V q=fm;q;q&=q-1)F[(p&-p)|(q&-q)]=2-int(T[lo(p)]>>lo(q)&1);F[0]=15;D[0]=11;for(int i=0;i<8;i++)for(int j=8;j<16;j++)D[bit(i)|bit(j)]=2-int(T[i]>>j&1);for(V h=hh;h;h&=h-1){V u=T[lo(h)]&d;D[u]++;for(V p=u&dp;p;p&=p-1)for(V q=u&dm;q;q&=q-1)--D[(p&-p)|(q&-q)];}for(int i=0;i<n;i++){if(!(bit(i)&f))--F[T[i]&f];if(!(bit(i)&d))--D[T[i]&d];}
 int need[45][45]{},cap[45][45]{};V ban[45]{};for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int z=i==j?14-pc(T[i]):2-int(T[i]>>j&1)-pc(T[i]&T[j]);need[i][j]=need[j][i]=z;if(z<0)return 2;if(!z && i!=j){ban[i]|=bit(j);ban[j]|=bit(i);}}
 auto good=[&](V m){for(V a=m;a;a&=a-1)if(ban[lo(a)]&m)return false;for(int i=0;i<n;i++)if(pc(T[i]&m)>2-int(m>>i&1))return false;return true;};V extra=all&~(d|f);int z[45],y[45];std::map<V,int> fc,dc;std::vector<pair<V,int>> col;int hc[45][3]{},bc[45][2]{};int total=0;
 for(auto [a,i]:F)if(i>0)for(auto [b,j]:D)if(j>0&&!((a^b)&d&f)){V ab=a|b;if(!good(ab))continue;for(V s=extra;;s=(s-1)&extra){V m=ab|s;int u=pc(m&hh),h=pc(b&dp);if((h?u<=3:(2<=u&&u<=5))&&!(a==0&&(m&ww))&&(a==0||pc(m&ww)<=3)&&good(m)){
 for(int t=0;t<n;t++){z[t]=1-9*int(m>>t&1);y[t]=-2+11*int(m>>t&1);}z[n]=a?-2:7;
 if(G[0].ok(z,28)&&G[1].ok(y,42)){int k=pc(m)>=3?1:min(i,j);col.push_back({m,k});fc[a]+=k;dc[b]+=k;for(V x=m;x;x&=x-1){int r=lo(x);for(V v=m;v;v&=v-1)cap[r][lo(v)]+=k;hc[r][h]+=k;bc[r][!!a]+=k;}total+=k;}}
 if(!s)break;}}
 stats[0]=col.size();stats[1]=total;if(total<99-n)return 3;for(auto [v,k]:F)if(fc[v]<k)return 4;for(auto [v,k]:D)if(dc[v]<k)return 5;for(int i=0;i<n;i++)for(int j=0;j<=i;j++)if(cap[i][j]<need[i][j])return 6;
 for(int i=0;i<n;i++){if(bc[i][0]<((bit(i)&(f|ww))?0:3)-pc(T[i]&ww))return 7;int h=pc(T[i]&dp);if((hh&bit(i))&&hc[i][0]<4-pc(T[i]&pb))return 8;}

struct Row{vector<pair<int,int>> e;int r;};vector<Row> rows;vector<int> capex;for(auto p:col)capex.push_back(p.second);auto put=[&](int b,auto wt){Row r;r.r=b;int sum=0;for(int k=0;k<int(col.size());k++){int v=wt(col[k].first);if(v){r.e.push_back({k,v});sum+=v*col[k].second;}}if(b<0||b>sum)return false;if(sum)rows.push_back(r);return true;};
if(!put(99-n,[](V){return 1;}))return 9;for(auto [m,k]:D)if(!put(k,[&](V v){return int((v&d)==m);}))return 9;for(auto [m,k]:F)if(!put(k,[&](V v){return int((v&f)==m);}))return 9;
auto load=[&](V v){return pc(v&hh)-(v&d?0:2);};V low=all&~(d|hh|pb);int knownw=0,lows=0,bls=0;int ht[45]{};for(int i=0;i<n;i++)if((bit(i)&(pb|low))){int u=ht[i]=load(T[i]);if(u<0||u>3)return 9;knownw+=u*(u-1)/2;(bit(i)&low?lows:bls)+=u;}
if(!put(48-lows,[&](V v){return v&d?load(v):0;})||!put(10-bls,[&](V v){return v&d?0:load(v);})||!put(9-knownw,[&](V v){int u=load(v);return u*(u-1)/2;}))return 9;
for(int i=0;i<n;i++){V a=bit(i);for(int j=0;j<=i;j++){V zz=a|bit(j);if(!put(need[i][j],[&](V v){return int((v&zz)==zz);}))return 9;}
 if(!put((a&(ww|f)?0:3)-pc(T[i]&ww),[&](V v){return int(bool(v&a)&&!(v&f));}))return 9;
 int bb=a&d?0:a&hh?4:a&low?1+ht[i]:ht[i];if(!put(bb-pc(T[i]&pb),[&](V v){return int(bool(a&v)&&!(v&d));}))return 9;
 if(a&(low|pb)){int qw=(a&low?10:14)-3*ht[i];for(V s=T[i];s;s&=s-1)qw-=ht[lo(s)];if(!put(qw,[&](V v){return (v&a)?load(v):0;}))return 9;}}
std::cout<<"ROWS "<<col.size()<<" "<<rows.size()<<" "<<n<<"\n";for(size_t i=0;i<col.size();i++)std::cout<<col[i].first<<" "<<capex[i]<<"\n";for(auto const&r:rows){std::cout<<r.r;for(auto [j,z]:r.e)std::cout<<" "<<j<<" "<<z;std::cout<<"\n";}std::cout.flush();
 return 0;}

int main(){std::string src;int k,x,y,n;while(std::cin>>src>>k>>x>>y>>n){V t[45],h=0;for(int i=0;i<n;i++){std::cin>>t[i];if(i>=16&&pc(t[i]&65535)==4)h|=bit(i);}long long st[3]{};int z=filt(n,t,bit(x)|bit(y)|(31ULL<<16),127ULL<<21,h,st);if(z)std::cout<<"EMPTY "<<z<<"\n";}}
