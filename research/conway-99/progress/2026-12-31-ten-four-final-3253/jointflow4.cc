#include<bits/stdc++.h>
using namespace std;using U=uint32_t;using V=vector<int>;int bc(U m){return __builtin_popcount(m);}vector<int> bank[8][64],base[19];const int m=27;int C[27],cc[19],capp[19][19],colcap[8][8],mix[19][8],sg[8],rw[8],cw[8],tgt[19],pos,ga[10],geo[8],fi[19],f4,cap4[10];int nodes,limit,gseen;
#include "bsstrong.inc"
#include "flowlocal.inc"
int ep=0;struct BankCache{int ep=0;V v;};unordered_map<int,BankCache> wcaches[8];
V& colopts(int a,int c){int u=(c<<8)|geo[a];auto&b=wcaches[a][u];if(b.ep!=ep){b.ep=ep;b.v.clear();for(int m:bank[a][c])if(portsOK(19+a,m))b.v.push_back(m);}return b.v;}
int ok(int a,int x,int b,int y){if(a>b)return ok(b,y,a,x);if(b<19)return bc(x&y)<=capp[a][b];if(a>=19)return bc(x&y)<=colcap[a-19][b-19];b-=19;int e=x>>b&1;return e==(y>>a&1)&&bc(y&cc[a])+bc(x&geo[b])+e<=mix[a][b];}
struct Board{array<V,27> d;};
#include "certwing4.inc"
void pick( V&v, const function<bool(int)>&good){v.erase(remove_if(v.begin(),v.end(),[&](int x){return !good(x);}),v.end());}
int finish(const Board&b){int cn=0,ab[10]={};int full=f4;for(int i=0;i<19;i++){int h=b.d[i][0];int num=bc(h)+bc(fi[i]);if(num>4||num&1)return 0;if(num==4){if(++cn>full)return 0;int t=h|(fi[i]<<8);for(int a=t;a;a&=a-1)if(++ab[__builtin_ctz(a)]>cap4[__builtin_ctz(a)])return 0;}}
return extdata.empty()?1:realwing(b);}
int solve(Board st){if(++nodes>limit)return -1;auto&D=st.d;bool changed=1;
while(changed){changed=0;for(int a=0;a<27;a++)if(D[a].empty())return 0;if(!checkPSD(D))return 0;
 for(int a=0;a<19;a++)for(int b=0;b<8;b++){int f[2]={20,20},h[2]={20,20};auto&X=D[a];auto&Y=D[19+b];for(int x:X){int e=x>>b&1;f[e]=min(f[e],bc(x&geo[b]));}for(int y:Y){int e=y>>a&1;h[e]=min(h[e],bc(y&cc[a]));}
 auto nx=remove_if(X.begin(),X.end(),[&](int x){int e=x>>b&1;return e+bc(x&geo[b])+h[e]>mix[a][b];});if(nx!=X.end()){X.erase(nx,X.end());changed=1;if(X.empty())return 0;}
 auto ny=remove_if(Y.begin(),Y.end(),[&](int y){int e=y>>a&1;return e+bc(y&cc[a])+f[e]>mix[a][b];});if(ny!=Y.end()){Y.erase(ny,Y.end());changed=1;if(Y.empty())return 0;}
 }
 // All same-side common-neighbor constraints; inexpensive unless both domains are huge.
 for(int a=0;a<27;a++)for(int b=a+1;b<(a<19?19:27);b++){auto&X=D[a];auto&Y=D[b];int cap=a<19?capp[a][b]:colcap[a-19][b-19];if(cap<0)return 0;if(X.size()*Y.size()>16000)continue;
 auto nx=remove_if(X.begin(),X.end(),[&](int x){for(int y:Y)if(bc(x&y)<=cap && comp(a,x,b,y))return false;return true;});if(nx!=X.end()){X.erase(nx,X.end());changed=1;if(X.empty())return 0;}auto ny=remove_if(Y.begin(),Y.end(),[&](int y){for(int x:X)if(bc(x&y)<=cap && comp(a,x,b,y))return false;return true;});if(ny!=Y.end()){Y.erase(ny,Y.end());changed=1;if(Y.empty())return 0;}
 }
}
int a=-1;for(int i=0;i<27;i++)if(D[i].size()>1&&(a<0||D[i].size()<D[a].size()))a=i;if(a<0)return finish(st);
V outer=D[a];for(int h:outer){D[a]={h};int r=solve(st);if(r)return r;}return 0;}
int main(int ac,char**av){limit=ac>1?atoi(av[1]):256;ofstream out(string(av[3])+".pending");int i,t;while(cin>>i>>t){
for(int &z:tgt)cin>>z;for(int&z:C)cin>>z;for(auto &r:g12)for(auto &v:r)cin>>v;for(auto &r:fld)for(auto &v:r)cin>>v;for(int a=0;a<19;a++){int n;cin>>n;base[a].resize(n);for(int&z:base[a])cin>>z;cc[a]=C[a+8]>>8;fi[a]=cc[a]&3;for(int b=0;b<19;b++)capp[a][b]=2-(cc[a]>>b&1)-bc(C[a+8]&C[b+8]);}
pos=0;for(int a=0;a<8;a++){for(V&r:bank[a])r.clear();int n;cin>>rw[a]>>cw[a]>>sg[a]>>n;if(sg[a]>0)pos|=1<<a;for(int b=0;b<19;b++)mix[b][a]=2-(C[b+8]>>cw[a]&1);for(int j=0,x,c;j<n;j++)cin>>x>>c,bank[a][c].push_back(x);}
for(auto&vec:remaining){vec.clear();int nn;cin>>nn;for(int k=0;k<nn;k++){Rt x;cin>>x.wing>>x.b>>x.leaf>>x.cap;vec.push_back(x);}}transPrepare();ep++;for(int a=0;a<19;a++)pick(base[a],[&](int h){return portsOK(a,h);});loadExt();setup(1);for(auto&u:colSk)u.clear();int no;cin>>no;long long eff=0,fail=0,pass=0,unk=0,nn=0;
for(int q=0;q<no;q++){uint64_t wd;cin>>wd;fill(ga,ga+10,0);int it=0;for(int a=0;a<10;a++)for(int b=0;b<a;b++,it++)if(wd>>it&1)ga[a]|=1<<b,ga[b]|=1<<a;
Board st;bool good=1;int eo=0;for(int a=0;a<10;a++){eo+=bc(ga[a])/2;cap4[a]=2-bc(ga[a])/2;}f4=5-eo/4;
for(int a=0;a<8;a++){geo[a]=ga[a]&255;int c=4*(5*(bc(ga[a])/2)+bc(ga[a]&pos))+(ga[a]>>8);if(bank[a][c].empty()){good=0;break;}st.d[a+19]=colopts(a,c);if(st.d[a+19].empty()){good=0;break;}}
if(!good)continue;for(int a=0;a<8;a++){if(bc(ga[a])==4){--f4;for(int y=ga[a];y;y&=y-1)--cap4[__builtin_ctz(y)];}}
for(int a=0;a<8;a++)for(int b=0;b<8;b++)colcap[a][b]=2-(ga[a]>>b&1)-bc(geo[a]&geo[b])-(cw[a]==cw[b]);
for(int a=0;a<19;a++){if(a<2){int vv=ga[a+8]&255;if(!binary_search(base[a].begin(),base[a].end(),vv)){good=0;break;}st.d[a]={vv};}else st.d[a]=base[a];
 auto&d=st.d[a];auto last=remove_if(d.begin(),d.end(),[&](int k){if(2*bc(k&pos)-bc(k)!=tgt[a])return true;int o=k|(fi[a]<<8),bs=bc(o);if((bs&1)||bs>4)return true;if(bs==4){if(!f4)return true;for(int u=o;u;u&=u-1)if(cap4[__builtin_ctz(u)]<=0)return true;}
 for(int c=0;c<4;c++){int sum=0;for(int z=0;z<8;z++)if(cw[z]==c)sum+=k>>z&1;int mx=2-((C[a+8]>>c)&1)-bc(C[c]&C[a+8]);if(sum>mx)return true;}return false;});d.erase(last,d.end());if(d.empty()){good=0;break;}}
if(!good)continue;eff++;setup(0);if(models[0][0].fail||models[0][1].fail){fail++;continue;}for(int a=0;a<27;a++)if(a>=2)pick(st.d[a],[&](int m){auto*s=price(a,m);return s->s[0].d>=0&&s->s[1].d>=0;});nodes=0;int r=solve(st);if(r)out<<i<<" "<<t<<" "<<wd<<" "<<r<<" "<<nodes<<endl;nn+=nodes;if(r<0)unk++;else if(r)pass++;else fail++;}
cout<<i<<" "<<t<<" "<<no<<" "<<eff<<" "<<fail<<" "<<unk<<" "<<pass<<" "<<nn<<endl;cerr<<"WING "<<i<<" "<<t<<" "<<calls<<" "<<tests<<" "<<deadcause[0]<<" "<<deadcause[1]<<endl;}}
