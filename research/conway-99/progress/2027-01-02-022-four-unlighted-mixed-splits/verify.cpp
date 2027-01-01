#include <bits/stdc++.h>
using namespace std;using U=unsigned;int pc(U x){return __builtin_popcount(x);}int lo(U x){return __builtin_ctz(x);}const U M=(1u<<22)-1,O=2047;
bool biok;int X[22],caseid; U H[5],Must[22],Domain[22],C8[16],NV[22];vector<pair<int,int>> thin;
struct Row{U row,hi,tri;};using Box=array<vector<Row>,22>;
U NN[26][18];
bool poss(U T,const U* low,const U* up,const U* host,int K){
 int f[22];fill(f,f+22,-1);U side=(1u<<K)-1;
 auto rec=[&](auto&&self,U S,U used)->bool{if(!S)return true;int u=-1;U best=0;
 for(U ss=S;ss;ss&=ss-1){int x=lo(ss);U a=(x<11?side:side<<K)&~used;
 for(U yy=T^S;yy;yy&=yy-1){int y=lo(yy);if(low[x]>>y&1)a&=host[f[y]];else if(!(up[x]>>y&1))a&=~host[f[y]];}
 if(!a)return false;if(u<0||pc(a)<pc(best)){u=x;best=a;}}
 for(U a=best;a;a&=a-1){int i=lo(a);f[u]=i;if(self(self,S^(1u<<u),used|(1u<<i)))return true;}return false;};return rec(rec,T,0);
}
long long visits,tests,okc;int maxdep,lt;bool done;
bool emb(U T,const U* adj){
 vector<int>v;for(U s=T;s;s&=s-1)v.push_back(lo(s));
 int f[22];fill(f,f+22,-1);
 function<bool(U,U)>rec=[&](U S,U used){
  if(!S)return true;int u=-1;U best=0;
  for(U s=S;s;s&=s-1){int x=lo(s);U a=(x<11?255:65280)&~used;
   for(int y:v)if(f[y]>=0)a&=adj[x]>>y&1?C8[f[y]]:~C8[f[y]];
   if(!a)return false;if(u<0||pc(a)<pc(best)){u=x;best=a;}
  }
  for(U a=best;a;a&=a-1){int i=lo(a);f[u]=i;if(rec(S^(1u<<u),used|(1u<<i)))return true;}
  f[u]=-1;return false;
 };
 return rec(T,0);
}

bool fit(int i,const Row&a,int j,const Row&b){
 bool e=a.row>>j&1;if(e!=bool(b.row>>i&1)||(a.tri&b.tri)||(e&&(a.hi&b.hi)))return false;U overlap=a.row&b.row;int left=2-e-pc(overlap);if(left<0)return false;
 if(biok&&X[i]==X[j]&&(i<11)==(j<11)){U diff=a.row^b.row;if(diff&&(((a.row&-diff&diff)!=0)==(i<j)))return false;}
 int pos=0,neg=0,c[6]={};
 for(int k=0;k<5;k++){bool si=X[i]>>k&1,sj=X[j]>>k&1;bool pi=(i<11)!=si,pj=(j<11)!=sj;if(pi!=pj)continue;
 U oi=(i<11?M^O:O),oj=(j<11?M^O:O);int ai=pc(a.row&oi&H[k]),aj=pc(b.row&oj&H[k]);ai=si?4-ai:ai-pc(a.row&~oi);aj=sj?4-aj:aj-pc(b.row&~oj);
 int lim=8-pc(H[k]&(pi?O:M^O));int w=max(0,ai+aj-lim);if(si&&sj&&(i<11)==(j<11))w=max(w,1-pc(overlap&H[k]));
 c[k]=w;(pi?pos:neg)+=w;}
 if(pos+neg>left)return false;for(auto [i,j]:thin)if(c[i]+c[j]>left)return false;return true;
}

