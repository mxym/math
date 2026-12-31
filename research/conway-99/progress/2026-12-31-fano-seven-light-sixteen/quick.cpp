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
 for(int u=0;u<84;u++)for(int v=0;v<u;v++){int need=2-pc(la[u]&la[v]);Z b=bit(v);Z p=G.old[u]&G.old[v],y=G.yes[u]&G.yes[v];int l=pc(p)+!!(G.old[u]&b),h=pc(y)+!!(G.yes[u]&b);if(l>need||h<need)return false;
 if(l==need){if(!put(G,u,0,(G.old[v]&~p)|((G.old[u]&b)?0:b)))return false;if(!put(G,v,0,G.old[u]&~p))return false;}
 if(h==need){if(!put(G,u,y|(G.yes[u]&b),0)||!put(G,v,y,0))return false;}
 }
 }while(changes);return true;}
bool dfs(Board G){if(++bnodes>cap)return true;if(!clean(G))return false;int b=-1,m=7;for(int i=0;i<7;i++){int k=__builtin_popcount(G.D[i]);if(k>1&&k<m){m=k;b=i;}}if(b<0)return true;int d=G.D[b];for(;d;d&=d-1){G.D[b]=d&-d;if(dfs(G))return true;}return false;}
int main(int ac,char**av){if(ac>1)cap=atoi(av[1]);string s;int rows=0,surv=0;while(getline(cin,s)){int a[120],k=0;for(int i=0;i<(int)s.size();){if(!isdigit(s[i])){i++;continue;}int z=0;while(i<(int)s.size()&&isdigit(s[i]))z=z*10+s[i++]-'0';a[k++]=z;}if(k!=67)abort();int at=4;for(int i=0;i<7;i++){int x=a[at++],y=a[at++];ma[x]=y;ma[y]=x;}fill(fans,fans+14,0);int r=0;for(int u=0;u<14;u++)for(int v=u+1;v<14;v++)if(ma[u]!=v){fans[u]|=bit(r);fans[v]|=bit(r);la[r]=(1<<u)|(1<<v);id[u][v]=id[v][u]=r++;}
 fill(aPos,aPos+84,0);fill(aNeg,aNeg+84,0);fill(aOne,aOne+84,0);Board G={};
 for(int i=0;i<7;i++){F[i]=a[at++];PP[i]=NN[i]=0;int c=0;for(int u=0;u<84;u++){int q=pc(la[u]&F[i]);if(q==2){ids[i][c++]=u;PP[i]|=bit(u);aPos[u]|=1<<i;}if(q==1)aOne[u]|=1<<i;}if(c!=6)abort();}
 for(int i=0;i<7;i++){int g=0;Z ms[3],rem=PP[i];while(rem){int u=first(rem),v=-1;for(int t=0;t<6;t++)if(!(la[u]&la[ids[i][t]]))v=ids[i][t];if(v<0||g>=3)abort();ms[g++]=bit(u)|bit(v);rem^=ms[g-1];}for(int t=0;t<3;t++){int x=a[at++],y=a[at++];int u=pr[i][t]=id[x][y];aNeg[u]|=1<<i;NN[i]|=bit(u);}int j=0;for(int v=0;v<3;v++)for(int w=0;w<3;w++)if(w!=v){int ix[]={v,w,3-v-w};for(int t=0;t<3;t++){bann[i][j][t]=ms[ix[t]];pin[i][j][t]=PP[i]^ms[ix[t]];}j++;}G.D[i]=63;}
 for(int u=0;u<84;u++){for(int i=0;i<7;i++)if((aOne[u]|aPos[u]|aNeg[u])>>i&1)G.nb[i]|=bit(u);
 for(int v=0;v<u;v++)if(!(aPos[u]&aPos[v])&&!(aNeg[u]&(aNeg[v]|aOne[v]))&&!(aNeg[v]&aOne[u])){G.yes[u]|=bit(v);G.yes[v]|=bit(u);}}
 bnodes=0;bool ok=dfs(G);bsum+=bnodes;hard+=bnodes>cap;if(ok){surv++;cout<<s<<'\n';}if(!(++rows%50000))cerr<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<endl;
 }cerr<<"FINAL "<<rows<<' '<<surv<<' '<<bsum<<' '<<hard<<endl;}
