#include "prop.hpp"
M rd(){string s;cin>>s;auto p=s.find(':');return M(stoull(s.substr(0,p),nullptr,16))<<64 | stoull(s.substr(p+1),nullptr,16);}
using U=uint64_t;int n0,rootO,mid,nf,ix,IX[50],N,prI[2],tag;M origI;U all,RR,initI,PN[2],NN[2],delta[2],bits[46];int bc(U x){return __builtin_popcountll(x);}int nneg[2][46];long long nodes,leaf,keep;bool dump;
struct Q{U lo[46]={},hi[46]={};};
bool as(Q&b,int i,U yes,U no,int&ch){yes&=~b.lo[i];no&=b.hi[i];if((yes&~b.hi[i])||(no&b.lo[i])||(yes&no))return false;ch+=bc(yes)+bc(no);b.lo[i]|=yes;b.hi[i]&=~no;for(U u=yes;u;u&=u-1)b.lo[__builtin_ctzll(u)]|=bits[i];for(U u=no;u;u&=u-1)b.hi[__builtin_ctzll(u)]&=~bits[i];return true;}
bool qa(Q&b,int i,U s,int l,int h,int&ch){int a=bc(b.lo[i]&s),v=bc(b.hi[i]&s);if(a>h||v<l)return false;return as(b,i,v==l?(b.hi[i]&s):0,a==h?(s&~b.lo[i]):0,ch);}
bool go(Q&b){
 for(int it=0;it<15;it++){int ch=0;
  for(int i=0;i<N;i++){
   if(IX[i]!=rootO&&!(bits[i]&RR)&&!qa(b,i,RR,2,2,ch))return false;
   for(int e=0;e<2;e++)if(!qa(b,i,NN[e],nneg[e][i],nneg[e][i],ch))return false;
   if(!(bits[i]&initI))for(int e=0;e<2;e++)if(!qa(b,i,delta[e],0,1,ch))return false;
  }
  for(int i=1;i<N;i++)for(int j=0;j<i;j++){U a=b.lo[i]&b.lo[j];int l=bc(a),e=!!(b.lo[i]&bits[j]);if(l>2-e)return false;if(l==2&&!as(b,i,0,bits[j],ch))return false;
   if(l==2-e&&(!as(b,i,0,b.lo[j]&~a,ch)||!as(b,j,0,b.lo[i]&~a,ch)))return false;}
  if(!ch)break;}return true;}
void dfs(Q b,board&glob){nodes++;if(!go(b))return;
 int k=-1,mn=1000;vector<U>L;for(U u=initI&(~RR);u;u&=u-1){int i=__builtin_ctzll(u);if(IX[i]==rootO)continue;U on=b.lo[i]&RR,can=b.hi[i]&RR;if(on==can)continue;vector<U> cand;
  for(U x=can;x;x&=x-1){int a=__builtin_ctzll(x);for(U y=can&(bits[a]-1)&~b.lo[a];y;y&=y-1){int z=__builtin_ctzll(y);U key=bits[a]|bits[z];if((on&key)!=on)continue;
   if(bc(b.lo[a]&b.lo[z]&~bits[i])>1)continue;cand.push_back(key);}}
  if(cand.empty())return;if(cand.size()<mn){mn=cand.size();k=i;L=cand;}}
 if(k<0){leaf++;for(int i=0;i<N;i++)if(b.lo[i]!=b.hi[i])abort();board g=glob;
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(b.lo[i]&bits[j])g.lo[IX[i]]|=bit(IX[j]);else g.hi[IX[i]]&=~bit(IX[j]);
  if(prop(g))return;keep++;if(dump){cout<<ix<<" "<<n*100;for(W w:F){cout<<" F "<<w.q<<" "<<w.cost<<" ";pr(w.po);cout<<" ";pr(w.ne);}cout<<" A";for(int i=0;i<99;i++){cout<<" ";pr(g.lo[i]);cout<<" ";pr(g.hi[i]);}cout<<" Info "<<rootO<<" "<<mid<<" "<<keep<<endl;}return;}
 for(U key:L){int ch=0;Q a=b;if(as(a,k,key,RR&~key,ch))dfs(a,glob);}}
int main(int argc,char**argv){dump=argc>1;while(cin>>ix>>n>>rootO>>mid>>nf>>n0){F.clear();origI=0;for(int i=0;i<n0;i++){int a;cin>>a;origI|=bit(a);}for(int i=0;i<nf;i++){W w;cin>>w.q>>w.cost;w.po=rd();w.ne=rd();w.roots=i<4?(i%2?34:9):0;for(int v=0;v<99;v++)w.f[v]=!!(w.po&bit(v))-!!(w.ne&bit(v));F.push_back(w);}
 board g;for(int i=0;i<99;i++){g.lo[i]=rd();g.hi[i]=rd();}M R=g.lo[rootO],sg=origI|R;for(int i=0;i<7;i++){int a,c;cin>>a>>c;g.hi[a]&=~R|bit(c);g.hi[c]&=~R|bit(a);g.lo[a]|=bit(c);g.lo[c]|=bit(a);}N=0;for(M y=sg;y;y&=y-1)IX[N++]=first(y);auto maskF=[&](M u){U w=0;for(int i=0;i<N;i++)if(u&bit(IX[i]))w|=U(1)<<i;return w;};
 RR=maskF(R);initI=maskF(origI);all=(U(1)<<N)-1;Q b;for(int e=0;e<2;e++){NN[e]=maskF(F[e].ne);PN[e]=maskF(F[e].po);}delta[0]=delta[1]=0;for(int i=0;i<N;i++){int x=IX[i];bits[i]=U(1)<<i;b.lo[i]=maskF(g.lo[x]);b.hi[i]=maskF(g.hi[x]);int z=F[0].f[x]-F[1].f[x];if(z)delta[z<0]|=bits[i];for(int e=0;e<2;e++)nneg[e][i]=2+4*F[e].f[x]+bc(b.lo[i]&PN[e]);}
  nodes=leaf=keep=0;dfs(b,g);cerr<<ix<<" "<<rootO<<" "<<mid<<" "<<nodes<<" "<<leaf<<" "<<keep<<endl;}}