using Deck=array<U,6>;array<U,22> base;long long leaves=0,live=0;
void embeds(U H,U*host,int n,bool nside,set<Deck>&outs){
 int f[22],side=(1<<n)-1; int pi[6];auto rec=[&](auto&&self,U S,U used)->void{
  if(!S){array<int,6> priv;int sz=0,pp=0;for(int sg=0;sg<2;sg++)for(int j=0;j<2*n;j++)if(!(used>>j&1)&&((j/n)^nside)==sg){priv[sz++]=j;if(!sg)pp++;}assert(sz==6);
   for(int i=0;i<6;i++)pi[i]=i;Deck best;bool first=1;do {do {Deck d={};
    for(int i=0;i<6;i++){int j=priv[pi[i]];for(U a=H;a;a&=a-1){int k=lo(a);if(host[j]>>f[k]&1)d[i]|=1u<<k;}for(int k=0;k<6;k++)if(host[j]>>priv[pi[k]]&1)d[i]|=1u<<(22+k);}
    if(first||d<best)best=d,first=0;
   }while(next_permutation(pi+pp,pi+6));}while(next_permutation(pi,pi+pp));outs.insert(best);return;}
  int u=-1;U best=0;
  for(U s=S;s;s&=s-1){int x=lo(s);U a=(x<11?side:side<<n)&~used;
   for(U t=H^S;t;t&=t-1){int y=lo(t);a&=(base[x]>>y&1)?host[f[y]]:~host[f[y]];}
   if(!a)return;if(u<0||pc(a)<pc(best))u=x,best=a;}
  for(U a=best;a;a&=a-1){f[u]=lo(a);self(self,S^(1u<<u),used|(a&-a));}
 };rec(rec,H,0);
}

bool extend(U H,const Deck&q,int pp,set<Deck>* choices=nullptr){
 U g[28]={};copy(base.begin(),base.end(),g);vector<U> opts[6];
 for(int j=0;j<6;j++){g[22+j]=q[j];for(U u=q[j]&M;u;u&=u-1)g[lo(u)]|=1u<<(22+j);}
 U C=M^H;int need[22]={};for(U u=C;u;u&=u-1){int i=lo(u);need[i]=4-pc(base[i]&C);}
 auto good=[&](){for(int i=0;i<28;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])>2-int(g[i]>>j&1))return false;return true;};
 if(!good())return false;
 for(int j=0;j<6;j++){int k=pc(q[j]&M);U V=C&(j<pp?O:M^O);for(U u=V;;u=(u-1)&V){if(pc(u)==k)opts[j].push_back(u);if(!u)break;}}
 auto rec=[&](auto&&self,int j)->bool{if(j==6){for(U u=C;u;u&=u-1)if(need[lo(u)])return false;if(choices){Deck k;copy(g+22,g+28,k.begin());choices->insert(k);return false;}return true;}
 for(U u:opts[j]){bool yes=1;for(U v=u;v;v&=v-1)if(need[lo(v)]<=0)yes=0;if(!yes)continue;
 g[22+j]|=u;for(U v=u;v;v&=v-1){int x=lo(v);need[x]--;g[x]|=1u<<(22+j);}
 if(good()&&self(self,j+1))return true;
 for(U v=u;v;v&=v-1){int x=lo(v);need[x]++;g[x]^=1u<<(22+j);}g[22+j]^=u;
 }return false;};return rec(rec,0);
}
int one(U H, bool verbose, set<Deck>&outs) {
 set<Deck> q;embeds(H,C8,8,0,q);int pp=8-pc(H&O);
 for(auto &a:q)if(extend(H,a,pp))outs.insert(a);
 if(verbose)cout<<q.size()<<":"<<outs.size()<<" ";return outs.size();
}


