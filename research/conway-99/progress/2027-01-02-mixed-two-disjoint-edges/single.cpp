#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using A=array<int,14>;int d[16],f[14],pin[14],p0[4],h[8],c[65536],E,sp,sm;int bc(int m){return __builtin_popcount((unsigned)m);}long long C[11];int mode;long long freq[256]{};
map<int,vector<A>> rows[2];
void half(int sh,vector<int>const&ms){
 A vals{},ord{};int n=0;vector<int> opt[14];int prior=0;
 for(int i=7*sh;i<7*(1+sh);i++)if(pin[i]>=0){prior|=d[pin[i]]&E;vals[i]=-pin[i]-1;}
 for(int i=7*sh;i<7*(1+sh);i++)if(pin[i]<0){
 int need=0;for(int k=0;k<4;k++)if(f[i]>>p0[k]&1)need|=1<<pin[p0[k]];
 for(int m:ms)if((m&(65535^E))==need &&!(m&prior)){
 bool ok=true;for(int u=0;u<16;u++)if(bc(d[u]&m)>2-(m>>u&1))ok=false;
 if(ok)opt[i].push_back(m);}
 ord[n++]=i;}
 sort(ord.begin(),ord.begin()+n,[&](int a,int b){return opt[a].size()< opt[b].size();});
 auto go=[&](auto&&self,int i,int seen)->void{if(i==n){
 int w=E^seen;int b=bc(w&255);if(b>1||b!=bc(w>>8))return;
 if(b&&d[__builtin_ctz(w&255)]&w)return;
 rows[sh][w].push_back(vals);return;}
 int u=ord[i];for(int m:opt[u])if(c[m]&&!(m&seen)){c[m]--;vals[u]=m;self(self,i+1,seen|(m&E));c[m]++;}};
 go(go,0,prior);
}
extern "C" int possible(int,U*,U*,const U*,int,const int*);
bool full(A a,A b,int key,int host,int w){
 int ids[14],n=24;U g[64]{},k[64]{},fs[2]{},hh=0xff0000,ord=65535;int v[14],cap[14]{};
 for(int i=0;i<16;i++)g[i]=d[i];for(int i=16;i<24;i++)g[i]=h[i-16];
 auto add=[&](int i,int j){g[i]|=1ULL<<j;g[j]|=1ULL<<i;};
 for(int i=0;i<14;i++){int m=v[i]=i<7?a[i]:b[i];if(m<0){ids[i]=-m-1;continue;}int cnt=1;for(int j=0;j<i;j++)cnt+=v[j]==m;if(cnt>c[m])return false;
 if(bc(m)==4)ids[i]=16+int(find(h,h+8,m)-h);else ids[i]=n++;g[ids[i]]=m;}
 for(int i=16;i<n;i++)for(int q=g[i]&ord;q;q&=q-1)add(i,__builtin_ctz(q));
 for(int i=0;i<14;i++){fs[i>=7]|=1ULL<<ids[i];for(int j=0;j<i;j++)if(f[i]>>j&1)add(ids[i],ids[j]);}
 U S=fs[0]|fs[1];
 for(int i=0;i<n;i++){if(i>=16 && (i<24 ? (g[i]&hh)!=0:0))return false;
 if((S>>i&1)&&__builtin_popcountll(g[i]&S)!=4)return false;
 for(int j=0;j<i;j++)if(__builtin_popcountll(g[i]&g[j])>2-int(g[i]>>j&1))return false;
 }
 int cnts[4]{},nn=0;for(int i=0;i<14;i++)if(v[i]<0){int x=ids[i],df=x>=8?1:-1,ff=i<7?1:-1;U p=0;
for(int j=0;j<n;j++){int z=(j==x?3:-(g[x]>>j&1))+df*(j<8?1:j<16?-1:0)-ff*(int(fs[0]>>j&1)-int(fs[1]>>j&1));if(z==1)p|=1ULL<<j;}assert(__builtin_popcountll(p)==7);
int e=0;for(U y=p;y;y&=y-1)e+=__builtin_popcountll(g[__builtin_ctzll(y)]&p);assert(e>=2&&e<=8);cnts[nn++]=e/2-1;}sort(cnts,cnts+4);int fw=0;for(int e:cnts)fw=fw*4+e;freq[fw]++;C[4]++;if(mode){for(int i=0;i<n;i++)k[i]=i<16?(1ULL<<n)-1:i<24?0xffffff:65535;for(int i=0;i<14;i++)k[ids[i]]|=S;
 int z[]={0};if(!possible(n,g,k,fs,1,z))return false;}
 C[5]++;if(mode>=2){cout<<"BOARD "<<key<<" "<<host<<" "<<w;for(auto m:v)cout<<" "<<m;cout<<"\n";}return true;
}
int main(int argc,char**argv){mode=argc>1?atoi(argv[1]):0;int minB=argc>2?atoi(argv[2]):0,maxB=argc>3?atoi(argv[3]):37,rmax=argc>4?atoi(argv[4]):5000;
 for(auto& g:f)cin>>g;for(auto& g:d)cin>>g;for(auto&k:p0)cin>>k;
 int N,R;cin>>N>>R;vector<array<int,4>>B(N);for(auto&m:B)for(auto&i:m)cin>>i;vector<array<int,8>>H(R);for(auto&m:H)for(auto&i:m)cin>>i;
 for(int key=minB;key<=maxB;key++){auto p=B[key];fill(pin,pin+14,-1);E=65535;for(int i=0;i<4;i++){pin[p0[i]]=p[i];E^=(1<<p[i]);}
 for(int r=0;r<min(R,rmax);r++){copy_n(H[r].begin(),8,h);vector<int>ms{0};c[0]=11;
 for(int i=0;i<8;i++)for(int j=8;j<16;j++){int m=(1<<i)|(1<<j);int v=2-(d[i]>>j&1);for(auto t:h)if((m&t)==m)v--;if((c[m]=v))ms.push_back(m);}
 for(int m:h){c[m]=1;ms.push_back(m);}
 for(auto&x:rows)x.clear();half(0,ms);half(1,ms);
 for(auto&[w,l]:rows[0])if(rows[1].count(w))for(auto a:l)for(auto b:rows[1][w]){C[3]++;full(a,b,key,r,w);}
 }
 cout<<"END "<<key;for(auto v:C)cout<<" "<<v;cout<<" FREQ";for(int i=0;i<256;i++)if(freq[i])cout<<" "<<i<<":"<<freq[i];cout<<"\n"<<flush;}
}
