#include <bits/stdc++.h>
using namespace std;using Z=__uint128_t;Z bit(int i){return (Z)1<<i;}int pc(Z x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}int first(Z x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
const Z ALL=(Z(1)<<84)-1;int cap=40;long long nodes=0,bsum=0,hard=0;int bnodes=0;
int F[8],ma[14],la[84],id[14][14],pr[8][3],aPos[84],aNeg[84],aOne[84],ids[8][6];Z PP[8],NN[8],fans[14],pin[8][6][3],bann[8][6][3];struct Board{Z yes[84],old[84],bb[8],nb[8];int D[8];};int changes=0;
bool put(Board&G,int u,Z y,Z n){if((y&~G.yes[u])||(n&G.old[u]))return false;
 y&=~G.old[u];n&=G.yes[u];if(y&n)return false;if(y|n)changes++; G.yes[u]&=~n;G.old[u]|=y;
 for(Z h=y;h;h&=h-1)G.old[first(h)]|=bit(u);for(Z h=n;h;h&=h-1)G.yes[first(h)]&=~bit(u);return true;}
bool impose(Board&G,int u,Z S,int lo,int hi){Z p=S&G.old[u],y=S&G.yes[u];int m=pc(p),n=pc(y);if(m>hi||n<lo)return false;if(m==hi||n==lo)return put(G,u,n==lo?y:0,m==hi?(y^p):0);return true;}
bool mark(Board&G,int i,Z b,Z n){if((b&(n|G.nb[i]))||(n&G.bb[i]))return false;if((b&~G.bb[i])||(n&~G.nb[i]))changes++;G.bb[i]|=b;G.nb[i]|=n;return true;}
bool bi(Board&G,int i,Z S,int k){int lo=pc(G.bb[i]&S),hi=pc(S&~G.nb[i]);if(lo>k||hi<k)return false;return mark(G,i,hi==k?(S&~G.nb[i]):0,lo==k?(S&~G.bb[i]):0);}
bool intact(Board&G,int i,Z S,int k){return pc(G.bb[i]&S)<=k&&pc(S&~G.nb[i])>=k;}
bool clean(Board&G){do{changes=0;
 for(int i=0;i<5;i++){int dm=G.D[i];Z forced[3]={ALL,ALL,ALL},no[3]={ALL,ALL,ALL};for(int j=0;j<6;j++)if(dm>>j&1){bool ok=1;for(int t=0;t<3;t++){int u=pr[i][t];if((pin[i][j][t]&~G.yes[u])||(bann[i][j][t]&G.old[u]))ok=0;}if(!ok){dm^=1<<j;continue;}for(int t=0;t<3;t++){forced[t]&=pin[i][j][t];no[t]&=bann[i][j][t];}}
 if(!dm)return false;G.D[i]=dm;for(int t=0;t<3;t++)if(!put(G,pr[i][t],forced[t],no[t]))return false;}
 for(int u=0;u<84;u++){for(int i=0;i<5;i++){int b=1<<i;Z xy=PP[i]|NN[i];if((aPos[u]|aNeg[u])&b)continue;
 if(aOne[u]&b||G.old[u]&xy){if(!mark(G,i,0,bit(u)))return false;}
 if(!(G.yes[u]&PP[i])||(!(aOne[u]&b)&&!(G.yes[u]&NN[i]))){if(!mark(G,i,bit(u),0))return false;}
 if(G.bb[i]&bit(u)){if(!put(G,u,0,xy))return false;}
 else if(G.nb[i]&bit(u)){if(!impose(G,u,PP[i],1,1)||!impose(G,u,NN[i],!(aOne[u]&b),!(aOne[u]&b)))return false;}}
 for(int t=0;t<14;t++){int k=2-((la[u]>>t)&1)-((la[u]>>ma[t])&1);if(!impose(G,u,fans[t],k,k))return false;}}
 for(int i=0;i<5;i++){for(int t=0;t<14;t++)if(!bi(G,i,fans[t],(F[i]>>t&1)?0:3))return false;
 for(int j=0;j<i;j++){int x=pc(F[i]&F[j]),v[2]={x==0?3:x==1?1:0,1},w[2]={x==0?3:x==1?2:0,5};int cls=0,ok=0;
 for(int l=(x==2);l<(x==2?2:1);l++){if(pc(G.bb[i]&G.bb[j])>w[l]||pc(ALL&~(G.nb[i]|G.nb[j]))<w[l])continue;int e=v[l],en=x==0?0:e;
 if(!intact(G,i,PP[j],e)||!intact(G,i,NN[j],en)||!intact(G,j,PP[i],e)||!intact(G,j,NN[i],en))continue;cls=l;ok++;}
 if(!ok)return false;if(ok==1){int e=v[cls],en=x==0?0:e;if(!bi(G,i,PP[j],e)||!bi(G,i,NN[j],en)||!bi(G,j,PP[i],e)||!bi(G,j,NN[i],en))return false;
 Z both=G.bb[i]&G.bb[j],may=ALL&~(G.nb[i]|G.nb[j]);int q=w[cls];if(pc(both)==q){if(!mark(G,i,0,G.bb[j]&~both)||!mark(G,j,0,G.bb[i]&~both))return false;}if(pc(may)==q){if(!mark(G,i,may,0)||!mark(G,j,may,0))return false;}
 }}}
 for(int u=0;u<84;u++)for(int v=0;v<u;v++){int need=2-pc(la[u]&la[v]);Z b=bit(v);Z p=G.old[u]&G.old[v],y=G.yes[u]&G.yes[v];int l=pc(p)+!!(G.old[u]&b),h=pc(y)+!!(G.yes[u]&b);if(l>need||h<need)return false;
 if(l==need){if(!put(G,u,0,(G.old[v]&~p)|((G.old[u]&b)?0:b)))return false;if(!put(G,v,0,G.old[u]&~p))return false;}
 if(h==need){if(!put(G,u,y|(G.yes[u]&b),0)||!put(G,v,y,0))return false;}
 }
 }while(changes);return true;}
vector<int> idsCore;Z CORE;long long visits=0,leaves=0,popped=0,linalg=0;int lim=250,corelimit=10000;
// Each list contains all possible rows on the remote support union.
using VV=vector<vector<Z>>;

// Attempt to fill the rest of a single row. Each unseen neighbour is
// one unused nonmate pair. Zero still means no possible completion.
bool extend(int need[],int allowed[],int used){
 int best=-1,m=15;
 for(int t=0;t<14;t++)if(need[t]){
   int n=__builtin_popcount(allowed[t]&used);
   if(n<need[t])return false;
   if(n<m){best=t;m=n;}
 }
 if(best<0)return true;
 int n=need[best]; need[best]=0;
 used&=~(1<<best);
 int cand=allowed[best]&used;
 for(;cand;cand&=cand-1){
   int i=__builtin_ctz(cand);int u=used;
   if(!--need[i])u^=1<<i;
   bool ok=false;
   if(n==1)ok=extend(need,allowed,u);
   else for(int others=cand&(cand-1);others&&!ok;others&=others-1){
     int j=__builtin_ctz(others);int v=u;
     if(!--need[j])v^=1<<j;
     ok=extend(need,allowed,v);
     ++need[j];
   }
   ++need[i];
   if(ok){need[best]=n;return true;}
 }
 need[best]=n;return false;
}
bool residual(int u,Z w,Board const&G){
 int allowed[14]={},need[14]={},used=0;
 for(int t=0;t<14;t++){
  need[t]=2-((la[u]>>t)&1)-((la[u]>>ma[t])&1)-pc(w&fans[t]);
  if(need[t]<0)return false;
  if(need[t]>0)used|=1<<t;
 }
 for(Z z=G.yes[u]&~CORE;z;z&=z-1){
  int a=la[first(z)]; if((a&used)!=a)continue;
  int i=__builtin_ctz(a),j=__builtin_ctz(a&(a-1));
  allowed[i]|=1<<j;allowed[j]|=1<<i;
 }
 return extend(need,allowed,used);
}
bool localCaps(int u,Z w,Board const&G){
  for(int t=0;t<14;t++)if(pc(w&fans[t])>2-((la[u]>>t)&1)-((la[u]>>ma[t])&1))return false;
  for(int j:idsCore)if(j!=u && pc(w&G.old[j])+pc(la[u]&la[j])+!!(w&bit(j))>2)return false;
  return true;
}
void rows(int u,int i,Z sel,Z used,Board const&G,vector<Z>&out){
 if(i==5){if(localCaps(u,sel,G)&&residual(u,sel,G))out.push_back(sel);return;}
 int bb=1<<i,z=!!(aOne[u]&bb); Z pos=PP[i],neg=NN[i], all=pos|neg;
 int pp=pc(sel&pos),nn=pc(sel&neg);
 vector<pair<int,int>> req;
 if(aPos[u]&bb)req={{0,2}};
 else if(aNeg[u]&bb)req={{4,0}};
 else {if(!(G.nb[i]&bit(u)))req.push_back({0,0});if(!(G.bb[i]&bit(u)))req.push_back({1,1-z});}
 Z cand=G.yes[u]&all&~(used|sel);
 for(auto [p,n]:req){p-=pp;n-=nn;if(p<0||n<0||p>pc(cand&pos)||n>pc(cand&neg))continue;
  auto pick=[&](auto&&rec,Z c,Z s,int a,int b)->void{if(!a&&!b){if(aNeg[u]&bb){Z missed=PP[i]&~(sel|s);if(pc(missed)!=2)abort();if(la[first(missed)]&la[first(missed&(missed-1))])return;}rows(u,i+1,sel|s,used|all,G,out);return;}Z cc=c&(a?pos:neg);while(cc){Z v=cc&-cc;cc^=v;rec(rec,cc|(a?(c&neg):0),s|v,a-(a>0),b-(a==0));}};pick(pick,cand,0,p,n);}
}
// Bits 84..88 are blind membership flags, not vertices.
int blindRole(int,Z x){return x>>84;}
int role(int u,Z x){
 int r=0;for(int i=0;i<5;i++)if(!((aOne[u]|aPos[u]|aNeg[u])>>i&1)&&!(x&PP[i]))r+=1<<i;return r;
}
bool solve(VV d,int changed=-1){
 // Keep any unfinished instance as a survivor.
 if(++visits>lim)return true;
 vector<int>upd(idsCore);if(changed>=0)upd={changed};sort(upd.begin(),upd.end(),[&](int i,int j){return d[i].size()>d[j].size();});do{while(!upd.empty()){ int i=upd.back();upd.pop_back();
 for(int j:idsCore)if(j!=i){auto &v=d[j];int cnt=0;
 vector<Z> a[2];
 int cap=2-pc(la[i]&la[j]);bool tight=(aPos[i]&aPos[j])||(aNeg[i]&aNeg[j]);
 for(Z x:d[i])a[!!(x&bit(j))].push_back(x);
 for(Z y:v){
   int e=!!(y&bit(i)),limit=cap-e;
   for(Z x:a[e]){Z z=x&y;if(e&&(z>>84))continue;
     int n=pc(z&ALL);if(n<=limit&&(!tight||n==limit)){v[cnt++]=y;break;}}
 }
 if(!cnt)return false;if(cnt<(int)v.size()){v.resize(cnt);if(find(upd.begin(),upd.end(),j)==upd.end())upd.push_back(j);}}
 }
 bool modif;do{modif=false;
 int blo[84],bhi[84];for(int y:idsCore){blo[y]=31;bhi[y]=0;for(Z x:d[y]){int m=blindRole(y,x);blo[y]&=m;bhi[y]|=m;}}
 int needY[84]{},forbidY[84]{};
 Z lo[5]={};
 for(int i=0;i<5;i++)for(int y:idsCore)if(blo[y]>>i&1)lo[i]|=bit(y);
 for(int i=0;i<5;i++){
  if(pc(lo[i])>15)return false;
  for(int j=0;j<5;j++)if(i!=j){
   int x=pc(F[i]&F[j]),mx=x==0?3:x==1?2:5;
   int n=pc(lo[i]&lo[j]);if(n>mx)return false;
   if(n==mx)for(Z t=lo[j]&~lo[i];t;t&=t-1)forbidY[first(t)]|=1<<i;
  }
  for(int a=0;a<14;a++){
    int n=pc(lo[i]&fans[a]);if(n>3)return false;
    if(n==3)for(Z t=CORE&fans[a]&~lo[i];t;t&=t-1)forbidY[first(t)]|=1<<i;
  }
 }
 for(int ax=0;ax<5;ax++)for(int j=0;j<5;j++)if(j!=ax)for(Z T:{PP[j],NN[j]}){
   int mi=0,mx=0;for(Z t=T;t;t&=t-1){int y=first(t);mi+=blo[y]>>ax&1;mx+=bhi[y]>>ax&1;}
   int req=(F[ax]&F[j])?1:((T==PP[j])?3:0);if(mi>req||mx<req)return false;
   for(Z t=T;t;t&=t-1){int y=first(t);if(mi==req&&!(blo[y]>>ax&1))forbidY[y]|=1<<ax;if(mx==req&&(bhi[y]>>ax&1))needY[y]|=1<<ax;}
 }
 for(int y:idsCore){int k=0;for(Z x:d[y]){int m=blindRole(y,x);if((m&needY[y])!=needY[y]||(m&forbidY[y]))continue;
 bool ok=true;for(int i=0;i<5;i++){int n=pc(x&lo[i]);
  if(n>((m|aPos[y]|aNeg[y])>>i&1?0:3))ok=false;}if(ok)d[y][k++]=x;}
  if(!k)return false;if(k<(int)d[y].size()){d[y].resize(k);modif=true;if(find(upd.begin(),upd.end(),y)==upd.end())upd.push_back(y);}}
 }while(modif);
}while(!upd.empty());
 
 int best=-1;for(int i:idsCore)if(d[i].size()>1&&(best<0||d[i].size()<d[best].size()))best=i;
 if(best<0){leaves++;return true;}auto opts=d[best];
 for(Z v:opts){d[best]={v};if(solve(d,best))return true;}return false;
}
bool core(Board const&G){
 popped++;idsCore.clear();CORE=0;for(int i=0;i<84;i++)if(aPos[i]|aNeg[i]){idsCore.push_back(i);CORE|=bit(i);}
 VV d(84);for(int i:idsCore){rows(i,0,G.old[i]&CORE,0,G,d[i]);if(d[i].empty())return false;for(Z&v:d[i])v|=Z(role(i,v))<<84;}
 return solve(d);}
bool dfs(Board G){if(++bnodes>cap||visits>lim||popped>corelimit)return true;if(!clean(G))return false;
 return core(G);}
int main(int ac,char**av){if(ac>1)lim=atoi(av[1]);string s;int rows=0,surv=0;while(getline(cin,s)){int a[120],k=0;for(int i=0;i<(int)s.size();){if(!isdigit(s[i])){i++;continue;}int z=0;while(i<(int)s.size()&&isdigit(s[i]))z=z*10+s[i++]-'0';a[k++]=z;}if(k!=53)abort();int at=4;for(int i=0;i<7;i++){int x=a[at++],y=a[at++];ma[x]=y;ma[y]=x;}fill(fans,fans+14,0);int r=0;for(int u=0;u<14;u++)for(int v=u+1;v<14;v++)if(ma[u]!=v){fans[u]|=bit(r);fans[v]|=bit(r);la[r]=(1<<u)|(1<<v);id[u][v]=id[v][u]=r++;}
 fill(aPos,aPos+84,0);fill(aNeg,aNeg+84,0);fill(aOne,aOne+84,0);Board G={};
 for(int i=0;i<5;i++){F[i]=a[at++];PP[i]=NN[i]=0;int c=0;for(int u=0;u<84;u++){int q=pc(la[u]&F[i]);if(q==2){ids[i][c++]=u;PP[i]|=bit(u);aPos[u]|=1<<i;}if(q==1)aOne[u]|=1<<i;}if(c!=6)abort();}
 for(int i=0;i<5;i++){int g=0;Z ms[3],rem=PP[i];while(rem){int u=first(rem),v=-1;for(int t=0;t<6;t++)if(!(la[u]&la[ids[i][t]]))v=ids[i][t];if(v<0||g>=3)abort();ms[g++]=bit(u)|bit(v);rem^=ms[g-1];}for(int t=0;t<3;t++){int x=a[at++],y=a[at++];int u=pr[i][t]=id[x][y];aNeg[u]|=1<<i;NN[i]|=bit(u);}int j=0;for(int v=0;v<3;v++)for(int w=0;w<3;w++)if(w!=v){int ix[]={v,w,3-v-w};for(int t=0;t<3;t++){bann[i][j][t]=ms[ix[t]];pin[i][j][t]=PP[i]^ms[ix[t]];}j++;}G.D[i]=63;}
 for(int u=0;u<84;u++){for(int i=0;i<5;i++)if((aOne[u]|aPos[u]|aNeg[u])>>i&1)G.nb[i]|=bit(u);
 for(int v=0;v<u;v++)if(!(aPos[u]&aPos[v])&&!(aNeg[u]&(aNeg[v]|aOne[v]))&&!(aNeg[v]&aOne[u])){G.yes[u]|=bit(v);G.yes[v]|=bit(u);}}
 bnodes=0;visits=leaves=linalg=popped=0;bool ok=dfs(G);cerr<<a[3]<<char(32)<<ok<<char(32)<<bnodes<<char(32)<<popped<<char(32)<<visits<<char(32)<<leaves<<char(32)<<linalg<<endl;bsum+=bnodes;hard+=bnodes>cap;if(ok){surv++;cout<<s<<'\n';}if(!(++rows%50000))cerr<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<endl;
 }cerr<<"FINAL "<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<endl;}


