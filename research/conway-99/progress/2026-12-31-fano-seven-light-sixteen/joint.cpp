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
 for(int i=0;i<7;i++){int dm=G.D[i];Z forced[3]={ALL,ALL,ALL},no[3]={ALL,ALL,ALL};for(int j=0;j<6;j++)if(dm>>j&1){bool ok=1;for(int t=0;t<3;t++){int u=pr[i][t];if((pin[i][j][t]&~G.yes[u])||(bann[i][j][t]&G.old[u]))ok=0;}if(!ok){dm^=1<<j;continue;}for(int t=0;t<3;t++){forced[t]&=pin[i][j][t];no[t]&=bann[i][j][t];}}
 if(!dm)return false;G.D[i]=dm;for(int t=0;t<3;t++)if(!put(G,pr[i][t],forced[t],no[t]))return false;}
 for(int u=0;u<84;u++){for(int i=0;i<7;i++){int b=1<<i;Z xy=PP[i]|NN[i];if((aPos[u]|aNeg[u])&b)continue;
 if(aOne[u]&b||G.old[u]&xy){if(!mark(G,i,0,bit(u)))return false;}
 if(!(G.yes[u]&PP[i])||(!(aOne[u]&b)&&!(G.yes[u]&NN[i]))){if(!mark(G,i,bit(u),0))return false;}
 if(G.bb[i]&bit(u)){if(!put(G,u,0,xy))return false;}
 else if(G.nb[i]&bit(u)){if(!impose(G,u,PP[i],1,1)||!impose(G,u,NN[i],!(aOne[u]&b),!(aOne[u]&b)))return false;}}
 for(int t=0;t<14;t++){int k=2-((la[u]>>t)&1)-((la[u]>>ma[t])&1);if(!impose(G,u,fans[t],k,k))return false;}}
 for(int i=0;i<7;i++){for(int t=0;t<14;t++)if(!bi(G,i,fans[t],(F[i]>>t&1)?0:3))return false;
 for(int j=0;j<i;j++){int x=pc(F[i]&F[j]),v[2]={x==0?3:x==1?1:0,1},w[2]={x==0?3:x==1?2:0,5};int cls=0,ok=0;
 for(int l=0;l<(x==2?2:1);l++){if(pc(G.bb[i]&G.bb[j])>w[l]||pc(ALL&~(G.nb[i]|G.nb[j]))<w[l])continue;int e=v[l],en=x==0?0:e;
 if(!intact(G,i,PP[j],e)||!intact(G,i,NN[j],en)||!intact(G,j,PP[i],e)||!intact(G,j,NN[i],en))continue;cls=l;ok++;}
 if(!ok)return false;if(ok==1){int e=v[cls],en=x==0?0:e;if(!bi(G,i,PP[j],e)||!bi(G,i,NN[j],en)||!bi(G,j,PP[i],e)||!bi(G,j,NN[i],en))return false;
 Z both=G.bb[i]&G.bb[j],may=ALL&~(G.nb[i]|G.nb[j]);int q=w[cls];if(pc(both)==q){if(!mark(G,i,0,G.bb[j]&~both)||!mark(G,j,0,G.bb[i]&~both))return false;}if(pc(may)==q){if(!mark(G,i,may,0)||!mark(G,j,may,0))return false;}
 }}}
 // Exact A*1_W=3*(1-1_W-1_support). All blind sites are remote.
 for(int i=0;i<7;i++){int nW=pc(G.bb[i]),uW=84-pc(G.nb[i]);if(nW>15||uW<15)return false;
 if(nW==15&&!mark(G,i,0,ALL^G.bb[i]))return false;
 if(uW==15&&!mark(G,i,ALL^G.nb[i],0))return false;
 for(int u=0;u<84;u++){Z t=bit(u),lo=G.old[u]&G.bb[i],hi=G.yes[u]&~G.nb[i];int a=pc(lo),b=pc(hi);
 bool supp=!!((aPos[u]|aNeg[u])>>i&1);bool zero=supp||!(G.nb[i]&t),three=!supp&&!(G.bb[i]&t);
 zero=zero&&!a;three=three&&a<=3&&b>=3;if(!zero&&!three)return false;if(zero&&three)continue;
 if(!supp&&!mark(G,i,zero?t:0,three?t:0))return false;int q=three?3:0;
 if(a==q){if(!put(G,u,0,G.bb[i]&~lo)||!mark(G,i,0,G.old[u]&~lo))return false;}
 if(b==q){if(!put(G,u,hi,0)||!mark(G,i,hi,0))return false;}
 }}

 for(int u=0;u<84;u++)for(int v=0;v<u;v++){int need=2-pc(la[u]&la[v]);Z b=bit(v);Z p=G.old[u]&G.old[v],y=G.yes[u]&G.yes[v];int l=pc(p)+!!(G.old[u]&b),h=pc(y)+!!(G.yes[u]&b);if(l>need||h<need)return false;
 if(l==need){if(!put(G,u,0,(G.old[v]&~p)|((G.old[u]&b)?0:b)))return false;if(!put(G,v,0,G.old[u]&~p))return false;}
 if(h==need){if(!put(G,u,y|(G.yes[u]&b),0)||!put(G,v,y,0))return false;}
 }
 }while(changes);return true;}
