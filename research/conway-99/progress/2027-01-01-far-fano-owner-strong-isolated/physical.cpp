#include <bits/stdc++.h>
using namespace std;using U=unsigned long long;using B=unsigned __int128;
constexpr B bt(int i){return B(1)<<i;}constexpr B all=bt(99)-1,root=bt(14)-1,br=(bt(84)-1)^root,blind=all^(bt(84)-1),com=bt(91)-bt(86);
int pc(B b){return __builtin_popcountll((U)b)+__builtin_popcountll((U)(b>>64));}int ix(B x){return(U)x?__builtin_ctzll((U)x):64+__builtin_ctzll((U)(x>>64));}
#define EACH(i,m) for(B _##i=(m),i;_##i&&((i=ix(_##i)),1);_##i&=_##i-1)
struct World{B e[99]{},u[99]{},p[3]{},n[3]{}; bool moved=false;B vz=0,vl=0;
 bool set(int i,B b,int v){if(v){if(b&~(e[i]|u[i])) return false;}else if(b&e[i])return false;
 b&=u[i];if(!b)return true; moved=true;u[i]^=b;if(v)e[i]|=b;EACH(j,b){u[j]&=~bt(i);if(v)e[j]|=bt(i);}return true;}
 bool eq(int i,B b,int l,int r){int a=pc(e[i]&b),c=pc(u[i]&b);if(l>r||r<a||l>a+c)return false;if(a==r)return set(i,b&u[i],0);if(l==a+c)return set(i,b&u[i],1);return true;}
 bool cv(int i,int sf,int lim,bool fixed){B a=p[sf],b=n[sf];if((a|b)&bt(i)){bool plus=a&bt(i); return set(i,plus?a:b,0)&&eq(i,plus?b:a,4,4);}int lo=max(pc(a&e[i]),pc(b&e[i])),hi=min({lim,pc(a&(e[i]|u[i])),pc(b&(e[i]|u[i]))});if(fixed)lo=max(1,lo);return eq(i,a,lo,hi)&&eq(i,b,lo,hi);}
 int solve(){
 for(int step=0;step<100;step++){moved=false;B zero=0,live=0;
 for(int i=0;i<99;i++){
  if(!eq(i,all,14,14))return 1;
  for(int j=0;j<2;j++)if(!cv(i,j,2,false))return 2;
  B f=p[2]|n[2];bool member=f&bt(i);
  if(!cv(i,2,1,!member&&(blind&~(bt(86)-1)&~com&bt(i))))return 3;
  if(!member){if(f&e[i])live|=bt(i);if(!(f&(e[i]|u[i])))zero|=bt(i);}
  if((br&bt(i))&&!eq(i,blind,3,3))return 4;
  if(i>=84&&i<91&&i>=86&&!set(i,f,0))return 5;
 }
 B f=p[2]|n[2];zero|=vz;live|=vl;
 if((zero&live)||((zero|live)&f))return 21;
 EACH(i,zero){if(!set(i,f,0))return 22;live|=e[i];}
 if((zero&live)||(f&live))return 23;
 int nz=pc(zero),nl=pc(live);if(nz>15||nl>70)return 6;
 if(nl==70){zero=all&~(f|live);EACH(i,zero)if(!set(i,f,0))return 7;}
 if(nz==15)live=all&~(f|zero);
 EACH(i,zero){if(!set(i,zero,0))return 8;}
 EACH(i,all&~(f|zero|live)){
 B pot=(e[i]|u[i])&~(f|live|bt(i)); if(pc(pot)<3)zero|=bt(i);
 }
 EACH(i,live){
 B pot=(e[i]|u[i])&~(f|live),known=e[i]&zero;
 if(pc(pot)<3||pc(known)>3)return 24;
 if(pc(pot)==3){zero|=pot;if(!set(i,pot,1))return 25;}
 if(pc(known)==3){live|=e[i]&~(f|zero);if(!set(i,u[i]&zero,0))return 26;}
 }
 if((live&zero)||((live|zero)&f))return 27;
 if(zero!=vz||live!=vl){vz=zero;vl=live;moved=true;}
 nz=pc(zero);nl=pc(live);if(nz>15||nl>70)return 28;
 for(int i=0;i<99;i++){if(live&bt(i)){if(!cv(i,2,1,true))return 9;int l=max(0,3-(15-nz));if(!eq(i,zero,l,3)||!eq(i,all&~(f|live),3,3+70-nl))return 10;}}
 // Every pair of points in the same Fano shore has both common neighbours on the opposite shore.
 for(B a:{p[2],n[2]}){B b=f^a;EACH(i,a)EACH(j,a&(bt(i)-1)){int mn=pc(e[i]&e[j]&b),mx=pc((e[i]|u[i])&(e[j]|u[j])&b);if(mn>2||mx<2)return 11;
 if(mx==2){B y=(e[i]|u[i])&(e[j]|u[j])&b;if(!set(i,y,1)||!set(j,y,1))return 12;}
 if(mn==2){if(!set(i,b&e[j]&u[i],0)||!set(j,b&e[i]&u[j],0))return 13;}
 }}
 for(int i=0;i<99;i++)for(int j=0;j<i;j++){B ij=bt(j),ji=bt(i);
 B gi=e[i],gj=e[j],can=(gi|u[i])&(gj|u[j]);int a=pc(gi&gj),mx=pc(can);bool linked=bool(gi&ij),maybe=bool(u[i]&ij);
 if(a>2-linked||mx<2-(linked||maybe))return 14;
 if(!linked&&!maybe&&mx==2){if(!set(i,can,1)||!set(j,can,1))return 15;}
 if(linked&&mx==1){if(!set(i,can,1)||!set(j,can,1))return 16;}
 if(maybe){if(a==2&&!set(i,ij,0))return 17;if(mx==1&&!set(i,ij,1))return 18;}
 if(a+bool(e[i]&ij)==2){if(!set(i,e[j]&u[i],0)||!set(j,e[i]&u[j],0))return 19;}
 }
 if(!moved)return 0;
 }return 0;
 }
};
World T[128];
int nodes=0,maxnode=3000;bool reverse_order=false;
bool exists(World W,int dep, int layer){int fail=W.solve();if(fail)return false;if(++nodes>=maxnode||!dep)return true;
 B roots=W.p[2]|W.n[2];int best=INT_MAX,x=-1,y=-1;
 EACH(i,roots){B m=W.u[i]&((W.p[2]&bt(i))?W.n[2]:W.p[2]);if(!m)continue;
 int k=pc(m);EACH(j,m){int b=pc(W.u[j]&roots);int score=100*min(k,b)+k+b;
 if(score<best){best=score;x=i;y=j;}}}
 if(x<0&&layer&&W.vz!=(all&~(roots|W.vl))){
 int vv=-1,small=99999;EACH(i,all&~(roots|W.vl|W.vz)){
 int s=pc(W.u[i]&roots)*4+pc(W.u[i]&~(roots|W.vl));if(s<small){small=s;vv=i;}}
 if(vv>=0){World V=W; (reverse_order?V.vl:V.vz)|=bt(vv);if(exists(V,dep-1,layer))return true;
 (reverse_order?W.vz:W.vl)|=bt(vv);return exists(W,dep-1,layer);}
 }
 if(x<0&&layer){EACH(i,roots){B m=W.u[i]&((roots|com)^all);if(!m)continue;
 EACH(j,m){int score=100*pc(W.u[j]&roots)+pc(m);
 if(score<best){best=score;x=i;y=j;}}}}
 if(x<0)return true;
 for(int bit:{1,0}){int flag=reverse_order?!bit:bit;World X=W;if(X.set(x,bt(y),flag)&&exists(X,dep-1,layer))return true;}return false;
}
unsigned G0[34][24];int maps0[168][16],arm0[2][14],labs0[2][7]={{1,2,4,7,5,6,3},{3,7,1,5,2,6,4}};vector<int>slot0[8][8];
void aux(const char*r){
 {ifstream f(string(r)+"/strong34");for(int j=0,k;j<34;j++){f>>k;assert(j==k);for(auto&n:G0[j])f>>n;}}
 {ifstream f(string(r)+"/maps168");for(auto&v:maps0)for(int&x:v)f>>x;}
 {ifstream f(string(r)+"/t0.dat");for(int j=0,a,b;j<84;j++){f>>a>>b;slot0[a][b].push_back(j);}}
 for(int z=0;z<2;z++){int n=10*z,q[]={0,1,4+n,5+n,6+n,7+n,8+n,2,3,9+n,10+n,11+n,12+n,13+n};copy(q,q+14,arm0[z]);}
}
int nhost=0;
bool anchored(World W,int key,int budget,int layer){
 int h=key/1000000,z=(key/10000)%100;assert(h>=0&&h<34&&z<2);set<vector<int>>seen;int r0[24]{};int own[24],side[24];fill(own,own+24,-1);fill(side,side+24,-1);
 for(int j=0;j<14;j++){own[arm0[z][j]]=j;side[arm0[1-z][j]]=j;}
 for(auto&o:maps0){
  array<vector<int>,24>c;bool ok=true;
  for(int i=0;i<24;i++){
   int k=own[i];if(k>=0)c[i]={k<7?o[labs0[0][k]]-1:6+o[8+labs0[1][k-7]]};
   else {int a=0,b=0;for(int j=0;j<14;j++)if(G0[h][i]>>arm0[z][j]&1)(j<7?a:b)=o[(j/7)*8+labs0[j/7][j%7]];
    if(!a&&!b)c[i]={side[i]<7?84:85};else if(a&&b)c[i]=slot0[a][b];else abort();}
   vector<int>v;for(int j:c[i])if(((W.p[2]&bt(j))!=0)==(side[i]>=0&&side[i]<7)&&((W.n[2]&bt(j))!=0)==(side[i]>=7))v.push_back(j);
   if(v.empty()){ok=false;break;}c[i]=v;
  }
  if(!ok)continue;
  auto go=[&](auto&&go,int i,B used)->bool{
   if(i==24){vector<int>tag;for(int j=0;j<24;j++)for(int k=0;k<j;k++)if(G0[h][j]>>k&1)tag.push_back(99*max(r0[j],r0[k])+min(r0[j],r0[k]));sort(tag.begin(),tag.end());if(!seen.insert(tag).second)return false;
    World V=W;for(int j=0;j<24;j++)for(int k=0;k<j;k++)if(!V.set(r0[j],bt(r0[k]),G0[h][j]>>k&1))return false;
    nhost++;nodes=0;maxnode=budget;if(exists(V,55,layer))return true;return false;
   }
   for(int j:c[i])if(!(used&bt(j))){bool good=true;for(int k=0;k<i;k++){bool lo=W.e[j]&bt(r0[k]),up=(W.e[j]|W.u[j])&bt(r0[k]),need=G0[h][i]>>k&1;if(lo>need||need>up){good=false;break;}}if(good){r0[i]=j;if(go(go,i+1,used|bt(j)))return true;}}
   return false;
  };
  if(go(go,0,0))return true;
 }
 return false;
}

