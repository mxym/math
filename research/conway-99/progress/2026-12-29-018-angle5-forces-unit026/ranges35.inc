using Co=vector<short>;
struct CPt{Co a;double w=0;};
bool prove35(int rounds,bool emit,long serial){
 map<W,int> ix;vector<vector<CPt>> grp;
 for(auto m:ext){W e=m&adj[2];if(!ix.count(e)){int z=grp.size();grp.emplace_back();ix[e]=z;}
  Co c; for(W w=m;w;w&=w-1){int i=__builtin_ctzll(w);for(W q=w;q;q&=q-1)c.push_back(35*i+__builtin_ctzll(q));}
  grp[ix[e]].push_back({move(c),0});
 }
 assert(grp.size()==64);double v[1225]={};int rhs[1225]={},qt[1225]={};
 for(int i=0;i<35;i++)for(int j=i;j<35;j++){
 int k=35*i+j;rhs[k]=i==j?14-pc(adj[i]):R[i][j];
 v[k]=-rhs[k];}
 for(auto &gg:grp){for(auto&p:gg){p.w=1./gg.size();for(int a:p.a)v[a]+=p.w;}}
 auto cut=[&](int mul){
  long long lhs=0;for(int k=0;k<1225;k++){qt[k]=llround(mul*v[k]);lhs-=(long long)qt[k]*rhs[k];}
  for(auto&gg:grp){int mm=INT_MAX;for(auto &p:gg){int aa=0;for(int k:p.a)aa+=qt[k];mm=min(mm,aa);}lhs+=mm;}
  if(lhs>0&&emit){cerr<<"CERT "<<serial<<" "<<lhs;for(int k=0;k<1225;k++)if(qt[k])cerr<<" "<<k<<":"<<qt[k];cerr<<"\n";}
  return lhs>0;
 };
 bool done=false;
 for(int it=0;it<rounds;it++){
  double gap=0;
  for(int nn=0;nn<64;nn++){int j=(nn*19+it*31)%64;auto&gg=grp[j];
   int im=-1,ip=-1;double mn=1e20,mx=-1e20;
   for(int k=0;k<(int)gg.size();k++){auto&p=gg[k];double z=0;for(short a:p.a)z+=v[a];
   if(z<mn){mn=z;im=k;}if(p.w>1e-11&&z>mx){mx=z;ip=k;}}
   if(ip==im||mx-mn<1e-10)continue;
   auto&u=gg[ip];auto&b=gg[im]; // step along a single difference
   int lc=0; auto i0=u.a.begin(),i1=b.a.begin();while(i0!=u.a.end()&&i1!=b.a.end()){if(*i0==*i1){++i0;++i1;++lc;}else if(*i0<*i1)++i0;else ++i1;}
   auto d=min(u.w,(mx-mn)/(u.a.size()+b.a.size()-2*lc));u.w-=d;b.w+=d;
   for(int z:u.a)v[z]-=d;for(int z:b.a)v[z]+=d;
  }
  if(it<10||it==rounds-1||it%10==9){if(cut(10000))return true;}
 }
 return false;
}
