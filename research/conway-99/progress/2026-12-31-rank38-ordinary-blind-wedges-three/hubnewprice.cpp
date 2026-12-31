#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;using V=vector<int>;
int pc(U x){return __builtin_popcountll(x);}template<class T>void dump(vector<T>&v){fwrite(v.data(),sizeof(T),v.size(),stdout);}
U K[35],a[25],h[8];int nat[16],P[11],A[]={28,96,1,1,1,2,2,0,0,0,0},ix[35][35],tt,iy[2],lk[6][16],cr[6][35],gg[96],fr[74],nslot;
U bad[35],sl[74],fnear[16],look[16][74],tmask;V rhs,group,off,rows;vector<signed char>vals;int cnt[96];
int r(int v){rhs.push_back(v);return rhs.size()-1;}void add(int i,int v=1){rows.push_back(i);vals.push_back(v);}
void end(int i){off.push_back(rows.size());group.push_back(i);cnt[i]++;}
template<class Fn>void ea(U m,Fn ff){while(m){int i=__builtin_ctzll(m);m&=m-1;ff(i);}}
template<class Fn>void each(U m,Fn ff){ea(m,ff);}
#include "realgram.inc"
#include "precopy.inc"
#include "realfee.inc"
#include "hubdual.inc"
int it=0,calls=0;
long long solve(int budget){
 memset(K,0,sizeof K);memset(bad,0,sizeof bad);memset(cnt,0,sizeof cnt);nslot=0;rhs.clear();group.clear();off.clear();rows.clear();vals.clear();
 const U mask=(1u<<19)-1;for(int i=0;i<16;i++)K[i]=nat[i];
 for(int i=0;i<19;i++)K[16+i]=(a[i]&mask)<<16;for(int x=0;x<8;x++){K[16+x]|=h[x];ea(h[x],[&](int i){K[i]|=1ull<<(16+x);});}
 for(int b=0;b<11;b++)P[b]=a[b+8]&255;if(!reinit35())return 4;
 
 for(int i=0;i<35;i++)for(int j=0;j<=i;j++){
 int v=(i==j?14:2-int(K[i]>>j&1))-pc(K[i]&K[j]);if(v<0)return 1;
 if(v)ix[i][j]=ix[j][i]=r(v);else{bad[i]|=1ull<<j;bad[j]|=1ull<<i;}}
 iy[0]=r(5-3*tt);iy[1]=r(tt);for(auto&v:lk)for(int&x:v)x=r(0);for(auto&v:cr)for(int&x:v)x=r(2);
 for(int &x:gg)x=r(1);tmask=a[8];ea(tmask,[&](int i){ea(tmask&~((2ull<<i)-1),[&](int j){
 if(!(a[i]>>j&1)&&pc(a[i]&a[j])==1)sl[nslot++]=1ull<<i|1ull<<j;});});assert(nslot==74);off.push_back(0);
 vector<int>fs[16];for(int s=0;s<16;s++){U want=(K[s]>>16)&tmask;
 for(int j=0;j<74;j++)if((sl[j]&mask)==want){fs[s].push_back(j);add(gg[j]);add(gg[80+s]);cnt[80+s]++;
 ea(sl[j]&~mask,[&](int i){add(lk[i-19][s],-1);});end(j);}if(fs[s].empty())return 2;}
 int q0[8][8]={};for(int x=0;x<8;x++)for(int y=0;y<x;y++)q0[x][y]=q0[y][x]=2-pc(K[16+x]&K[16+y]); // known K common at x and y 
 U nr[6];for(int i=0;i<6;i++)nr[i]=a[19+i]&mask;map<U,V>sm;for(int j=0;j<74;j++)sm[sl[j]&mask].push_back(j);
 auto generate=[&](int d,U I,U J,int mode){U ib=I|J,raw0=ib<<16,ex=0;ea(raw0,[&](int s){ex|=bad[s];});if(ex&raw0)return;
 V ids;if(mode<74){if(!sm.count(ib&tmask))return;ids=sm.at(ib&tmask);}else ids.push_back(mode);
 for(int s=0;s<8;s++)for(int p=8;p<16;p++){U f=1ull<<s|1ull<<p,raw=f|raw0;
 if((bad[s]>>p&1)||(f&ex))continue;bool ok=true;for(int k=0;k<35;k++)if(pc(K[k]&raw)>2-int(raw>>k&1)){ok=false;break;}if(!ok)continue;
 int allow0=63,allow1=63;
 if(mode<74){P35 z;if(!load35(z,raw))continue;allow0=allow1=0;
 for(int u=0;u<6;u++)for(int e=0;e<=1;e++){bool found=false;for(auto&v:pot[u])if(compatible35(z,v,e)){found=true;break;}if(found)(e?allow1:allow0)|=1<<u;}
 }else{bool exist=0;for(auto&v:pot[mode-74])if(v[0].m==raw)exist=1;if(!exist)continue;}
 V fee;ea(raw,[&](int i){ea(raw&((2ull<<i)-1),[&](int j){fee.push_back(ix[i][j]);});});if(d>=2)fee.push_back(iy[d-2]);
 for(int j:ids){U yy=(j>=74?a[19+j-74]:sl[j])&~mask;
 if(j<74){int yb=yy>>19;if((yb&~allow1)||((63^yb)&~allow0))continue;}int w=10-3*d;ea(J,[&](int b){w-=pc(A[b-8]);});w-=pc(yy&(3u<<23));
 bool wvalid=(w>=0);
 for(int x=0;x<8&&wvalid;x++){int z=2-int(I>>x&1)-pc(K[16+x]&raw)-pc(yy&a[x]);if(z<0||z>w)wvalid=false;}
 if(!wvalid)continue;
 bool pass=true;for(int k=0;k<6;k++)if(j!=74+k&&pc(nr[k]&ib)>2-int(yy>>(19+k)&1)){pass=false;break;}if(!pass)continue;
 // Every named F must admit its actual unfilled slot, also after imposing our Y candidate. Unknowns not rejected on LP status.
 for(int k=0;k<16&&pass;k++){U ff=K[k];int z=2-int(raw>>k&1)-pc(ff&raw);bool avail=false;
 for(int v:fs[k])if(v!=j&&pc(sl[v]&yy)<=z&&(j<74||(int(sl[v]>>(19+j-74)&1)==int(f>>k&1)))){avail=true;break;}
 if(!avail)pass=false;}if(!pass)continue;
 for(int v:fee)add(v);add(gg[j]);
 ea(yy,[&](int y){ea(raw,[&](int v){add(cr[y-19][v]);});});
 if(j>=74){int y=j-74;add(lk[y][s]);add(lk[y][p]);for(int k=0;k<35;k++){int v=int(raw>>k&1)+pc(K[k]&raw);if(v)add(cr[y][k],v);}}
 end(j);}
 }};
 for(U I=0;I<256;I++){int d=pc(I);if(d>2+tt)continue;bool ok=true;ea(I,[&](int x){ea(I&((1<<x)-1),[&](int y){if(!q0[x][y])ok=false;});});if(!ok)continue;
 for(U m=1;m<2048;m++)if(pc(m)==d+1){int g=0;ea(m,[&](int k){g+=pc(A[k]);});if(g<=10-3*d)generate(d,I,m<<8,0);}}
 for(int u=0;u<6;u++){U ib=nr[u];generate(pc(ib&255),ib&255,ib&~255,74+u);}
 for(int i=0;i<96;i++)if(!cnt[i])return 3;fitter f;f.fit(budget);it=f.it;calls=f.calls;return f.YES;
}
int main(int ac,char**av){ios::sync_with_stdio(0);ifstream src("blinddecks.dat");for(int&i:nat)src>>i;int n=0,j,ph,start=ac>2?atoi(av[2]):0,stop=ac>3?atoi(av[3]):INT_MAX;
 while(cin>>j>>tt>>ph){for(U&x:a)cin>>x;for(U&x:h)cin>>x;if(n>=stop)break;if(n++<start)continue;int b=ac>1?atoi(av[1]):45;it=calls=0;auto val=solve(b);cout<<n-1<<" "<<j<<" "<<ph<<" "<<group.size()<<" "<<val<<" "<<it<<" "<<calls<<endl;}}
