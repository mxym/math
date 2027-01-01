struct ShoreDP{
 using U=uint64_t;
 int n,vis,lim; vector<U> opts;vector<vector<int>> cand;unordered_set<U> bad;
 bool go(U tar,int depth){
   if(!depth)return !tar;
   U key=tar|(U(depth)<<48);if(bad.count(key))return false;if(++vis>lim)return true;
   int best=-1;vector<int> ok,bestok;U nz=0;int over=0;for(int i=0;i<2*n;i++){U v=(tar>>(2*i))&3;if(v){nz|=U(1)<<(2*i);if(v>(unsigned)depth)return false;}}
   for(int i=0;i<2*n;i++)if(nz>>(2*i)&1){
    ok.clear();
    for(int l:cand[i])if(!(opts[l]&~nz))ok.push_back(l);
    if(ok.empty()){bad.insert(key);return false;}
    if(best<0||ok.size()<bestok.size()){best=i;bestok=ok;if(ok.size()==1)break;}
   }
   if(best<0)return std::binary_search(opts.begin(),opts.end(),U(0));
   for(int l:bestok)if(go(tar-opts[l],depth-1))return true;
   bad.insert(key);return false;
 }
 bool each(int p,int pl,const Mtx&M,const vector<Atom>&atoms,const int* row,int limit){
  n=N;lim=limit;vis=0;bad.clear();opts.clear();U target=0;
  for(int i=0;i<N;i++)if(i!=p){int a=abs(M[p][i])==4?2:(pl==row[i]),w=abs(M[p][i])==4?1:3*a;target|=U(a)<<(2*i);target|=U(w)<<(2*(N+i));}
  for(auto z:atoms){if(!(z.mask>>p&1)||int(z.pos>>p&1)!=(pl>0))continue;
   U t=0;for(int i=0;i<N;i++)if(i!=p){if(z.mask>>i&1)t|=U(1)<<(2*i);if(z.w>>i&1)t|=U(1)<<(2*(N+i));}
   opts.push_back(t);
  }
  sort(opts.begin(),opts.end());opts.erase(unique(opts.begin(),opts.end()),opts.end());cand.assign(2*n,{});
  for(int l=0;l<(int)opts.size();l++)for(int i=0;i<2*n;i++)if(opts[l]>>(2*i)&1)cand[i].push_back(l);
  return go(target,7);
 }
};
