#include "prop.hpp"
M rd(istream& is){string s;is>>s;auto p=s.find(':');return M(stoull(s.substr(0,p),nullptr,16))<<64 | stoull(s.substr(p+1),nullptr,16);}
using U=uint64_t;struct pre{int n;vector<int>I;vector<W> fs;board b;};map<int,pre> S;int ip[52],I[52],N,ix,vs,rows;U bitv[52],V[52],ban[52],Bset[4],full,dom,fix,possible;int req[4];int bc(U x){return __builtin_popcountll(x);}bool dump;board G;vector<U> out;
void search(U lo,U hi){while(true){if(lo&~hi)return;bool ch=false;U forb=0;for(U uv=lo;uv;uv&=uv-1)forb|=ban[__builtin_ctzll(uv)];if(hi&forb){hi&=~forb;ch=true;}
 for(int i=0;i<4;i++){U m=lo&Bset[i],l=hi&Bset[i];int a=bc(m),b=bc(l),k=req[i];if(a>k||b<k)return;if(a==b)continue;U f=l&~m;
  if(a==k){hi&=~f;ch=true;}else if(b==k){lo|=f;ch=true;}}
 if(!ch)break;}if(lo&~hi)return;
 for(int i=0;i<N;i++)if(bc(lo&V[i])>2-!!(lo&bitv[i]))return;
 if(lo==hi){out.push_back(lo);return;}
 int best=68;U candid=hi&~lo;for(int i=0;i<4;i++){U v=Bset[i]&hi&~lo;if(v&&bc(v)<best){best=bc(v);candid=v;}}U z=candid&(-candid);search(lo|z,hi);search(lo,hi&~z);}
int main(int argc,char**argv){dump=argc>1;ifstream f("HtTwoFill.in");int nf,n,k;while(f>>ix>>n>>k){pre p{};p.n=n;for(int j=0;j<k;j++){int x;f>>x;p.I.push_back(x);}f>>nf;for(int j=0;j<nf;j++){W w;f>>w.q>>w.cost;w.po=rd(f);w.ne=rd(f);w.roots=j<4?(j%2?34:9):0;for(int t=0;t<99;t++)w.f[t]=!!(w.po&bit(t))-!!(w.ne&bit(t));p.fs.push_back(w);}for(int t=0;t<99;t++){p.b.lo[t]=rd(f);p.b.hi[t]=rd(f);}S[ix]=p;}int uid=0;
 while(cin>>ix>>N){uid++;pre &p=S.at(ix);for(int j=0;j<N;j++){cin>>I[j];if(I[j]!=p.I[j])abort();bitv[j]=U(1)<<j;}full=(U(1)<<N)-1;M reg=0;for(int j=0;j<N;j++)reg|=bit(I[j]);F=p.fs;G=p.b;
  for(int j=0;j<N;j++){string w;cin>>w;V[j]=stoull(w,nullptr,16);for(int t=0;t<N;t++){if(V[j]&bitv[t])G.lo[I[j]]|=bit(I[t]);else G.hi[I[j]]&=~bit(I[t]);}}
  if(prop(G)){cout<<uid<<" "<<ix<<" prop"<<endl;continue;}
  auto enc=[&](M v){U s=0;for(int j=0;j<N;j++)if(v&bit(I[j]))s|=bitv[j];return s;};
  Bset[0]=enc(G.lo[0]);Bset[1]=enc(G.lo[1]);Bset[2]=enc(F[0].ne);Bset[3]=enc(F[1].ne);vector<vector<U>> R;int sum=0;bool bad=false;vector<int> O;
  for(vs=0;vs<99;vs++)if(!(reg&bit(vs))){O.push_back(vs);req[0]=req[1]=2;req[2]=2+pop(G.lo[vs]&F[0].po);req[3]=2+pop(G.lo[vs]&F[1].po);for(int i=0;i<N;i++){ban[i]=0;for(int j=0;j<N;j++)if(i!=j&&pop(G.lo[I[i]]&G.lo[I[j]]&~bit(vs))>=2-!!(V[i]&bitv[j]))ban[i]|=bitv[j];}
   out.clear();search(enc(G.lo[vs]),enc(G.hi[vs]));if(out.empty()){cout<<uid<<" "<<ix<<" empty "<<vs<<endl;bad=true;break;}sum+=out.size();R.push_back(out);}
  if(!bad){cout<<uid<<" "<<ix<<" ok "<<sum<<endl;if(dump){ofstream outs("Ht40FullWords.dat",ios::app);outs<<uid<<" "<<ix;for(auto&v:R){outs<<" "<<v.size();for(U x:v)outs<<" "<<hex<<x<<dec;}outs<<'\n';}}}}
