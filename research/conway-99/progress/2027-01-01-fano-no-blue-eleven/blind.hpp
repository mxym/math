struct BlindDP{
 using U=uint64_t;int c=0,cap=0;vector<U>opts;vector<vector<U>> lists;unordered_set<U>bad;
 bool dfs(U tar,int d){
  if(!d)return !tar;U key=tar|(U(d)<<60);if(bad.count(key))return false;if(++c>cap)return true;
  int best=-1;U nz=0;vector<U> v,bv;
  for(int i=0;i<20;i++){int k=(tar>>(3*i))&7;if(k>d)return false;if(k)nz|=U(1)<<(3*i);}
  if(!nz)return binary_search(opts.begin(),opts.end(),U(0));
  for(int i=0;i<20;i++)if(nz>>(3*i)&1){
   v.clear();for(auto z:lists[i])if(!(z&~nz))v.push_back(z);
   if(v.empty()){bad.insert(key);return false;}if(best<0||v.size()<bv.size()){best=i;bv=v;if(v.size()==1)break;}
  }
  for(U op:bv)if(dfs(tar-op,d-1))return true;
  bad.insert(key);return false;
 }
 bool one(int p,const Mtx&M,const vector<Atom>&a,int lim){
  static_assert(N==11);opts.clear();lists.assign(20,{});bad.clear();cap=lim;c=0;
  U tar=0;
  for(int i=0,k=0;i<N;i++)if(i!=p){bool s=abs(M[i][p])==4;tar|=U(s?2:3)<<(3*k);tar|=U(s?5:3)<<(3*(10+k));k++;}
  for(auto x:a)if(x.w>>p&1){U z=0;for(int i=0,k=0;i<N;i++)if(i!=p){z|=U(x.mask>>i&1)<<(3*k);z|=U(x.w>>i&1)<<(3*(10+k));k++;}opts.push_back(z);}
  sort(opts.begin(),opts.end());opts.erase(unique(opts.begin(),opts.end()),opts.end());
  for(auto z:opts)for(int j=0;j<20;j++)if(z>>(3*j)&1)lists[j].push_back(z);
  return dfs(tar,15);
 }
};
