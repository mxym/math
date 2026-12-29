// Necessary simultaneous row consistency. A resource cap never returns an empty set;
// it marks an unknown domain which may only be tested using mandatory/possible edges.
struct Poss {
 Force&F;int y;vector<Rule> rules;vector<B> pool;int calls=0,quota,limit;bool complete=true;B fixed;
 Poss(Force&f,int yy,const B p[4],const B n[4],const B o[4][2],int cap,int lim):F(f),y(yy),quota(cap),limit(lim){
  fixed=f.yes[y];Rowtest x(f,y,p,n,o);rules=move(x.rules);dfs(f.may[y]&~fixed,0);
  if(!complete)pool.clear(); // no negative conclusions based on a partial list
 }
 void dfs(B free,B sel) {
  if(!complete)return;if(++calls>quota){complete=false;return;}
  B orig,d;
  do{orig=free;d=0;int best=9999;for(auto&c:rules){B p=c.p&free,n=c.n&free;int v=c.val-pc(c.p&sel)+pc(c.n&sel);int lo=-pc(n),hi=pc(p);
   if(v<lo||v>hi)return;if(v==lo||v==hi){sel|=v==lo?n:p;free&=~(p|n);}else{int t=hi-lo+8*min(v-lo,hi-v);if(t<best){best=t;d=p|n;}}}
  }while(orig!=free);
  if(!free){B w=sel|fixed;assert(pc(w)==14);for(int h=0;h<99;h++)if(h!=y){int t=2-int(bool(w&one(h)));if(pc(w&F.yes[h])>t||pc(w&F.may[h])<t)return;}
   if(pool.size()>=limit){complete=false;return;}pool.push_back(w);return;}
  if(!d)d=free;B v=d&(-d);assert(free&v);dfs(free^v,sel);dfs(free^v,sel|v);
 }
};
struct DomainStats {int nsets=0,open=0,stated=0,cycles=0;long long nodes=0;};
bool rowDomains(Force& f,const B p[4],const B ns[4],const B ys[4][2],DomainStats& st,int cap,int lim,int rounds){
 const B all=(one(99)-1);
 for(int loop=0;loop<rounds;loop++){
  int old=f.changed;vector<pair<int,int>> order;vector<B>pool[99];bool complete[99]{};
  for(int y=0;y<99;y++)order.emplace_back(pc(f.may[y]^f.yes[y]),y);sort(order.begin(),order.end());st.cycles++;
  auto constrain=[&](int y,const vector<B>& d){
   if(d.empty())return false;B lo=all,hi=0;for(B v:d)lo&=v,hi|=v;
   for(B z=lo&~f.yes[y];z;z&=z-1){f.set(y,bidx(z),true);st.stated++;}
   for(B z=f.may[y]&~hi;z;z&=z-1){f.set(y,bidx(z),false);st.stated++;}
   return f.ok;
  };
  for(auto [cnt,y]:order){
   if(f.yes[y]==f.may[y]){complete[y]=true;pool[y].push_back(f.yes[y]);continue;}
   Poss sol(f,y,p,ns,ys,cap,lim);st.nodes+=sol.calls;if(!sol.complete){st.open++;continue;}
   st.nsets++;complete[y]=true;pool[y]=move(sol.pool);if(!constrain(y,pool[y]))return false;
  }
  // Static size order is only an acceleration; each prune uses all retained rows.
  sort(order.begin(),order.end(),[&](auto x,auto z){return pool[x.second].size()<pool[z.second].size();});
  for(int it=0;it<3;it++){bool any=false;
   for(auto [cnt,y]:order)if(complete[y]&&pool[y].size()>0){auto& d=pool[y];
    size_t top=0;for(B w:d){if((f.yes[y]&~w)||(w&~f.may[y]))continue;bool ok=true;
     for(auto [e,j]:order)if(j!=y&&complete[j]){bool seen=false;int a=!!(w&one(j)),target=2-a;
      for(B u:pool[j])if(bool(u&one(y))==a&&pc(w&u)==target){seen=true;break;}
      if(!seen){ok=false;break;}}
     if(ok)d[top++]=w;
    }
    if(top<d.size()){any=true;d.resize(top);if(!constrain(y,d))return false;}
   }if(!any)break;
  }
  if(f.changed==old)break;
 }
 return true;
}
