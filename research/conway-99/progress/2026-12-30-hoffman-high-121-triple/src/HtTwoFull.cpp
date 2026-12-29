#include "prop.hpp"
M rd(){string s;cin>>s;auto p=s.find(':');return M(stoull(s.substr(0,p),nullptr,16))<<64 | stoull(s.substr(p+1),nullptr,16);}
using U=uint64_t;int ix,N,IX[52],nf,nb,cost[52][12],tlim[52][12],kmap[52],mflag[52],maxn,limit;U R[2],bits[52],set0[12];board glob;long long nodes=0,leaves=0,good7=0;bool dump;int cap=7;
struct Q{U lo[52]={},hi[52]={};};
int bc(U x){return __builtin_popcountll(x);}
bool as(Q&b,int i,U yes,U no,int &ch){yes&=~b.lo[i];no&=b.hi[i];if((yes&~b.hi[i])||(no&b.lo[i])||(yes&no))return false;ch+=bc(yes)+bc(no);b.lo[i]|=yes;b.hi[i]&=~no;for(U u=yes;u;u&=u-1)b.lo[__builtin_ctzll(u)]|=bits[i];for(U u=no;u;u&=u-1)b.hi[__builtin_ctzll(u)]&=~bits[i];return true;}
bool qa(Q&b,int i,U s,int l,int h,int&ch){int a=bc(b.lo[i]&s),v=bc(b.hi[i]&s);if(a>h||v<l)return false;return as(b,i,v==l?b.hi[i]&s:0,a==h?s&~b.lo[i]:0,ch);}
bool go(Q&b){for(int k=0;k<15;k++){int ch=0;for(int i=0;i<N;i++)for(int a=0;a<nb;a++)if(!qa(b,i,set0[a],cost[i][a],tlim[i][a],ch))return false;
 for(int i=1;i<N;i++)for(int j=0;j<i;j++){U u=b.lo[i]&b.lo[j];int k=bc(u),e=!!(b.lo[i]&bits[j]);if(k>2-e)return false;if(k==2&&!as(b,i,0,bits[j],ch))return false;if(k==2-e&&(!as(b,i,0,b.lo[j]&~u,ch)||!as(b,j,0,b.lo[i]&~u,ch)))return false;}
 if(!ch)break;}return true;}
int rank7(Q&b){int a[52][52];for(int i=0;i<N;i++)for(int j=0;j<N;j++)a[i][j]=i==j?0:b.lo[i]&bits[j]?6:1;int k=0,inv[]={0,1,4,5,2,3,6};
 for(int i=0;i<N;i++){int t=k;while(t<N&&!a[t][i])t++;if(t==N)continue;for(int j=i;j<N;j++)swap(a[t][j],a[k][j]);for(int x=k+1;x<N;x++)if(a[x][i]){int mul=inv[a[k][i]]*a[x][i]%7;for(int j=i;j<N;j++)a[x][j]=(a[x][j]+7*(a[k][j]!=0)*7-mul*a[k][j])%7;}if(++k>38)return k;}return k;}
void dfs(Q b){if(limit&&nodes>=limit)return;nodes++;if(!go(b))return;int ri=-1,rj=-1,best=10000000;
 for(int i=0;i<N;i++){U f=b.lo[i]^b.hi[i];if(!f)continue;int q=bc(f);for(int a=0;a<nb;a++){U j=f&set0[a];if(!j)continue;int sz=bc(j),lo=cost[i][a]-bc(set0[a]&b.lo[i]),hi=tlim[i][a]-bc(set0[a]&b.lo[i]);if(hi!=lo||lo<1||lo>=sz)continue;int cost=10*sz+min(lo,sz-lo)+q;if(cost<best){best=cost;ri=i;rj=__builtin_ctzll(j);}}if(bc(f)+200<best){best=bc(f)+200;ri=i;rj=__builtin_ctzll(f);}}
 if(ri<0){leaves++;good7++;if(dump){cout<<ix<<" "<<N;for(int i=0;i<N;i++)cout<<" "<<IX[i];for(int i=0;i<N;i++)cout<<" "<<hex<<b.lo[i]<<dec;cout<<endl;}return;}
 Q a=b;int ch=0;if(as(a,ri,bits[rj],0,ch))dfs(a);ch=0;if(as(b,ri,0,bits[rj],ch))dfs(b);}
int main(int argc,char**argv){limit=argc>1?atoi(argv[1]):5000;dump=argc>2;while(cin>>ix>>n>>N){for(int i=0;i<N;i++){cin>>IX[i];bits[i]=U(1)<<i;}cin>>nf;F.clear();for(int j=0;j<nf;j++){W w;cin>>w.q>>w.cost;w.po=rd();w.ne=rd();for(int i=0;i<99;i++)w.f[i]=!!(w.po&bit(i))-!!(w.ne&bit(i));F.push_back(w);}for(int i=0;i<99;i++){glob.lo[i]=rd();glob.hi[i]=rd();}auto fx=[&](M m){U w=0;for(int j=0;j<N;j++)if(m&bit(IX[j]))w|=bits[j];return w;};Q b;for(int i=0;i<N;i++){b.lo[i]=fx(glob.lo[IX[i]]);b.hi[i]=fx(glob.hi[IX[i]]);}nb=0;
 for(int a:{0,1}){set0[nb]=fx(glob.lo[a]);for(int i=0;i<N;i++)cost[i][nb]=tlim[i][nb]=IX[i]==a?14:(glob.lo[a]&bit(IX[i])?1:2);nb++;}
 for(int a=0;a<2;a++){W&w=F[a];set0[nb]=fx(w.ne);for(int i=0;i<N;i++)cost[i][nb]=tlim[i][nb]=2+4*w.f[IX[i]]+pop(glob.lo[IX[i]]&w.po);nb++;}
 for(int a=2;a<nf&&nb<11;a++){W&w=F[a];U po=fx(w.po);if(bc(po)<pop(w.po))continue;set0[nb]=po;for(int i=0;i<N;i++){int j=IX[i];int l=0,h=pop(w.po);if(w.cost==21&&w.f[j]==-1)l=h=2;if(w.cost==21&&w.f[j]==1){int r=a==2?0:1,q=a==2?3:5;l=h=(j==r||j==q);}if(w.cost==21&&w.f[j]==0)h=2;if(w.cost==27&&w.f[j]==1)h=1;cost[i][nb]=l;tlim[i][nb]=h;}nb++;}
 nodes=leaves=good7=0;dfs(b);cerr<<ix<<" "<<N<<" "<<nodes<<" "<<leaves<<" "<<good7<<endl;}}
