#include <bits/stdc++.h>
using namespace std;using ll=unsigned long long;
int pc(ll b){return __builtin_popcountll(b);}
ll rect[6],tt[6][24];int X[3],Y[3],I[8],J[8],grp[8],grq[8];long long cnt[8],nfin,ok;int nbase; ll zcross,zused;
bool local(ll O){
 int r[8]={},c[8]={};
 for(int i=0;i<8;i++){r[i]=O>>(8*i)&255;for(int j=0;j<8;j++)if(r[i]>>j&1)c[j]|=1<<i;}
 for(int s=0;s<2;s++){int *v=s?c:r,*W=s?X:Y,*group=s?grq:grp,*poss=s?J:I;
 for(int i=0;i<8;i++){
  int g=group[i];
  if(pc(v[i])>4+pc(poss[i])-(g>=0))return false;
  for(int j=0;j<3;j++)if(pc(v[i]&W[j])+(g>=0&&j!=g)>2)return false;
  for(int j=0;j<i;j++)if(pc(v[i]&v[j])+(g>=0&&group[j]==g)>2)return false;
 }}return true;
}

using Arr=array<int,8>;
struct shoreG {Arr a;int e;};vector<shoreG> XX,YY;
vector<shoreG> shores(int *allow){
 vector<pair<int,int>> E;for(int i=0;i<8;i++)for(int j=0;j<i;j++)if(allow[i]>>j&1)E.push_back({i,j});
 vector<shoreG> ret;
 for(int b=0;b<(1<<E.size());b++){if(pc(b)>2)continue;Arr x{};for(int k=0;k<E.size();k++)if(b>>k&1){auto [i,j]=E[k];x[i]|=1<<j;x[j]|=1<<i;}ret.push_back({x,pc(b)});}
 return ret;
}
long long rem[3],vis[9];
void close22(ll base,ll used){
 Arr init{},block{},carry{},ct{},cm{};for(int i=0;i<8;i++){init[i]=base>>(8*i)&255;block[i]=used>>(8*i)&255;for(int j=0;j<8;j++){ct[j]+=init[i]>>j&1;cm[j]+=!(block[i]>>j&1);}}
 if(nbase==0&&(!(init[0]&1)||!(init[1]&2)))return;
 for(auto &[x,ex]:XX){
 vector<int> opts[8];bool fail=0;
 for(int i=0;i<8&&!fail;i++){
   int need=4+pc(x[i])-(grp[i]>=0);int free=255^block[i];
   for(int u=free;;u=(u-1)&free){
    int k=init[i]|u;bool good=(pc(k)==need);
    for(int t=0;good&&t<3;t++)if(pc(k&Y[t])+(grp[i]>=0&&grp[i]!=t)>2)good=0;
    if(good)opts[i].push_back(k);if(!u)break;
   }
   if(opts[i].empty())fail=1;
 }if(fail)continue;
 for(auto &[y,ey]:YY){if(ex!=ey)continue;
  Arr target{},rst{},cols{};bool bad=0;for(int j=0;j<8;j++){target[j]=4+pc(y[j])-(grq[j]>=0);if(ct[j]>target[j]||ct[j]+cm[j]<target[j])bad=1;}
  if(bad)continue;
  auto dfs=[&](auto self,int i)->void{
   if(i==8){
    for(int j=0;j<8;j++)if(pc(cols[j])!=target[j])return;
    // graph on p+,q-,X+,Y-.
    array<int,22> n{};auto add=[&](int a,int b){n[a]|=1<<b;n[b]|=1<<a;};
    for(int k=0;k<3;k++)for(int j=0;j<3;j++)if(k!=j)add(k,3+j);
    for(int k=0;k<8;k++){
     if(grp[k]>=0)add(k+6,grp[k]+3);if(grq[k]>=0)add(k+14,grq[k]);
     for(int j=0;j<8;j++)if(rst[k]>>j&1)add(6+k,14+j);
     for(int j=0;j<k;j++){if(x[k]>>j&1)add(6+k,6+j);if(y[k]>>j&1)add(14+k,14+j);}
    }
    for(int k=0;k<22;k++)for(int j=0;j<k;j++)if(pc(n[j]&n[k])>2-(n[j]>>k&1))return;
    rem[ex]++;if(true){cout<<"ok "<<nbase<<" "<<ex<<" "<<base;for(auto v:n)cout<<" "<<v;cout<<endl;}return;
   }
   for(int z:opts[i]){
    bool gd=1;for(int j=0;j<i;j++)if(pc(z&rst[j])+pc(x[i]&x[j])+(grp[i]>=0&&grp[i]==grp[j])>2-(x[i]>>j&1)){gd=0;break;}if(!gd)continue;
    for(int j=0;j<8;j++)if(z>>j&1){if(pc(cols[j])>=target[j])gd=0;for(int k=0;k<j;k++)if(z>>k&1&&1+pc(cols[j]&cols[k])+pc(y[k]&y[j])+(grq[j]>=0&&grq[j]==grq[k])>2-(y[j]>>k&1))gd=0;}
    if(!gd)continue;rst[i]=z;for(int j=0;j<8;j++)if(z>>j&1)cols[j]|=1<<i;
    self(self,i+1);for(int j=0;j<8;j++)if(z>>j&1)cols[j]^=1<<i;
   }
  };dfs(dfs,0);
 }}
}
void rec(int k,ll on,ll used){
 cnt[k]++;
 if(k==6){nfin++;close22(on,used);ok++;return;}
 for(ll z:tt[k]){if(((z^on)&used&rect[k])||!local(z|on))continue;rec(k+1,z|on,used|rect[k]);}
}
int main(){
 string line;getline(cin,line);getline(cin,line);
 for(nbase=0;nbase<2;nbase++){
 getline(cin,line);string tag;cin>>tag;assert(tag=="B");for(auto &r:rect)cin>>r;
 for(auto &r:tt){cin>>tag;assert(tag=="C");for(auto&x:r)cin>>x;}
 for(auto x:{X,Y,I,J}){int len=x==X||x==Y?3:8;cin>>tag;for(int i=0;i<len;i++)cin>>x[i];}
 getline(cin,line);
 for(int i=0;i<8;i++){grp[i]=grq[i]=-1;for(int t=0;t<3;t++){if(X[t]>>i&1)grp[i]=t;if(Y[t]>>i&1)grq[i]=t;}}
 memset(cnt,0,sizeof cnt);nfin=ok=0;memset(rem,0,sizeof rem);XX=shores(I);YY=shores(J);rec(0,0,0);cout<<"tot "<<nbase;for(int i=0;i<7;i++)cout<<" "<<cnt[i];cout<<" final";for(auto z:rem)cout<<" "<<z;cout<<endl;
 }
}