bool packleaf(){
 vector<vector<Deck>> boxes(5);int L[22][22]={};for(int i=0;i<22;i++)for(int k=0;k<i;k++)L[i][k]=2-((base[i]>>k)&1)-pc(base[i]&base[k]);
 for(int i=0;i<5;i++){set<Deck> z,good;embeds(H[i],C8,8,0,z);int pp=8-pc(H[i]&O);for(auto &d:z)extend(H[i],d,pp,&good);if(good.empty())return false;boxes[i].assign(good.begin(),good.end());}
 sort(boxes.begin(),boxes.end(),[](auto&a,auto&b){return a.size()<b.size();});
 vector<U>marks;auto go=[&](auto&&self,int n)->bool{if(n==5)return true;
 for(auto &d:boxes[n]){bool yes=true;for(U v:d)for(auto w:marks)if(pc(v&M&w)>2)yes=false;if(!yes)continue;
 for(auto v:d)for(U a=v&M;a;a&=a-1)for(U b=(a&(a-1));b;b&=b-1){int i=lo(b),k=lo(a);if(--L[i][k]<0)yes=false;}
 for(auto v:d)marks.push_back(v&M);if(yes&&self(self,n+1))return true;marks.resize(marks.size()-6);
 for(auto v:d)for(U a=v&M;a;a&=a-1)for(U b=(a&(a-1));b;b&=b-1)++L[lo(b)][lo(a)];
 }return false;};return go(go,0);
}
void dfs(Box r,int depth){
 visits++;maxdep=max(maxdep,depth);
 
 bool change=1;while(change){change=0;for(int i=0;i<22;i++){int w=0;for(auto a:r[i]){bool yes=1;for(int j=0;j<22&&yes;j++)if(i!=j){bool seen=0;for(auto b:r[j])if(fit(i,a,j,b)){seen=1;break;}yes=seen;}if(yes)r[i][w++]=a;}
 if(!w)return;if(int(r[i].size())!=w)change=1;r[i].resize(w);}}
 U low[22],up[22];for(int i=0;i<22;i++){low[i]=M;up[i]=0;for(auto rr:r[i]){low[i]&=rr.row;up[i]|=rr.row;}}
 int el=0, en=0, lp=0;for(int x=0;x<22;x++){int ll=pc(low[x]&(x<11?O:M^O));lp+=ll*(ll-1)/2;(x<11?el:en)+=ll;}int e=max(el,en)/2;
 int emax=0;for(auto T:H){if(!poss(T,low,up,C8,8))return;int E=0;for(U ss=T;ss;ss&=ss-1){int i=lo(ss);E+=min(4,pc(T&up[i]));}emax+=E/2;}if(310-4*emax>44-9*e-lp)return;
 
 int v=-1;for(int i=0;i<22;i++)if(r[i].size()>1&&(v<0||r[i].size()<r[v].size()))v=i;
 if(v<0){for(int i=0;i<22;i++)base[i]=r[i][0].row;leaves++;tests++;bool ok=packleaf();if(ok){if(live<10){cout<<"open "<<caseid<<" ";for(auto r:base)cout<<r<<" ";cout<<endl;}live++;okc++;done=true;}return;}
 for(auto a:r[v]){Box b=r;b[v]={a};dfs(move(b),depth+1);if(done)return;}
}
int main(){int no=0;
 for(int c:{43,86,89,101,149,172,178,202}){int q=8+no++;C8[q]=c;for(U s=c;s;s&=s-1)C8[lo(s)]|=1u<<q;}
 while(cin>>caseid){for(int&i:X)cin>>i;fill(H,H+5,0);fill(Must,Must+22,0);thin.clear();
 for(int i=0;i<22;i++)for(int k=0;k<5;k++)if(X[i]>>k&1)H[k]|=1u<<i;
 for(int i=0;i<5;i++)for(int j=0;j<i;j++){U t=H[i]&H[j];if(pc(t)==2)thin.emplace_back(i,j);else{assert(pc(t)==4&&pc(t&O)==2);for(U u=t;u;u&=u-1){int x=lo(u);Must[x]|=t&(x<11?M^O:O);}}}
 {int f[5][5]={};for(int i=0;i<5;i++)for(int j=0;j<5;j++)f[i][j]=i!=j&&pc(H[i]&H[j])==4?2:0;
 int d=1;for(int i=0;i<5;i++){int a=i;while(a<5&&!f[a][i])a++;if(a==5){d=0;break;}if(a!=i){swap(f[i],f[a]);d=-d;}int t=f[i][i];d=(d*t+49)%7;int u=1;while(u*t%7!=1)u++;for(int j=i+1;j<5;j++){int c=f[j][i]*u%7;for(int k=i;k<5;k++)f[j][k]=(f[j][k]-c*f[i][k]+49)%7;}}if(d==3||d==5||d==6){cout<<"nonsquare "<<caseid<<endl;continue;}}
 for(int i=0;i<22;i++){U ok=M^(1u<<i);for(int j=0;j<22;j++)if(j!=i){bool allow=(i<11)!=(j<11)||((X[i]^X[j])==31);for(auto [k,l]:thin){int f=(1-(X[i]>>k&1)-(X[i]>>l&1))*(i<11?1:-1),g=(1-(X[j]>>k&1)-(X[j]>>l&1))*(j<11?1:-1);if(f*g==1)allow=0;}if(!allow)ok&=~(1u<<j);}Domain[i]=ok;}
 biok=true;for(int i=0;i<22;i++)if(Domain[i]&(i<11?O:M^O))biok=false;
 Box a;visits=tests=okc=maxdep=done=lt=0;U fl=0;
 for(int i=0;i<22;i++){
 if((Must[i]&Domain[i])!=Must[i]){fl=1;break;}U fr=Domain[i]^Must[i],opp=i<11?M^O:O;
 for(U t=fr;;t=(t-1)&fr){U v=t|Must[i];int l=pc(v&~opp);if(pc(v&opp)==l+4&&pc(v)<=14){U hi=0,tri=0;bool yes=1;
 for(int k=0;k<5&&yes;k++){int q=pc(v&H[k]&opp);if(X[i]>>k&1){int z=4+l-q;if(z<0||z>3||q>4)yes=0;if(z==3)tri|=1u<<k;}else{if(q>2||q<l)yes=0;if(q==2)hi|=1u<<k;}}
 int tot=0; for(int k=0;k<5;k++){int q=pc(v&H[k]&opp);tot+=X[i]>>k&1?4-q:q-l;} if(tot+pc(v)>14)yes=0; int ixthin=5;
 for(auto [k,m]:thin){U tk=H[k],tm=H[m],positive=0,negative=0;for(int j=0;j<22;j++){int sg=(j<11?1:-1)*(1-int(tk>>j&1)-int(tm>>j&1));if(sg>0)positive|=1u<<j;if(sg<0)negative|=1u<<j;}
 int cp=pc(v&positive),cn=pc(v&negative);
 for(int z:{k,m}){bool selected=(X[i]>>z)&1;int r=pc(v&H[z]&opp);int num=selected?4-r:r-l; if(num<0){yes=0;break;}bool isplus=(i<11)==selected; if(isplus)cp+=num;else cn+=num;}
 if((positive>>i)&1){if(cp!=0||cn!=4)yes=0;}else if((negative>>i)&1){if(cp!=4||cn!=0)yes=0;}else{if(cp!=cn||cp>3)yes=0;if(cp==3)tri|=1u<<ixthin;}
 ixthin++;}
 for(int j=0;j<22&&yes;j++)if(i!=j&&pc(v&Must[j])>2-int(v>>j&1))yes=0;
 if(yes)a[i].push_back({v,hi,tri});}if(!t)break;}
 if(a[i].empty()){fl=2;break;}}
 if(!fl)dfs(move(a),0);
 cout<<"case "<<caseid<<" "<<fl<<" "<<visits<<" "<<tests<<" "<<okc<<" "<<lt<<" "<<maxdep<<endl;
 }
 cout<<"22-site leaves "<<leaves<<" remaining "<<live<<endl;assert(!live);

}
