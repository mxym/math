struct RealPrice{
 using U=unsigned long long; static const int K=780;struct Col{vector<short> z; double w=0;int g;};
 array<int,K>b{};vector<Col> cols;array<vector<int>,60>group;bool correct=true;
 template<typename A,typename V>RealPrice(A&a,V&v,bool right=false){
  for(int i=0;i<39;i++)for(int j=0;j<=i;j++)b[i*(i+1)/2+j]=(i==j?14-pop(a[i]):2-int(a[i]>>j&1)-pop(a[i]&a[j]));
  map<int,int>L;
  for(U mask:v){U v1=(mask>>(right?15:3))&4095;if(!L.count(v1)){int z=L.size();L[v1]=z;}int g=L[v1];assert(g<60);Col c;c.g=g;
   for(U x=mask;x;x&=x-1){int i=ct(x);for(U y=mask&((1ULL<<(i+1))-1);y;y&=y-1)c.z.push_back(i*(i+1)/2+ct(y));}group[g].push_back(cols.size());cols.push_back(c);}
  if(L.size()!=60)correct=false;
 }
 bool solve(int its,long long&gap, int&loops,vector<int>*out=nullptr){if(!correct){gap=1;return true;}
  array<double,K> err{};for(int k=0;k<K;k++)err[k]=b[k];auto dot=[&](int i){double z=0;for(int j:cols[i].z)z+=err[j];return z;};
  for(auto&g:group){assert(g.size());double v=1./g.size();for(int i:g){cols[i].w=v;for(int j:cols[i].z)err[j]-=v;}}
  array<int,K>fl{};int stamp=0;array<long long,K>price{};
  auto cut=[&](){long long best=0;for(int i=0;i<K;i++){price[i]=llrint(65536*err[i]);best+=b[i]*price[i];}for(auto&g:group){long long hi=LLONG_MIN;for(int i:g){long long z=0;for(short j:cols[i].z)z+=price[j];hi=max(hi,z);}best-=hi;}if(best<=0)return false;gap=best;if(out){out->clear();for(auto p:price){assert(llabs(p)<INT_MAX);out->push_back(p);}}return true;};
  for(loops=0;loops<its;loops++){for(int j=0;j<60;j++){int u=loops%2?59-j:j;int ip=-1,im=-1;double best=-1e99,worst=1e99;for(int i:group[u]){double f=dot(i);if(f>best)ip=i,best=f;if(cols[i].w>1e-14&&f<worst)im=i,worst=f;}assert(ip>=0&&im>=0);if(best<=worst+1e-15)continue;
   ++stamp;for(int k:cols[ip].z)fl[k]=stamp;int n=cols[ip].z.size()+cols[im].z.size();for(int k:cols[im].z)n-=2*(fl[k]==stamp);assert(n>0);double d=min(cols[im].w,(best-worst)/n);cols[im].w-=d;cols[ip].w+=d;for(int k:cols[im].z)err[k]+=d;for(int k:cols[ip].z)err[k]-=d;
  }if(loops<12||!(loops%6))if(cut())return true;}
  return cut();
 }
};
