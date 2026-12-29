int steps,limN;struct Ent{W w;int gr;};
bool onion(int i,int ne,array<int,35>&need,vector<Ent> const&vv,W taken,vector<W>&chosen){
 if(++steps>limN)return true;
 if(!ne){
  for(int v:need)if(v)return false;
  // each new neighbor without a named mate needs a viable unnamed mate (relaxed)
  for(W w:chosen)if(!pc(w&adj[i])){bool q=false;for(W v:chosen)if(v!=w && !(v&adj[i]) && pc(w&v)<=1){q=true;break;}if(!q)return false;}
  return true;
 }
 W nm=0;for(int j=0;j<35;j++)if(need[j])nm|=1ull<<j;
 if(!nm)return false;
 int hits[35]={};vector<int> vi;
 W lanes=0;for(int k=0;k<(int)vv.size();k++){auto e=vv[k];W w=e.w; if((taken>>e.gr&1)||(w&~nm))continue;
  bool ok=true;W orig=w|(1ull<<i);for(W v:chosen)if(pc(v&orig)>2){ok=false;break;}if(!ok)continue;
  lanes|=1ull<<e.gr;vi.push_back(k);for(W q=w;q;q&=q-1)hits[__builtin_ctzll(q)]++;
 }
 if(pc(lanes)<ne)return false;
 int j=-1,sz=100000;for(int t=0;t<35;t++)if(need[t]){
  if(hits[t]<need[t])return false;
  if(hits[t]<sz){sz=hits[t];j=t;}
 }
 for(int k:vi){auto e=vv[k];if(!(e.w>>j&1))continue;
  for(W q=e.w;q;q&=q-1)--need[__builtin_ctzll(q)];chosen.push_back(e.w|(1ull<<i));
  bool ok=onion(i,ne-1,need,vv,taken|(1ull<<e.gr),chosen); chosen.pop_back();
  for(W q=e.w;q;q&=q-1)++need[__builtin_ctzll(q)];
  if(ok)return true;
 }
 return false;
}
bool rowcover(int cap){
 map<W,int> idx;for(W w:ext){W b=w&adj[2];if(!idx.count(b)){int g=idx.size();idx[b]=g;}}
 if(idx.size()!=64)return false;
 vector<pair<int,int>> ord;for(int i=0;i<35;i++)if(pc(adj[i])<14)ord.push_back({14-pc(adj[i]),i});sort(ord.begin(),ord.end());
 for(auto [d,i]:ord){
  vector<Ent> vv;for(W w:ext)if(w>>i&1)vv.push_back({w^(1ull<<i),idx[w&adj[2]]});
  array<int,35> req={};for(int j=0;j<35;j++)if(j!=i)req[j]=R[i][j];vector<W> arr;steps=0;limN=cap;
  if(!onion(i,d,req,vv,0,arr))return false;
 }
 return true;
}