int ROWCAP=3500;long long rnodes=0;
bool rowcheck(Board&G,int u){
 int deg[14],co[16]={};int hi[16]={},low[16]={},cvar=0;Z types[16]={},dy=G.yes[u],p0=G.old[u];for(int t=0;t<14;t++)deg[t]=2-((la[u]>>t)&1)-((la[u]>>ma[t])&1)-pc(p0&fans[t]);
 for(int i=0;i<7;i++){int b=1<<i;types[i]=PP[i];types[i+8]=NN[i];if(aPos[u]&b){low[i]=hi[i]=0;low[i+8]=hi[i+8]=2;}
 else if(aNeg[u]&b){low[i]=hi[i]=4;low[i+8]=hi[i+8]=0;}
 else if(G.bb[i]&bit(u)){low[i]=low[i+8]=hi[i]=hi[i+8]=0;}
 else{low[i]=low[i+8]=0;hi[i]=1;hi[i+8]=!(aOne[u]&b);if(G.nb[i]&bit(u)){low[i]=hi[i];low[i+8]=hi[i+8];}else cvar|=b;}
 co[i]=pc(p0&types[i]);co[i+8]=pc(p0&types[i+8]);}
 auto add=[&](int v,int amount){for(int z=la[v];z;z&=z-1)deg[__builtin_ctz(z)]-=amount;for(int z=aPos[v]|(aNeg[v]<<8);z;z&=z-1)co[__builtin_ctz(z)]+=amount;};
 int nodes=0,sol=0;bool over=false,stop=false;Z all=dy,any=p0;
 auto recur=[&](auto&&rec,Z cand,Z sel)->void{
 if(stop||over)return;if(++nodes>ROWCAP){over=true;return;}
 int tar=-1,d=0,small=100000;for(int i=0;i<14;i++){if(deg[i]<0)return;if(!deg[i])cand&=~fans[i];}
 for(int i=0;i<16;i++){if(co[i]>hi[i])return;if(co[i]==hi[i])cand&=~types[i];}
 for(int i=0;i<16;i++){int q=((cvar>>(i%8)&1)?co[(i+8)%16]:low[i])-co[i];if(q>0){Z ss=cand&types[i];int n=pc(ss);if(n<q)return;if(n==q){for(Z z=ss;z;z&=z-1)add(first(z),1);rec(rec,cand&~ss,sel|ss);for(Z z=ss;z;z&=z-1)add(first(z),-1);return;}}}
 for(int t=0;t<14;t++)if(deg[t]){int n=pc(cand&fans[t]);if(n<deg[t])return;int q=deg[t]==1?n:n*(n-1)/2;if(q<small){small=q;d=deg[t];tar=t;}}
 if(tar<0){for(int v=0;v<84;v++)if(v!=u){int need=2-pc(la[v]&la[u])-!!(sel&bit(v));if(pc(sel&G.old[v])>need||pc(sel&G.yes[v])<need)return;}
 sol++;all&=sel;any|=sel;if(all==p0&&any==dy)stop=true;return;}
 Z ls=cand&fans[tar];cand&=~ls;for(Z z=ls;z&&!over&&!stop;z&=z-1){int v=first(z);add(v,1);if(d==1)rec(rec,cand,sel|bit(v));else for(Z h=z&(z-1);h&&!over&&!stop;h&=h-1){int w=first(h);add(w,1);rec(rec,cand,sel|bit(v)|bit(w));add(w,-1);}add(v,-1);}
 };recur(recur,dy&~p0,p0);rnodes+=nodes;if(over)return true;if(!sol)return false;return put(G,u,all,dy^any);}
