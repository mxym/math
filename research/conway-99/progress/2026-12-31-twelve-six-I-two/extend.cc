#include <bits/stdc++.h>
using namespace std;using V=array<int,12>;int pc(int x){return __builtin_popcount((unsigned)x);}int lo(int x){return __builtin_ctz((unsigned)x);}struct K{int f[14],a[14],n[12],D[12],fc[12][12],cap[12][14],deg[14],u4,u6;};map<V,vector<K>>mp;int src[12],U[12][12],A[12],tau[12],val[12],dem[12],df[12][12],oo,orig,ct[6];long long tests=0,win=0;
bool can(const K&g){
 for(int i=0;i<12;i++){if(g.D[i]>dem[i])return false;for(int j=0;j<i;j++)if(df[i][j]<g.fc[i][j])return false;for(int t=0;t<14;t++)if(pc(A[i]&g.f[t])>g.cap[i][t])return false;}
 // To reach each parental codegree with all 12 physical odd sites, all 14 named exterior rows are already spent. Each genuine remaining high footprint consumes this residual budget in a nonnegative integer partition.
 int ht[7]{};for(int i=0;i<12;i++)ht[2*tau[i]]++;int j6=ht[6]+g.u6,b4=ht[4]+g.u4;
 bool ok=false;for(int b=j6;b<=3;b++){if(ht[6]&&b!=1)continue;if(8-3*b-b4<0)continue;ok=true;}
 if(!ok)return false;
 for(int a=0;a<14;a++){if(pc(g.f[a])<4)continue;for(int t=0;t<a;t++)if(pc(g.f[t]&g.f[a])>2)return false;}
 return true;}
int nr,split,Bh,which[26],nf[70][12],perm[70][26],qty[70];
bool fits(int u,int k,int m){int b=k|(m<<14);
 for(int j=0;j<26;j++)if(!(perm[u][j]&(1<<(b>>j&1))))return false;
 for(int j=0;j<4;j++)if((k>>j&1)!=(nf[u][j]<0)||(k>>(j+10)&1)!=(nf[u][8+j]<0))return false;
 int dtI=4;for(int j=0;j<4;j++)dtI+=2*(nf[u][4+j]-nf[u][j]);dtI+=(pc(m&63)-pc(m>>6))/2;
 int must=0;for(int v=0;v<14;v++)if((k>>v)&1){int r=which[v],w=0;for(int j=0;j<4;j++)w+=nf[r][4+j]-nf[r][j];must+=w==-2;}
 int rem=14-pc(k)-pc(m);if(dtI<must||dtI>must+rem)return false;
 for(int j=0;j<4;j++){
  int t=4+4*nf[u][j+4];for(int z=b;z;z&=z-1)t+=nf[which[lo(z)]][j+4];if(t<0||t>rem)return false;
 }
 return true;}
void getroles(char*fn){ifstream cl(fn);cl>>nr>>split>>Bh;for(int&k:which)cl>>k;for(int u=0;u<nr;u++){cl>>qty[u];for(int &x:nf[u])cl>>x;for(int&v:perm[u])cl>>v;}assert(nr>0&&nr<70&&cl);}

