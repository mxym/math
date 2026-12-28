#define main oldmain
#include "strong.cpp"
#undef main
using U=uint64_t;using I3=array<int,3>;int bit(U m){return __builtin_popcountll(m);}
struct Opt{int t;U m;I3 d;};
struct Node{
 int K,sz[3],nr,qid[64][64],beD,beS,beZ,beF,beH;I3 d[60];U a[60];short y[60][2];vector<Opt> opts;vector<vector<term>> cols;vector<int>b,hi,lo;
 Node(Full& f):K(24){
  for(int j=0;j<24;j++){a[j]=f.a[j];for(int k=0;k<2;k++)y[j][k]=f.yy[j][k];for(int k=0;k<3;k++)d[j][k]=f.deg[j][24+k];}
  for(int k=0;k<3;k++)sz[k]=f.sz[24+k];
  for(auto [t,m]:f.tags){int ds[27];bool ok=f.row(t,m,ds);assert(ok);opts.push_back({t-24,m,{ds[24],ds[25],ds[26]}});}
 }
 Node(Node& prev,int j):K(prev.K+1){
  int n=K-1;Opt u=prev.opts[j];assert(K<60);copy(prev.sz,prev.sz+3,sz);sz[u.t]--;
  for(int i=0;i<n;i++){int e=u.m>>i&1;a[i]=prev.a[i]|(U(e)<<n);d[i]=prev.d[i];d[i][u.t]-=e;copy(prev.y[i],prev.y[i]+2,y[i]);}
  a[n]=u.m;d[n]=u.d;y[n][0]=y[n][1]=u.t==0?-1:0;
  for(int k=0;k<(int)prev.opts.size();k++)if(prev.hi[k]-(j==k)>0){
   Opt v=prev.opts[k];int common=bit(v.m&u.m);
   for(int e=0;e<=1;e++){
    if(common>2-e||v.d[u.t]<e||u.d[v.t]<e)continue;
    if(e&&v.t==0&&u.t==0&&(v.m&u.m&1023))continue;
    if(e){bool ok=true;for(U w=v.m;w;w&=w-1){int i=__builtin_ctzll(w);if(bit(prev.a[i]&u.m)>=2-int(u.m>>i&1))ok=false;}if(!ok)continue;}
    Opt w=v;w.m|=U(e)<<n;w.d[u.t]-=e;
    bool ok=true;for(int t=0;t<3;t++)if(w.d[t]>sz[t]-(t==w.t))ok=false;
    if(ok)opts.push_back(w);
   }
  }
 }
 bool make(){
  int T=K+3;nr=0;b.clear();cols.clear();
  for(int i=0;i<T;i++)for(int j=i;j<T;j++)if(i!=j||i>=K){
   qid[i][j]=nr++;int si=i<K?1:sz[i-K],sj=j<K?1:sz[j-K];b.push_back(2*si*(sj-(i==j)));
  }
  beD=nr;for(int i=0;i<K;i++)for(int t=0;t<3;t++){b.push_back(d[i][t]);nr++;}
  beS=nr;for(int t=0;t<3;t++){b.push_back(sz[t]);nr++;}
  beZ=nr;b.push_back(2);b.push_back(2);nr+=2;beF=nr++;b.push_back(18);beH=nr;b.resize(nr+3);nr+=3;
  auto moment=[&](U m,I3 ds,int t,auto &put){
   int dd[64],keys[64],l=0;for(U w=m;w;w&=w-1){int i=__builtin_ctzll(w);keys[l++]=i;dd[i]=1;}
   for(int j=0;j<3;j++)if(ds[j]){keys[l++]=K+j;dd[K+j]=ds[j];}
   for(int r=0;r<l;r++){int i=keys[r];for(int s=r;s<l;s++){int j=keys[s];if(i!=j||i>=K)put(qid[i][j],dd[i]*(dd[j]-(i==j)));}}
   for(int j=0;j<l;j++){int i=keys[j];if(i>t||i==t&&t>=K)put(qid[t][i],dd[i]);}
  };
  for(int i=0;i<K;i++){
   for(int j=0;j<3;j++)if(d[i][j]<0||d[i][j]>sz[j])return false;
   auto put=[&](int k,int x){b[k]-=x;};moment(a[i],d[i],i,put);
   for(int k=0;k<2;k++){int z=bit(a[i]&(k?911:127));b[beZ+k]-=(y[i][k]==0&&z==2)||(y[i][k]==-1&&z==4);}
   if(y[i][0]==y[i][1]){int h=bit(a[i]&896)+bit(a[i]&258048);b[beF]-=h*(h-1)/2;}
  }
  for(int i=0;i<beH;i++)if(b[i]<0)return false;
  vector<Opt> good;int work[2200]={};vector<int> use;use.reserve(180);
  for(auto &v:opts){int t=K+v.t;bool ok=true;
   for(U w=v.m;w;w&=w-1){int k=__builtin_ctzll(w);if(!d[k][v.t]||bit(a[k]&v.m)>1){ok=false;break;}}
   if(!ok)continue;
   for(int i=0;i<K;i++)if(!(v.m>>i&1)&&bit(a[i]&v.m)>2){ok=false;break;}
   if(!ok)continue;
   auto put=[&](int i,int x){if(x){if(!work[i])use.push_back(i);work[i]+=x;}};
   moment(v.m,v.d,t,put);
   for(U w=v.m;w;w&=w-1)put(beD+3*__builtin_ctzll(w)+v.t,1);
   put(beS+v.t,1);for(int k=0;k<2;k++){int z=bit(v.m&(k?911:127));put(beZ+k,(v.t==0&&z==4)||(v.t!=0&&z==2));}
   int h=bit(v.m&896)+bit(v.m&258048);put(beF,h*(h-1)/2);
   for(int r:use)if(work[r]>b[r])ok=false;
   if(ok){
    vector<term> cl;for(int r:use)cl.push_back({short(r),short(work[r])});
    int ri=beH;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){int x=(v.t==i?v.d[j]:0)-(v.t==j?v.d[i]:0);if(x)cl.push_back({short(ri),short(x)});ri++;}
    good.push_back(v);cols.push_back(move(cl));
   }
   for(int r:use)work[r]=0;use.clear();
  }
  opts.swap(good);return true;
 }
 bool close(vector<int>&branch){
  if(!make())return true;
  int n=opts.size();hi.assign(n,0);lo.assign(n,0);
  vector<vector<pair<int,int>>>ri(nr);
  for(int i=0;i<n;i++){auto v=opts[i];hi[i]=bit(v.m)>=3?1:sz[v.t];for(auto [r,c]:cols[i]){ri[r].push_back({i,c});if(r<beH)hi[i]=min(hi[i],b[r]/c);}}
  bool more=true;
  while(more){more=false;
   for(int r=0;r<nr;r++){int lb=0,ub=0;for(auto [i,c]:ri[r]){if(c>0){lb+=lo[i]*c;ub+=hi[i]*c;}else{lb+=hi[i]*c;ub+=lo[i]*c;}}
    if(b[r]<lb||b[r]>ub)return true;
    for(auto [i,c]:ri[r])if(lo[i]<hi[i]){
     int a=lo[i],h=hi[i],ll,hh;
     if(c>0){ll=max(a,h-(ub-b[r])/c);hh=min(h,a+(b[r]-lb)/c);}
     else{ll=max(a,h-(b[r]-lb)/(-c));hh=min(h,a+(ub-b[r])/(-c));}
     if(ll>hh)return true;if(ll>a||hh<h){lo[i]=ll;hi[i]=hh;more=true;}
    }
   }
   if(!more){
    for(int i=0;i<n;i++)if(hi[i]){auto u=opts[i];U ban=0,req2=0,req1=0;
     for(int j=0;j<K;j++){int g=2-int(u.m>>j&1)-bit(u.m&a[j]);if(!g)ban|=U(1)<<j;else if(g==2)req2|=U(1)<<j;req1|=U(g>0)<<j;}
     U got1=0,got2=0;int ss[3]={};
     for(int h=0;h<n;h++)if(hi[h]-(h==i)>0){
      auto v=opts[h];if(!u.d[v.t]||!v.d[u.t]||(v.m&ban))continue;
      U sel=u.m&v.m;if(sel&&(sel&(sel-1)))continue;
      if(u.t==0&&v.t==0&&(sel&1023))continue;
      for(U w=u.m;w;w&=w-1){int j=__builtin_ctzll(w);if(bit(v.m&a[j])>=2-int(v.m>>j&1))goto skip;}
      got2|=got1&v.m;got1|=v.m;if(hi[h]-(h==i)>1)got2|=v.m;ss[v.t]+=hi[h]-(h==i);
      skip:;
     }
     if((got2&req2)!=req2||(got1&req1)!=req1||ss[0]<u.d[0]||ss[1]<u.d[1]||ss[2]<u.d[2]){
      if(lo[i])return true;hi[i]=0;more=true;
     }
    }
   }
  }
  for(int i=0;i<n;i++)if(lo[i]){branch={i};return false;}
  int best=INT_MAX;
  for(int r=0;r<beH;r++)if(b[r]>0){
   int cnt=0;for(auto [i,c]:ri[r])if(hi[i])cnt++;
   if(cnt<best){best=cnt;branch.clear();for(auto [i,c]:ri[r])if(hi[i])branch.push_back(i);}
  }
  assert(best>0&&best<INT_MAX);return false;
 }
};

