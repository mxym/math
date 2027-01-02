#include <bits/stdc++.h>
using namespace std; using U=unsigned long long;using V=vector<U>; U b(int i){return 1ull<<i;} int pc(U v){return __builtin_popcountll(v);} int ct(U v){return __builtin_ctzll(v);}const U BASE=(1ull<<26)-1;
extern "C" void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
struct Real{
 int n; V K;double Z[60][60]{},one[60]{},sum=0;bool ok=true,usable=false;
 __int128 qt(const long long *q)const{long long ss=0;__int128 z=0;
  for(int i=0;i<n;i++){ss+=q[i];z+=(__int128)27*q[i]*q[i];for(U t=K[i]&(b(i)-1);t;t&=t-1)z-=(__int128)18*q[i]*q[ct(t)];}
  return z+(__int128)ss*ss;
 }
 Real(V const&M):n(M.size()),K(M){int nn=n,cap=8192,res;double H[3600]{},vals[60],w[8192];char Vv='V',Uu='U';
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i+j*n]=1+27*(i==j)-9*int(bool(K[i]&b(j)));dsyev_(&Vv,&Uu,&nn,H,&nn,vals,w,&cap,&res);if(res)return;
 for(int k=0;k<n&&vals[k]<-1e-7;k++){long long q[60];for(int i=0;i<n;i++)q[i]=llround(20000*H[i+k*n]);if(qt(q)<0){ok=false;return;}}
 for(int k=0;k<n;k++){
   double d=vals[k]>1e-7?1/vals[k]:200;
   for(int i=0;i<n;i++){double u=H[i+k*n]*d;for(int j=0;j<n;j++)Z[i][j]+=u*H[j+k*n];}}
 for(int i=0;i<n;i++){one[i]=std::accumulate(Z[i],Z[i]+n,0.0);sum+=one[i];}
 usable=true;
 }
 bool add(U m)const{if(!usable)return true;double a=sum;for(U s=m;s;s&=s-1){int i=ct(s);a-=18*one[i];for(U t=m;t;t&=t-1)a+=81*Z[i][ct(t)];}
 if(a<28+1e-7)return true;long long q[60],inner=0;
 for(int i=0;i<n;i++){double z=one[i];for(U t=m;t;t&=t-1)z-=9*Z[i][ct(t)];if(!std::isfinite(z)||std::abs(z)>19000)return true;q[i]=llround(512*z);inner+=q[i]*(1-9*int(bool(m&b(i))));}return qt(q)-1024*inner+28*512*512>=0;
 }
};

struct NeedH{
 int lo[3]={99,99,99},hi[3]={-1,-1,-1};
 bool make(int h,int have[3],bool fano=false){
   auto tryit=[&](int a,int b,int c){
    int v[]={a,b,c};for(int l=0;l<3;l++)if(v[l]<have[l])return;
    for(int l=0;l<3;l++)lo[l]=min(lo[l],v[l]-have[l]),hi[l]=max(hi[l],v[l]-have[l]);
   };
   if(fano){if(h<0)tryit(0,10,0);else if(h==0)tryit(0,14,0);else if(h==1)tryit(3,9,0);}
   else if(h<0)tryit(0,8,2);
   else for(int q=0;q<=(h==0?3:4);q++){int a=q+(h==0?2:h==1?-1:-4);if(a<0||a>(h==0?5:h==1?3:0))continue;tryit(q,14-2*h-q-a,a);}
   return hi[0]>=0;
 }
};


struct MaxFlow{
 struct E{int to,ix,cap;};std::vector<std::vector<E>> G;std::vector<int> dist,ind;MaxFlow(int n):G(n),dist(n),ind(n){}
 void add(int a,int b,int v){if(v>0){int i=G[a].size(),j=G[b].size();G[a].push_back({b,j,v});G[b].push_back({a,i,0});}}
 bool bfs(int t){fill(dist.begin(),dist.end(),-1);queue<int>q;q.push(0);dist[0]=0;while(!q.empty()){int i=q.front();q.pop();for(auto e:G[i])if(e.cap&&dist[e.to]<0)dist[e.to]=dist[i]+1,q.push(e.to);}return dist[t]>=0;}
 int dfs(int i,int t,int v){if(i==t)return v;for(int &j=ind[i];j<(int)G[i].size();j++){auto&e=G[i][j];if(e.cap&&dist[e.to]==dist[i]+1){int x=dfs(e.to,t,min(v,e.cap));if(x){e.cap-=x;G[e.to][e.ix].cap+=x;return x;}}}return 0;}
 int run(int t){int u=0;while(bfs(t)){fill(ind.begin(),ind.end(),0);while(int w=dfs(0,t,999))u+=w;}return u;}
};

