bool completeH(int n,U*G,U*K,U*S,int nf,int*Z){
 U all=bit(n)-1,m[4]{},darkD[4]{},d_low=0,d_blind=0;for(int i=24;i<n;i++)(G[i]&65535?d_low:d_blind)|=bit(i);
 for(int f=0;f<nf;f++){m[f]=S[2*f]|S[2*f+1];for(int i=0;i<16;i++)if(!(m[f]>>i&1)&&!(G[i]&m[f]))darkD[f]|=bit(i);}
 vector<U> cand[8];for(int h=0;h<8;h++){
  int i=16+h;vector<U> v{G[i]};U know=K[i];
  for(int f=0;f<nf;f++){if((know&m[f])==m[f])continue;vector<U>w;
   for(U a:v){auto emit=[&](U r){if(!((r^a)&m[f]&know))w.push_back(r|a);};
    emit(0);for(U p=S[2*f];p;p&=p-1)for(U z=S[2*f+1];z;z&=z-1)emit((p&-p)|(z&-z));}
   v.swap(w);know|=m[f];if(v.empty())return false;
  }
  for(U u:v){if(pc(u)>14||pc(u&d_low)>6||pc(u&d_blind)>4)continue;bool ok=true;
   for(int j=0;j<nf;j++)if(!(m[j]>>i&1)&&!(u&m[j])&&(u&darkD[j]))ok=false;
   for(int j=0;j<n&&ok;j++)if(j!=i&&pc(u&G[j])>2-int(u>>j&1))ok=false;
   if(ok)cand[h].push_back(u);}
  auto &cc=cand[h];sort(cc.begin(),cc.end());cc.erase(unique(cc.begin(),cc.end()),cc.end());if(cc.empty())return false;
 }
 bool change;do{change=false;for(int h=0;h<8;h++)for(int j=int(cand[h].size())-1;j>=0;j--){bool ok=true;
  for(int a=0;a<8&&ok;a++)if(a!=h&&none_of(cand[a].begin(),cand[a].end(),[&](U v){return pc(v&cand[h][j])<=2;}))ok=false;
  if(!ok){cand[h][j]=cand[h].back();cand[h].pop_back();change=true;if(cand[h].empty())return false;}}}while(change);
 int ord[8]{0,1,2,3,4,5,6,7};sort(ord,ord+8,[&](int i,int j){return pair<size_t,int>{cand[i].size(),i}<pair<size_t,int>{cand[j].size(),j};});
 int nodes=0;U vals[8]{};auto dfs=[&](auto&&self,int k)->bool{
  if(++nodes>3000)return true;
  if(k==8){U g[64]{},v[64]{};copy(G,G+n,g);copy(K,K+n,v);
   for(int h=0;h<8;h++){int i=16+h;g[i]=vals[h];v[i]=all;for(int j=0;j<n;j++){v[j]|=bit(i);if(vals[h]>>j&1)g[j]|=bit(i);}}
   return possible(n,g,v,S,nf,Z);}
  int i=ord[k];for(U t:cand[i]){bool ok=true;for(int a=0;a<k;a++)if(pc(t&vals[ord[a]])>2)ok=false;if(!ok)continue;
   vals[i]=t;if(self(self,k+1))return true;}return false;
 };return dfs(dfs,0);
}