int capX[12][12],dX[12],pX[4096],s2[2][12],steps2=0,ok2=0;long long subnodes=0;vector<int>choice;
bool starX(int m,int nD,const int Q0[12],bool self=false){
 int Q[12];copy(Q0,Q0+12,Q);for(int j=0;j<12;j++)if(Q[j]<0)return false;vector<int>cn;vector<int>by[12];for(int k=1;k<4096;k++)if(pX[k]>int(self&&k==m)&&pc(k&m)<=1){
 bool ok=true;for(int t=k;t;t&=t-1)if(!Q[lo(t)]){ok=false;break;}if(ok){for(int t=k;t;t&=t-1)by[lo(t)].push_back(cn.size());cn.push_back(k);}}
 vector<bool>used(cn.size());auto rec=[&](auto&&fn,int d)->bool{
  int q=-1,best=10000;vector<int>can;for(int j=0;j<12;j++)if(Q[j]){vector<int>ls;for(int i:by[j])if(!used[i]){bool ok=true;for(int t=cn[i];t;t&=t-1)if(!Q[lo(t)]){ok=false;break;}if(ok)ls.push_back(i);}if((int)ls.size()<Q[j])return false;if((int)ls.size()<best){q=j;best=ls.size();can=move(ls);}}
  if(q<0)return d<=nD&&d+pX[0]-(self&&m==0)>=nD;if(d>=nD)return false;
  vector<int>reset;for(int i:can){used[i]=1;reset.push_back(i);for(int v=cn[i];v;v&=v-1)Q[lo(v)]--;bool yes=fn(fn,d+1);for(int v=cn[i];v;v&=v-1)Q[lo(v)]++;if(yes){for(int v:reset)used[v]=0;return true;}}for(int v:reset)used[v]=0;return false;};return rec(rec,0);
}
bool fullX(const K&g){vector<tuple<int,int,int>> pts;
 fill(pX,pX+4096,0);for(int i=0;i<12;i++)for(int j=0;j<i;j++)pX[(1<<i)|(1<<j)]=capX[i][j];for(int h:choice)pX[h]++;
 pX[0]=73-accumulate(pX,pX+4096,0);if(pX[0]<0)return false;
 for(int h=0;h<14;h++){
 int Q[12];for(int i=0;i<12;i++)Q[i]=g.cap[i][h]-pc(A[i]&g.f[h]);
 if(!starX(g.f[h],14-pc(g.a[h])-pc(g.f[h]),Q))return false;
 }
 // Every one of the remaining 73 sees a signed balance on its O signature and 10 kernel ports. Test existence of a correct subset of the 14 named stations; all prospective other neighbors come from actual remaining footprints.
 for(int m=0;m<4096;m++)if(pX[m]){
 int tr=0;for(int r=m;r;r&=r-1)tr+=val[lo(r)];int q0[12];for(int i=0;i<12;i++)q0[i]=2-(m>>i&1)-pc(m&A[i]);bool ok=false;
 for(int k=0;k<16384;k++){
  if(2*(pc(k&117)-pc(k&906))+tr)continue;bool good=true;for(int j=0;j<14;j++)if(pc(k&g.a[j])+pc(m&g.f[j])+(k>>j&1)>2){good=false;break;}if(!good)continue;
  for(int t=k;t&&good;t&=t-1){int j=lo(t);for(int u=k&((1<<j)-1);u;u&=u-1){int t0=lo(u);if(pc(g.a[j]&g.a[t0])+pc(g.f[j]&g.f[t0])+(g.a[j]>>t0&1)>=2){good=false;break;}}
   for(int u=m;u&&good;u&=u-1){int r=lo(u);if(g.cap[r][j]<=pc(A[r]&g.f[j]))good=false;}}
  if(!good)continue;int Q[12];for(int j=0;j<12;j++)Q[j]=q0[j]-pc(k&g.n[j]);vector<int>pp;for(int u=0;u<nr;u++)if((u>=split||qty[u]>0)&&fits(u,k,m))pp.push_back(u);
 if(!pp.empty()&&starX(m,14-pc(m)-pc(k),Q,true))for(int u:pp){ok=true;pts.push_back(make_tuple(u,k,m));}
 }
 if(!ok)return false;
 }
  // For each fixed O footprint, all its copies must select a possible (original role,14-mask).
 auto test=[&](auto cf,int target){int low=0,high=0;int mn[4096],mx[4096];fill(mn,mn+4096,INT_MAX);fill(mx,mx+4096,INT_MIN);
 for(auto [u,k,m]:pts){int d=cf(u,k|(m<<14));mn[m]=min(mn[m],d);mx[m]=max(mx[m],d);}
 for(int m=0;m<4096;m++)if(pX[m]){if(mn[m]>mx[m])return false;low+=pX[m]*mn[m];high+=pX[m]*mx[m];}
 return low<=target&&target<=high;};
 for(int u=0;u<split;u++)if(!test([&](int r,int w){return int(r==u);},qty[u]))return false;
 int adj[26];for(int i=0;i<14;i++)adj[i]=g.a[i]|(g.f[i]<<14);for(int i=0;i<12;i++)adj[14+i]=g.n[i]|(A[i]<<14);
 for(int i=0;i<26;i++){
 if(!test([&](int r,int w){return (w>>i)&1;},14-pc(adj[i])))return false;
 for(int j=0;j<i;j++)if(!test([&](int r,int w){return (w>>i)&(w>>j)&1;},2-(adj[i]>>j&1)-pc(adj[i]&adj[j])))return false;
 for(int j=0;j<12;j++){int tar=4*nf[which[i]][j]+(j>=4&&j<8?4:2);
 for(int z=adj[i];z;z&=z-1)tar+=nf[which[lo(z)]][j];
 if(!test([&](int r,int w){return -((w>>i)&1)*nf[r][j];},tar))return false;}}
 return true;
}
bool searchX(const K&g,vector<int>&ls,int a4,int a6){
 subnodes++;if(!a4&&!a6){if(accumulate(dX,dX+12,0)!=0)return false;steps2++;if(fullX(g)){ok2++;return true;}return false;}
 vector<int>opt,by[12];for(int v:ls){
  int x=pc(v)==4?1:2;if(!(x==1?a4:a6))continue;bool ok=true;for(int t=v;t&&ok;t&=t-1){int i=lo(t);if(dX[i]<x)ok=false;for(int u=v&((1<<i)-1);u&&ok;u&=u-1)if(!capX[i][lo(u)])ok=false;}if(!ok)continue;
  for(int h:choice)if(pc(h&v)>2)ok=false;if(!ok)continue;opt.push_back(v);for(int t=v;t;t&=t-1)by[lo(t)].push_back(v);
 }
 int idx=-1;for(int k=0;k<12;k++)if(dX[k]){if(by[k].empty())return false;if(idx<0||by[idx].size()>by[k].size())idx=k;}if(idx<0)return false;
 for(int v:by[idx]){int x=pc(v)==4?1:2;auto mark=[&](int s){for(int t=v;t;t&=t-1){int i=lo(t);dX[i]-=x*s;for(int u=v&((1<<i)-1);u;u&=u-1)capX[i][lo(u)]-=s;}};
 choice.push_back(v);mark(1);vector<int>rest;for(int t:opt)if(!(t>>idx&1)||t>v)rest.push_back(t);bool ok=searchX(g,rest,a4-(x==1),a6-(x==2));mark(-1);choice.pop_back();if(ok)return true;
 }
 return false;
}
bool realX(const K&g){
 for(int j=0;j<12;j++){dX[j]=dem[j]-g.D[j];for(int l=0;l<j;l++)capX[j][l]=df[j][l]-g.fc[j][l];}
 vector<int>ls;for(int m=1;m<4096;m++)if(pc(m)==4||pc(m)==6){bool ok=true;for(int i=0;i<12;i++)if(pc(A[i]&m)+(m>>i&1)>2)ok=false;for(int j=0;j<14;j++)if(pc(m&g.f[j])>2)ok=false;if(ok)ls.push_back(m);}
 int b4=g.u4,b6=g.u6;bool j6=false;for(int j=0;j<12;j++){b4+=tau[j]==2;b6+=tau[j]==3;j6|=tau[j]==3;}for(int b=b6;b<=3;b++){if(j6&&b!=1)continue;if(8-3*b-b4<0)continue;if(searchX(g,ls,8-3*b-b4,b-b6))return true;}return false;
}