int main(int ac,char**av){assert(ac==10);reverse_order=atoi(av[9]);aux(av[7]);ifstream f(av[1]);string l;int z=0;while(f>>l){if(l!="CASE"){getline(f,l);continue;}int tn;f>>tn;auto&t=T[z++];for(int a=0;a<2;a++)for(int i=0,j;i<16;i++){f>>j;(i<8?t.p[a]:t.n[a])|=bt(j);}for(int i=0;i<84;i++){f>>l;for(int j=0;j<84;j++){if(l[j]=='1')t.e[i]|=bt(j);else if(l[j]=='?')t.u[i]|=bt(j);}if(i>=14)t.u[i]|=blind;}
 for(int i=84;i<99;i++)t.u[i]=br;}assert(z==128);
 int s=0,cap=atoi(av[3]),k;unsigned long long a,b,c,d,key;ifstream r(av[2]);map<unsigned long long,map<int,int>>cnt;
 while(r>>k>>a>>b>>c>>d>>key){if(cap>0&&s>=cap)break;auto t=T[k];t.p[2]=B(a)|(B(b)<<64);t.n[2]=B(c)|(B(d)<<64);nodes=0;int n=t.solve();if(!n){nodes=0;maxnode=atoi(av[4]);if(atoi(av[8]) ? !anchored(t,key,atoi(av[4]),atoi(av[5])) : !exists(t,48,atoi(av[5])))n=29;}if(ac>6&&atoi(av[6])>0)cout<<s<<" "<<key<<" "<<n<<" "<<nodes<<"\n";cnt[key][n]++;s++;if(s%250==0)cerr<<s<<"\n";}
 for(auto&[j,X]:cnt){cout<<j;for(auto[c,n]:X)cout<<" "<<c<<":"<<n;cout<<"\n";}
 cout<<"checked "<<s<<endl;}