struct Scan{
 int nlim=500,dlim=12;long nodes=0,maxn=0;int sn=0;long long totalnodes=0;
 U sup[2]{},pos[2]{};
 map<U,int>quota[2];V initial;
 void setup(V const&K,U fp,U fm,U dp,U dm,V const&H){
 pos[0]=fp;pos[1]=dp;sup[0]=fp|fm;sup[1]=dp|dm;
 for(int f=0;f<2;f++){
  quota[f][0]=f==0?15:11;for(U a=pos[f];a;a&=a-1)for(U q=sup[f]&~pos[f];q;q&=q-1){
  auto i=ct(a),j=ct(q);quota[f][b(i)|b(j)]=2-int(bool(K[i]&b(j)));}}
 for(U h:H){quota[1][h]++;for(U aa=h&dp;aa;aa&=aa-1)for(U bb=h&dm;bb;bb&=bb-1)quota[1][b(ct(aa))|b(ct(bb))]--;}
 for(auto [f,w]:quota[0])for(auto [d,v]:quota[1])if(w&&v&&((f^d)&15)==0)initial.push_back(f|d);
 }

 bool white(V const&G,V const&H){int k=G.size();U f=sup[0],d=sup[1],w0=0;int c[2]{};
  for(int i=0;i<k;i++){
   if((b(i)&d)&&!(b(i)&f)&&!(G[i]&f))w0|=b(i);
   if((b(i)&f)&&!(b(i)&d)&&!(G[i]&d))c[bool(b(i)&pos[0])]++;
  }
  int known=pc(w0);assert(known==0||known==2);
  U avail=0;for(int j=0;j<8;j++){
   if(H[j]&f)continue;bool pass=true;
   for(int i=0;i<k;i++)if((b(i)&f)&&!(b(i)&d)&&(G[i]&d)==H[j])pass=false;
   if(pass)avail|=b(j);
  }
  for(U ss=avail;;ss=(ss-1)&avail){
   int nh=pc(ss),ne=known?2+nh:nh-3;
   if(ne>=0&&ne+max(c[0],c[1])<=(known?5:1)){
    V K=G;V added;
    for(U t=ss;t;t&=t-1)added.push_back(H[ct(t)]);
    for(int i=0;i<ne;i++)added.push_back(0);
    assert(added.size()<=8);
    for(U m:added){int n=K.size();K.push_back(m);for(U t=m;t;t&=t-1)K[ct(t)]|=b(n);}
    V pool;
    for(U m:initial){
     bool lit=m&f;int dt=pc(m&d);
     if(!lit&&(dt==4||!dt))continue; // all doubly blind and all W-high rows already named
     int rem=3-pc(m&w0);
     for(U z=0;z<b((int)added.size());z++){
      if(!lit&&z)continue;
      if(lit&&pc(z)>rem)continue;
      if(dt==4&& (z&(b(nh)-1)))continue;
      bool okay=true;for(int i=0;i<(int)added.size();i++)if(pc(m&added[i])>2-!!(z&b(i)))okay=false;
      if(okay)pool.push_back(m|(z<<k));
     }
    }
    nodes=0;if(go(K,pool))return true;
   }
   if(!ss)break;
  }
  return false;
 }

