#include <bits/stdc++.h>
using namespace std;int sec=1,M[72],G[16];int pc(int x){return __builtin_popcount(x);}
using W83=__uint128_t;
inline W83 bit83(int i){return W83(1)<<i;}inline int count83(W83 a){return __builtin_popcountll((uint64_t)a)+__builtin_popcountll((uint64_t)(a>>64));}
long long vcost;int proven=-1,sweepid=0;int MSIG[5];int maxstar;map<pair<int,int>,int> type83;vector<vector<int>> rel83;
void init83(){if(!rel83.empty())return;ifstream f("pair5-"+to_string(sec)+".dat");int n;assert(f>>n);type83.clear();rel83.assign(n,vector<int>(n));for(int j=0,m,z;j<n;j++){assert(f>>m>>z);type83[{m,z}]=j;}
 for(int i=0;i<n;i++){string s;assert(f>>s);assert(s.size()==i+1);for(int j=0;j<=i;j++)rel83[i][j]=rel83[j][i]=s[j]-48;}}
bool grow83(int val[75][5],int hs[8][5],int perm[5],int nb){
 init83();W83 ALL=(W83(1)<<83)-1,H0=0,H1=0,H2=0,P[5]={},N[5]={},F[16]={};int mv[83],ty[83],zs[83][5],sgN[5]={},lo[83],u0=0;
 for(int i=0;i<5;i++)sgN[i]=MSIG[i];
 for(int a=0;a<83;a++){int m=mv[a]=a<64?M[a+8]:a<75?0:M[a-75],code=0;int pw[]={1,3,9,27,81};for(int i=0;i<5;i++){int v=zs[a][i]=a<75?val[a][i]:hs[a-75][i];code+=(v+1)*pw[perm[i]];if(v>0)P[i]|=bit83(a);if(v<0)N[i]|=bit83(a);}
 auto it=type83.find({m,code});if(it==type83.end())return false;ty[a]=it->second;
 (a<64?H1:a<75?H0:H2)|=bit83(a);for(int j=m;j;j&=j-1)F[__builtin_ctz(j)]|=bit83(a);
 }
 struct L{W83 p,n;int l,h;};vector<L> checks[83];W83 hi[83]={},yes[83]={};
 for(int a=0;a<83;a++){int m=mv[a];int ht=pc(m)/2;
   for(int b=0;b<a;b++){int r=rel83[ty[a]][ty[b]];if(a>=75&&b>=75)r&=1;if(!r)return false;if(r&2)hi[a]|=bit83(b),hi[b]|=bit83(a);if(r==2)yes[a]|=bit83(b),yes[b]|=bit83(a);}
   auto add=[&](W83 p,W83 n,int l,int h){checks[a].push_back({p,n,l,h});};
   add(ALL,0,14-pc(m),14-pc(m));for(int j=0;j<16;j++){int need=2-(m>>j&1)-pc(m&G[j]);add(F[j],0,need,need);}
   if(a>=75){add(H1,0,6,6);add(H0,0,4,4);}
   else{int d=a<64?1:-2;add(H0,H2,d,d);}
   for(int i=0;i<5;i++){
    int z=zs[a][i],s=sgN[i],d=(-8*z-(pc(m)-2*pc(m&s)))/2;
    assert((pc(m)-2*pc(m&s))%2==0);
    add(P[i],N[i],d,d);
    if(z){add(z>0?P[i]:N[i],0,0,0);add(z>0?N[i]:P[i],0,4-ht,4-ht);}
    else{int np=min(3-pc(m&255&~s),3-pc(m&65280&~s));
     int nn=min(3-pc(m&255&s),3-pc(m&65280&s));
     add(P[i],0,0,np);add(N[i],0,0,nn);}
   }
 }
 vector<long long> visited(83);
 for(int t=0;t<32;t++){bool ch=false;
  for(int a=0;a<83;a++){
   W83 l=yes[a],h=hi[a];
   for(auto &k:checks[a]){int v=count83(l&k.p)-count83(h&k.n),w=count83(h&k.p)-count83(l&k.n);if(v>k.h||w<k.l)return false;
      if(v==k.h){h&=~(k.p&~l);l|=k.n&h;}if(w==k.l){h&=~(k.n&~l);l|=k.p&h;}}
   ch|=l!=yes[a]||h!=hi[a];if(l&~h)return false;yes[a]=l;hi[a]=h;
  }
  for(int a=0;a<83;a++)for(int b=0;b<a;b++){W83 wa=bit83(a),wb=bit83(b);bool use=(yes[a]&wb)||(yes[b]&wa),can=(hi[a]&wb)&&(hi[b]&wa);
    int nn=2-pc(mv[a]&mv[b]);int ll=count83(yes[a]&yes[b]),hh=count83(hi[a]&hi[b]);
    int r0=!use&&ll<=nn&&nn<=hh,r1=can&&ll<=nn-1&&nn-1<=hh;
    if(!r0&&!r1)return false;use=!r0;can=r1;
    if(use){ch|=!(yes[a]&wb)||!(yes[b]&wa);yes[a]|=wb;yes[b]|=wa;}
    if(!can){ch|=(hi[a]&wb)||(hi[b]&wa);hi[a]&=~wb;hi[b]&=~wa;}
    int minneed=nn-int(can),maxneed=nn-int(use);
    if(ll==maxneed){auto h1=hi[a],h2=hi[b];hi[a]&=~(yes[b]&~yes[a]);hi[b]&=~(yes[a]&~yes[b]);ch|=h1!=hi[a]||h2!=hi[b];}
    if(hh==minneed){auto w=hi[a]&hi[b];ch|=bool(w&~yes[a])||bool(w&~yes[b]);yes[a]|=w;yes[b]|=w;}
  }
  if(ch)continue;
  // Enumerate bounded local 0/1 stars; any over-budget subtree contributes its full inclusive interval.
  bool more=false;
  for(int a=0;a<83;a++){
   W83 startl=yes[a],starth=hi[a],meet=starth,join=startl;bool found=false;int nodes=0;
   auto addsolution=[&](W83 l,W83 h){found=true;meet&=l;join|=h;};
   auto rec=[&](auto&&self,W83 l,W83 h)->void{
    if(found&&meet==startl&&join==starth)return;
    if(++nodes>maxstar){addsolution(l,h);return;}
    long long best=1ll<<62;W83 options=0;int tgt=0;bool branchneg=false;
    for(int r=0;r<10;r++){
     W83 ol=l,oh=h;best=1ll<<62;options=0;
     for(auto &k:checks[a]){int v=count83(l&k.p)-count83(h&k.n),w=count83(h&k.p)-count83(l&k.n);if(v>k.h||w<k.l)return;
       if(v==k.h){h&=~(k.p&~l);l|=k.n&h;}if(w==k.l){h&=~(k.n&~l);l|=k.p&h;}
       if(k.n||k.h!=k.l)continue;W83 can=k.p&h&~l;int len=count83(can),need=k.h-count83(l&k.p);
       if(len<2||need<=0||need>=len)continue;
       long long nc=1;for(int i=1;i<=min(need,len-need);i++){nc=nc*(len-i+1)/i;if(nc>1000000)break;}
       if(nc<best){best=nc;options=can;branchneg=need>len/2;tgt=branchneg?len-need:need;}
     }
     if(l==ol&&h==oh)break;
    }
    if(l&~h)return;if(l==h){for(auto&k:checks[a]){int v=count83(l&k.p)-count83(l&k.n);if(v<k.l||v>k.h)return;}addsolution(l,h);return;}
    // options must refer to the last propagated domains, not a stale earlier pass.
    if(!options||(options&(h&~l))!=options){W83 p=(h&~l)&-(h&~l);self(self,l|p,h);self(self,l,h^p);return;}
    if(best>15){W83 p=options&-options;self(self,l|p,h);self(self,l,h^p);return;}
    auto sel=[&](auto&&sel,W83 q,W83 pick,int count)->void{
      if(found&&meet==startl&&join==starth)return;
      if(!count){W83 v=branchneg?options^pick:pick;self(self,l|v,h&~(options^v));return;}
      if(count83(q)<count)return;W83 p=q&-q;sel(sel,q^p,pick|p,count-1);sel(sel,q^p,pick,count);
    };sel(sel,options,0,tgt);
   };
   rec(rec,startl,starth);visited[a]+=nodes;vcost+=nodes;
   if(!found){proven=a;return false;}if(meet!=startl||join!=starth)more=true;
   yes[a]=meet;hi[a]=join;
  }
  if(!more)break;
 }
 return true;
}
int main(int argc,char**argv){int ix=atoi(argv[1]);maxstar=atoi(argv[2]);ifstream f("deckinput_full.txt");string l;for(int i=0;i<3;i++)getline(f,l);for(int i=0;i<=ix;i++)for(int &v:M)f>>v;
 int c[]={43,86,89,101,149,172,178,202};for(int i=0;i<8;i++){G[8+i]=c[i];for(int j=0;j<8;j++)if(c[i]>>j&1)G[j]|=1<<(8+i);}
 vector<int> sm={11730,14802,7850,11670,29289,14682,30810,29259,30795};sort(sm.begin(),sm.end());int ixB[]={0,2,3,6,7};for(int i=0;i<5;i++)MSIG[i]=sm[ixB[i]];
 set<int> all={0};for(int i=8;i<72;i++)all.insert(M[i]);vector<int> ms(all.begin(),all.end());int h[8][5]={},perm[]={0,1,2,3,4};
 int low=argc>3?atoi(argv[3]):0,up=argc>4?atoi(argv[4]):200000;
 for(int n=0;getline(cin,l);n++){if(n<low||n>=up)continue;istringstream si(l);int order[75]={};for(auto &u:order)assert(si>>u);map<int,vector<int>> by;for(int a=0;a<75;a++)by[a<64?M[a+8]:0].push_back(a);int val[75][5]={};
  for(int v:order){int m=ms.at(v/243),z=v%243;auto&w=by[m];assert(!w.empty());int a=w.back();w.pop_back();for(auto &k:val[a]){k=z%3-1;z/=3;}}
  vcost=0;proven=-1;bool ok=grow83(val,h,perm,0);cout<<n<<" "<<ok<<" "<<proven<<" "<<vcost<<endl;
 }}