int main(int argc,char**argv){getroles(argv[4]);ifstream in(argv[1]),base(argv[2]),ki(argv[3]);in>>orig;for(int&k:src)in>>k;int tmp;for(int i=0;i<96;i++)in>>tmp;for(auto&f:U)for(auto&v:f)in>>v;
 int n=0;V v;while(ki>>v[0]){for(int i=1;i<12;i++)ki>>v[i];K g{};for(int&t:g.f)ki>>t;for(int&t:g.a)ki>>t;
 for(int i=0;i<12;i++)for(int j=0;j<14;j++)if(g.f[j]>>i&1){g.n[i]|=1<<j;g.D[i]+=pc(g.f[j])/2-1;}for(int i=0;i<12;i++){for(int j=0;j<=i;j++)g.fc[i][j]=pc(g.n[i]&g.n[j]);for(int t=0;t<14;t++)g.cap[i][t]=2-(g.n[i]>>t&1)-pc(g.n[i]&g.a[t]);}
 for(int j=0;j<14;j++){g.u6+=pc(g.f[j])==6;g.u4+=pc(g.f[j])==4;}mp[v].push_back(g);n++;}
 int nd=0,passed=0,matched=0;while(base>>A[0]){nd++;for(int i=1;i<6;i++)base>>A[i];for(int i=0;i<6;i++)A[i]<<=6;for(int i=0;i<6;i++){A[6+i]=0;for(int j=0;j<6;j++)A[6+i]|=((A[j]>>(6+i))&1)<<j;}
 for(int i=0;i<12;i++){tau[i]=pc(A[i])/2;val[i]=U[i][0]+U[i][2]-U[i][1]-U[i][3]+U[i][4]+U[i][6]-U[i][5]-U[i][7];}
 for(int i=0;i<12;i++){v[i]=0;dem[i]=4-tau[i];for(int m=A[i];m;m&=m-1){int t=lo(m);v[i]+=val[t];dem[i]-=tau[t]-1;}for(int j=0;j<i;j++)df[i][j]=2-(A[i]>>j&1)-pc(A[i]&A[j]);}
 auto it=mp.find(v);if(it==mp.end())continue;matched++;int h=0;for(int z=0;z<it->second.size();z++){auto&k=it->second[z];tests++;if(can(k)&&realX(k)){win++;h++;}}
 if(h){passed++;cout<<nd-1<<" "<<h<<"\n";}
 }cerr<<"joined "<<orig<<" words "<<nd<<" K "<<n<<" keys "<<mp.size()<<" matched "<<matched<<" tests "<<tests<<" win "<<win<<" tables "<<steps2<<" subnodes "<<subnodes<<" words live "<<passed<<endl;}
