#include <bits/stdc++.h>
using namespace std;using Z=__uint128_t;Z bit(int i){return (Z)1<<i;}int pc(Z x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}int first(Z x){return (uint64_t)x?__builtin_ctzll((uint64_t)x):64+__builtin_ctzll((uint64_t)(x>>64));}
const Z ALL=(Z(1)<<84)-1;int cap=40;long long nodes=0,bsum=0,hard=0;int bnodes=0;
int F[8],ma[14],la[84],id[14][14],pr[8][3],aPos[84],aNeg[84],aOne[84],ids[8][6];Z PP[8],NN[8],fans[14],pin[8][6][3],bann[8][6][3];struct Board{Z yes[84],old[84],bb[8],nb[8];int D[8];};int changes=0;
int WNODE=50000,WSOL=512;long long wnodes=0,wbounded=0;vector<Z>wbsets[8];int wt[8][8];
bool singleW(int i,Board const&G){
 int deg[14],co[16]={},h[8],lo[16],hi[16];Z ty[16],ca=ALL&~G.nb[i];
 for(int t=0;t<14;t++)deg[t]=F[i]>>t&1?0:3;
 for(int j=0;j<8;j++){ty[j]=PP[j];ty[j+8]=NN[j];h[j]=j==i?8:pc(F[i]&F[j]);wt[i][j]=h[j];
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
 if(tar<0){wbsets[i].push_back(sel);if((int)wbsets[i].size()>WSOL)over=true;return;}
 Z ls=fans[tar]&cand; cand&=~ls;
 auto pick=[&](auto&&pick,Z l,Z s,int need)->void{if(need==0){rec(rec,cand,sel|s);return;}for(;l&&!over;l&=l-1){int v=first(l);add(v,1);pick(pick,l&(l-1),s|bit(v),need-1);add(v,-1);}};
 pick(pick,ls,0,d);
 };
 Z start=G.bb[i];for(Z z=start;z;z&=z-1)add(first(z),1);rec(rec,ca&~start,start);wnodes+=nodes;if(over)abort();return true;}
int diag[4]={};bool Wok(Board const&G){
 vector<int> good;for(int i=0;i<8;i++){if(singleW(i,G)){if(wbsets[i].empty()){diag[0]++;return false;}good.push_back(i);}}
 auto comp=[&](int i,Z a,int j,Z b){int x=wt[i][j],o=pc(a&b);if(x<2)return o==(x==1?2:3);int s=!!(a&PP[j]),t=!!(b&PP[i]);return s==t&&o==s*5;};
 vector<Z>dom[8];for(int i:good)dom[i]=wbsets[i];
 int ns=0;auto walk=[&](auto&&walk,vector<int> left,vector<Z>*opt)->bool{
 if(++ns>WNODE)abort();if(left.empty())return true;
 int q=*min_element(left.begin(),left.end(),[&](int i,int j){return opt[i].size()<opt[j].size();});left.erase(find(left.begin(),left.end(),q));for(Z z:opt[q]){bool ok=true;vector<Z>d[8];for(int j:left){for(Z y:opt[j])if(comp(q,z,j,y))d[j].push_back(y);if(d[j].empty()){ok=false;break;}}
 if(ok&&walk(walk,left,d))return true;}return false;};
 bool ret=walk(walk,good,dom);if(!ret)diag[1]++;return ret;
}

int main(int ac,char**av){if(ac>1)WNODE=atoi(av[1]);if(ac>2)WSOL=atoi(av[2]);string s;int rows=0,surv=0;while(getline(cin,s)){int a[120],k=0;for(int i=0;i<(int)s.size();){if(!isdigit(s[i])){i++;continue;}int z=0;while(i<(int)s.size()&&isdigit(s[i]))z=z*10+s[i++]-'0';a[k++]=z;}if(k!=74)abort();int at=4;for(int i=0;i<7;i++){int x=a[at++],y=a[at++];ma[x]=y;ma[y]=x;}fill(fans,fans+14,0);int r=0;for(int u=0;u<14;u++)for(int v=u+1;v<14;v++)if(ma[u]!=v){fans[u]|=bit(r);fans[v]|=bit(r);la[r]=(1<<u)|(1<<v);id[u][v]=id[v][u]=r++;}
 fill(aPos,aPos+84,0);fill(aNeg,aNeg+84,0);fill(aOne,aOne+84,0);Board G={};
 for(int i=0;i<8;i++){F[i]=a[at++];PP[i]=NN[i]=0;int c=0;for(int u=0;u<84;u++){int q=pc(la[u]&F[i]);if(q==2){ids[i][c++]=u;PP[i]|=bit(u);aPos[u]|=1<<i;}if(q==1)aOne[u]|=1<<i;}if(c!=6)abort();}
 for(int i=0;i<8;i++){int g=0;Z ms[3],rem=PP[i];while(rem){int u=first(rem),v=-1;for(int t=0;t<6;t++)if(!(la[u]&la[ids[i][t]]))v=ids[i][t];if(v<0||g>=3)abort();ms[g++]=bit(u)|bit(v);rem^=ms[g-1];}for(int t=0;t<3;t++){int x=a[at++],y=a[at++];int u=pr[i][t]=id[x][y];aNeg[u]|=1<<i;NN[i]|=bit(u);}int j=0;for(int v=0;v<3;v++)for(int w=0;w<3;w++)if(w!=v){int ix[]={v,w,3-v-w};for(int t=0;t<3;t++){bann[i][j][t]=ms[ix[t]];pin[i][j][t]=PP[i]^ms[ix[t]];}j++;}G.D[i]=63;}
 for(int u=0;u<84;u++){for(int i=0;i<8;i++)if((aOne[u]|aPos[u]|aNeg[u])>>i&1)G.nb[i]|=bit(u);
 for(int v=0;v<u;v++)if(!(aPos[u]&aPos[v])&&!(aNeg[u]&(aNeg[v]|aOne[v]))&&!(aNeg[v]&aOne[u])){G.yes[u]|=bit(v);G.yes[v]|=bit(u);}}
 bnodes=0;bool ok=Wok(G);bsum+=bnodes;hard+=bnodes>cap;if(ok){surv++;cout<<s<<'\n';}if(!(++rows%50000))cerr<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<endl;
 }cerr<<"FINAL "<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<" row-nodes "<<0<<" wnodes "<<wnodes<<" incom "<<wbounded<<" noW/tuple "<<diag[0]<<" "<<diag[1]<<endl;}