bool strengthen(Board&G){for(int round=0;round<8;round++){changes=0;vector<pair<int,int>>order;for(int u=0;u<84;u++)order.push_back({pc(G.yes[u])-3*pc(G.old[u]),u});sort(order.begin(),order.end());for(auto [_,u]:order)if(!rowcheck(G,u))return false;if(!changes)return true;if(!clean(G))return false;}return true;}

int WNODE=50000,WSOL=512;long long wnodes=0,wbounded=0;vector<Z>wbsets[8];int wt[8][8];
bool singleW(int i,Board const&G){
 int deg[14],co[16]={},h[8]={},lo[16]={},hi[16]={};Z ty[16]={},ca=ALL&~G.nb[i];
 for(int t=0;t<14;t++)deg[t]=F[i]>>t&1?0:3;
 for(int j=0;j<7;j++){ty[j]=PP[j];ty[j+8]=NN[j];h[j]=j==i?8:pc(F[i]&F[j]);wt[i][j]=h[j];
 if(h[j]==8){lo[j]=hi[j]=lo[j+8]=hi[j+8]=0;}
 if(h[j]==0){lo[j]=hi[j]=3;lo[j+8]=hi[j+8]=0;}
 if(h[j]==1){lo[j]=hi[j]=lo[j+8]=hi[j+8]=1;}
 if(h[j]==2){lo[j]=lo[j+8]=0;hi[j]=hi[j+8]=1;}
 }
 auto add=[&](int v,int a){for(int t=la[v];t;t&=t-1)deg[__builtin_ctz(t)]-=a;for(int t=aPos[v]|(aNeg[v]<<8);t;t&=t-1)co[__builtin_ctz(t)]+=a;};int nodes=0;bool over=0;wbsets[i].clear();
 auto rec=[&](auto&&rec,Z cand,Z sel)->void{
 if(over)return;if(++nodes>WNODE){over=true;return;}
 int tar=-1,d=0,mi=100000,force=-1;for(int t=0;t<14;t++){if(deg[t]<0)return;if(!deg[t])cand&=~fans[t];}
 for(int j=0;j<16;j++){if(co[j]>hi[j])return;if(co[j]==hi[j])cand&=~ty[j];}
 for(int j=0;j<16;j++){int req=(h[j%8]==2?co[(j+8)%16]:lo[j])-co[j];if(req<=0)continue;Z z=ty[j]&cand;int n=pc(z);if(n<req)return;if(n==req){for(Z q=z;q;q&=q-1)add(first(q),1);rec(rec,cand&~z,sel|z);for(Z q=z;q;q&=q-1)add(first(q),-1);return;}}
 for(int t=0;t<14;t++)if(deg[t]){int n=pc(cand&fans[t]),a=deg[t];if(n<a)return;int y=a==1?n:a==2?n*(n-1)/2:n*(n-1)*(n-2)/6;if(y<mi){mi=y;tar=t;d=a;}}
 if(tar<0){for(int u=0;u<84;u++){int q=(bit(u)&(sel|PP[i]|NN[i]))?0:3;if(pc(sel&G.old[u])>q||pc(sel&G.yes[u])<q)return;}wbsets[i].push_back(sel);if((int)wbsets[i].size()>WSOL)over=true;return;}
 Z ls=fans[tar]&cand; cand&=~ls;
 auto pick=[&](auto&&pick,Z l,Z s,int need)->void{if(need==0){rec(rec,cand,sel|s);return;}for(;l&&!over;l&=l-1){int v=first(l);add(v,1);pick(pick,l&(l-1),s|bit(v),need-1);add(v,-1);}};
 pick(pick,ls,0,d);
 };
 Z start=G.bb[i];for(Z z=start;z;z&=z-1)add(first(z),1);rec(rec,ca&~start,start);wnodes+=nodes;if(over){wbsets[i].clear();wbounded++;return false;}return true;}
