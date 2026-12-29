using U=__uint128_t;using D=array<U,64>;struct Eq{array<U,64> em{};int rhs=0;};vector<Eq> eqv;
int nleaf=0,found=0;
int nbits(U x){return pc(W(x))+pc(W(x>>64));}
bool search(D live,int depth){
 if(++nleaf>1000)return true;
 for(;;){
   bool ch=0;
   for(auto&r:eqv){
     int lo=0,hi=0;
     for(int j=0;j<64;j++){U t=live[j]&r.em[j];hi+=(bool)t;lo+=t==live[j];}
     if(r.rhs<lo||r.rhs>hi)return false;
     if(r.rhs==lo||r.rhs==hi){bool take=r.rhs==hi;
      for(int j=0;j<64;j++){U t=live[j]&r.em[j];if(t&&t!=live[j]){live[j]=take?t:live[j]^t;ch=1;}}
     }
   }
   if(!ch)break;
 }
 if(!depth)return true;
 int ne=130,ix=-1;for(int j=0;j<64;j++){int sz=nbits(live[j]);if(sz>1&&sz<ne){ne=sz;ix=j;}}
 if(ix<0)return true;
 U R=live[ix];for(U q=R;q;q&=q-1){live[ix]=q&-q;if(search(live,depth-1))return true;}
 return false;
}
bool gac(int depth){map<W,int> idx;vector<vector<W>> gb;for(W w:ext){
 W k=w&adj[2];assert(pc(k)==2);if(!idx.count(k)){idx[k]=gb.size();gb.emplace_back();}
 gb[idx[k]].push_back(w);}
 if(gb.size()!=64)return false;
 D live;eqv.clear();vector<Eq> es(35*35);
 for(int g=0;g<64;g++){
 auto&c=gb[g];if(c.size()>128)return true;
 live[g]=c.size()==128?~U(0):(U(1)<<c.size())-1;
 for(int k=0;k<(int)c.size();k++){U v=U(1)<<k;
 for(W w=c[k];w;w&=w-1){int i=__builtin_ctzll(w);
 for(W p=w;p;p&=p-1){int j=__builtin_ctzll(p);es[35*i+j].em[g]|=v;}}}
 }
 for(int i=0;i<35;i++)for(int j=i;j<35;j++){
 Eq&sp=es[i*35+j];sp.rhs=i==j?14-pc(adj[i]):R[i][j];
 if(sp.rhs>0)eqv.push_back(sp);}
 nleaf=0;return search(live,depth);}