 bool go(V const&K,V const&inp){
 ++totalnodes;if(++nodes>nlim||inp.size()>60000)return true;int n=K.size();maxn=max(maxn,(long)n);assert(n<57);
 Real real(K);if(!real.ok)return false;
 int need[60][60]{},num[60][60]{},count[60][2][3]{};U forb[60]{},ban[2][3]{},cat[2][3]{};
 NeedH needs[2][60];map<U,int> rem[2]={quota[0],quota[1]},avail[2];
 for(int i=0;i<n;i++){if(pc(K[i])>14)return false;need[i][i]=14-pc(K[i]);
 for(int j=0;j<i;j++){int d=2-!!(K[i]&b(j))-pc(K[i]&K[j]);if(d<0)return false;need[i][j]=d;if(!d){forb[i]|=b(j);forb[j]|=b(i);}}
 for(int f=0;f<2;f++)if(!(b(i)&sup[f])){U k=K[i]&sup[f];if(--rem[f][k]<0)return false;
 int h=pc(k&pos[f]);if(h>(f?2:1))return false;cat[f][h]|=b(i);}}
 // Ordinary exterior identities and nine-collision budget. d=high neighbours on a low, g=blind neighbours on a blind.
 {int a[60]{},sum[2]{},tri[2]{},wed[2]{};
  for(int h=0;h<2;h++)for(U z=cat[1][h];z;z&=z-1){int i=ct(z),nn=pc(K[i]&cat[1][2]),bb=pc(K[i]&cat[1][0]);int v=h?max(nn,bb-1):max(bb,nn-2);a[i]=v;if(v>3)return false;sum[h]+=v;tri[h]+=v==3;wed[h]+=v*(v-1)/2;}
  if(wed[0]>6||wed[0]+wed[1]>9||tri[0]>1||tri[0]+tri[1]>2||sum[0]>10||sum[1]>48)return false;
  for(int h=0;h<2;h++)for(U z=cat[1][h];z;z&=z-1){int i=ct(z),pay=0;for(U t=K[i]&(cat[1][1]|cat[1][0]);t;t&=t-1)pay+=a[ct(t)];if(pay+3*a[i]>(h?10:14))return false;}
 }
 for(int f=0;f<2;f++)for(int i=0;i<n;i++){
 int have[3];for(int c=0;c<3;c++)have[c]=pc(K[i]&cat[f][c]);
 if(!needs[f][i].make(b(i)&sup[f]?-1:pc(K[i]&pos[f]),have,!f))return false;
 for(int c=0;c<3;c++)if(!needs[f][i].hi[c])ban[f][c]|=b(i);}
 int ix=1;map<U,int> ic[2];for(int f=0;f<2;f++)for(auto [x,d]:rem[f])if(d>0)ic[f][x]=ix++;
 MaxFlow flow(ix+1);for(auto [x,d]:rem[0])if(d>0)flow.add(0,ic[0][x],d);for(auto [x,d]:rem[1])if(d>0)flow.add(ic[1][x],ix,d);
 V out;out.reserve(inp.size());int total=0;
 for(U m:inp){
  U a=m&sup[0],d=m&sup[1];int u=min(rem[0][a],rem[1][d]);if(pc(m)>=3)u=min(u,1);if(!u||pc(m)>14)continue;
  bool ok=true;for(U s=m;s;s&=s-1)if(forb[ct(s)]&m){ok=false;break;}if(!ok)continue;
  for(int i=0;i<n;i++)if(pc(K[i]&m)>2-!!(m&b(i))){ok=false;break;}if(!ok)continue;
  for(int f=0;f<2;f++){int h=pc(pos[f]&m);if(m&ban[f][h]){ok=false;break;}
   int have[3];for(int j=0;j<3;j++)have[j]=pc(m&cat[f][j]);NeedH T;if(!T.make(h,have,!f)){ok=false;break;}}
  if(!ok||!real.add(m))continue;
  flow.add(ic[0][a],ic[1][d],u);total+=u;avail[0][a]+=u;avail[1][d]+=u;out.push_back(m);
  for(U s=m;s;s&=s-1){int i=ct(s);num[i][i]+=u;for(U t=s&(s-1);t;t&=t-1)num[ct(t)][i]+=u;for(int f=0;f<2;f++)count[i][f][pc(pos[f]&m)]+=u;}
 }
 if(total<99-n||flow.run(ix)<99-n)return false;int best=INT_MAX,typ=0,fid=0,height=0;U mask=0,exact=0;
 for(int i=0;i<n;i++)for(int j=0;j<=i;j++)if(int d=need[i][j]){int k=num[i][j];if(k<d)return false;if(k<best){best=k;typ=1;mask=b(i)|b(j);}}
 for(int f=0;f<2;f++){for(int i=0;i<n;i++)for(int h=0;h<3;h++)if(int d=needs[f][i].lo[h]){int k=count[i][f][h];
 if(k<d)return false;if(k<best){best=k;typ=2;mask=b(i);fid=f;height=h;}}
 for(auto [x,d]:rem[f])if(d){int k=avail[f][x];if(k<d)return false;if(k<best){best=k;typ=3;mask=0;fid=f;exact=x;}}}
 if(!typ||n>=26+dlim)return true;
 for(U m:out){if((m&mask)!=mask|| (typ==2&&pc(m&pos[fid])!=height)||(typ==3&&(m&sup[fid])!=exact))continue;
  V next,out2;next=K;next.push_back(m);for(U s=m;s;s&=s-1)next[ct(s)]|=b(n);out2.reserve(2*out.size());
  for(U t:out){int o=pc(t&m);if(o>2)continue;out2.push_back(t);if(o<2)out2.push_back(t|b(n));}
  if(go(next,out2))return true;
 }
 return false;}
};
int main(int ac,char**av){int a,e,ix,nh;U fp,fm,dp,dm;long total=0,t=0,rn=0;
 while(cin>>a>>e>>ix>>nh>>fp>>fm>>dp>>dm){V G(26);for(U& x:G)cin>>x;
 for(int i=0;i<nh;i++){int j;cin>>j;V H(8);for(U& x:H)cin>>x;Scan R;R.setup(G,fp,fm,dp,dm,H);
 R.nlim=ac>1?atoi(av[1]):100;R.dlim=ac>2?atoi(av[2]):9;bool live=R.white(G,H);
 rn+=R.totalnodes;if(live){cout<<a<<" "<<e<<" "<<ix<<" "<<j<<" "<<R.nodes<<" "<<R.maxn<<endl;t++;}
 if((++total%500)==0)cerr<<total<<" live "<<t<<" nodes "<<rn<<endl;}}
 cerr<<"TOTAL "<<total<<" live "<<t<<" nodes "<<rn<<endl;}