bool dfs(Board G);int TOP=3000;long long branchall=0,branchlim=0;bool Wok(Board const&G){
 vector<int> good;for(int i=0;i<7;i++){if(singleW(i,G)){if(wbsets[i].empty())return false;good.push_back(i);}}
 auto comp=[&](int i,Z a,int j,Z b){int x=wt[i][j],o=pc(a&b);if(x<2)return o==(x==1?2:3);int s=!!(a&PP[j]),t=!!(b&PP[i]);return s==t&&o==s*5;};
 vector<Z>dom[8];for(int i:good)dom[i]=wbsets[i];
 int ns=0;auto walk=[&](auto&&walk,vector<int> left,vector<Z>*opt,Board const&cur)->bool{
 branchall++;if(++ns>TOP){branchlim++;return true;}if(left.empty())return dfs(cur);
 int q=*min_element(left.begin(),left.end(),[&](int i,int j){return opt[i].size()<opt[j].size();});left.erase(find(left.begin(),left.end(),q));for(Z z:opt[q]){bool ok=true;vector<Z>d[8];for(int j:left){for(Z y:opt[j])if(comp(q,z,j,y))d[j].push_back(y);if(d[j].empty()){ok=false;break;}}
 if(!ok)continue;Board B=cur;if(!mark(B,q,z,ALL^z)||!clean(B))continue;
 for(int j:left){auto&e=d[j];e.erase(remove_if(e.begin(),e.end(),[&](Z t){return (t&B.nb[j])||(B.bb[j]&~t);}),e.end());if(e.empty()){ok=false;break;}}
 if(ok&&walk(walk,left,d,B))return true;}return false;};
 return walk(walk,good,dom,G);
}

bool dfs(Board G){if(++bnodes>cap)return true;if(!clean(G))return false;int b=-1,m=7;for(int i=0;i<7;i++){int k=__builtin_popcount(G.D[i]);if(k>1&&k<m){m=k;b=i;}}if(b<0)return strengthen(G);int d=G.D[b];for(;d;d&=d-1){G.D[b]=d&-d;if(dfs(G))return true;}return false;}
int main(int ac,char**av){if(ac>1)WNODE=atoi(av[1]);if(ac>2)WSOL=atoi(av[2]);if(ac>3)TOP=atoi(av[3]);cap=50000;string s;int rows=0,surv=0;while(getline(cin,s)){int a[120],k=0;for(int i=0;i<(int)s.size();){if(!isdigit(s[i])){i++;continue;}int z=0;while(i<(int)s.size()&&isdigit(s[i]))z=z*10+s[i++]-'0';a[k++]=z;}if(k!=67)abort();int at=4;for(int i=0;i<7;i++){int x=a[at++],y=a[at++];ma[x]=y;ma[y]=x;}fill(fans,fans+14,0);int r=0;for(int u=0;u<14;u++)for(int v=u+1;v<14;v++)if(ma[u]!=v){fans[u]|=bit(r);fans[v]|=bit(r);la[r]=(1<<u)|(1<<v);id[u][v]=id[v][u]=r++;}
 fill(aPos,aPos+84,0);fill(aNeg,aNeg+84,0);fill(aOne,aOne+84,0);Board G={};
 for(int i=0;i<7;i++){F[i]=a[at++];PP[i]=NN[i]=0;int c=0;for(int u=0;u<84;u++){int q=pc(la[u]&F[i]);if(q==2){ids[i][c++]=u;PP[i]|=bit(u);aPos[u]|=1<<i;}if(q==1)aOne[u]|=1<<i;}if(c!=6)abort();}
 for(int i=0;i<7;i++){int g=0;Z ms[3],rem=PP[i];while(rem){int u=first(rem),v=-1;for(int t=0;t<6;t++)if(!(la[u]&la[ids[i][t]]))v=ids[i][t];if(v<0||g>=3)abort();ms[g++]=bit(u)|bit(v);rem^=ms[g-1];}for(int t=0;t<3;t++){int x=a[at++],y=a[at++];int u=pr[i][t]=id[x][y];aNeg[u]|=1<<i;NN[i]|=bit(u);}int j=0;for(int v=0;v<3;v++)for(int w=0;w<3;w++)if(w!=v){int ix[]={v,w,3-v-w};for(int t=0;t<3;t++){bann[i][j][t]=ms[ix[t]];pin[i][j][t]=PP[i]^ms[ix[t]];}j++;}G.D[i]=63;}
 for(int u=0;u<84;u++){for(int i=0;i<7;i++)if((aOne[u]|aPos[u]|aNeg[u])>>i&1)G.nb[i]|=bit(u);
 for(int v=0;v<u;v++)if(!(aPos[u]&aPos[v])&&!(aNeg[u]&(aNeg[v]|aOne[v]))&&!(aNeg[v]&aOne[u])){G.yes[u]|=bit(v);G.yes[v]|=bit(u);}}
 bnodes=0;bool ok=clean(G)&&Wok(G);bsum+=bnodes;hard+=bnodes>cap;if(ok){surv++;cout<<s<<'\n';}if(!(++rows%50000))cerr<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<endl;
 }cerr<<"FINAL "<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<" row-nodes "<<rnodes<<" wnodes "<<wnodes<<" branches "<<branchall<<" limits "<<branchlim<<" incom "<<wbounded<<endl;}
