// A necessary 7-site independent shore even after demanding each pair be compatible with both projected Grams.
struct CliqDP{
 using U=uint64_t;
 struct Item{int v,ub;U bits;};vector<Item>bank;vector<vector<char>> ok;int visits,lim;
 bool dfs(vector<int> &ids,U tar,int d){
  if(!d)return !tar;if(++visits>lim)return true;
  U avail=0;int need[22]{},supply[22]{},tot=0,best=-1;for(int i=0;i<22;i++)if((need[i]=(tar>>(2*i))&3)){avail|=U(1)<<(2*i);if(need[i]>d)return false;}
  vector<int> goods;for(int v:ids){auto&x=bank[v];if(!x.ub||(x.bits&~avail))continue;tot+=x.ub;goods.push_back(v);for(U z=x.bits;z;z&=z-1)supply[__builtin_ctzll(z)/2]+=x.ub;}
  if(tot<d)return false;for(int i=0;i<22;i++)if(need[i]){
   if(supply[i]<need[i])return false;if(best<0||supply[i]-need[i]<supply[best]-need[best])best=i;
  }
  // If no target left choose a zero pattern and continue, still checking nonadjacency.
  for(int v:goods)if(best<0||((bank[v].bits>>(2*best))&1)){
   auto &iv=bank[v];iv.ub--;vector<int> nxt;for(int u:goods)if(ok[v][u]&&bank[u].ub)nxt.push_back(u);
   bool b=dfs(nxt,tar-iv.bits,d-1);iv.ub++;if(b)return true;
  }
  return false;
 }
 bool one(int i,int sign,vector<V>&xm,vector<V>&tm,vector<C>&x,vector<C>&tv,vector<L>&ds){
  U target=0;bank.clear();for(int k=0;k<N;k++)if(k!=i){auto&z=Zs[fixedids[i]];
   int a=abs(M[i][k])==4?2:(sign==z.r[k]),w=abs(M[i][k])==4?1:3*a;target|=U(a)<<(2*k);target|=U(w)<<(2*(N+k));
  }
  for(int r=0;r<(int)atoms.size();r++){
   auto a=atoms[r];if(!(a.mask>>i&1)||bool(a.pos>>i&1)!=(sign==1))continue;int ub=7;U bits=0;
   for(int j=0;j<N;j++)if(j!=i){if(a.mask>>j&1){bits|=U(1)<<(2*j);ub=min(ub,abs(M[j][i])==4?2:1);}if(a.w>>j&1){bits|=U(1)<<(2*(N+j));ub=min(ub,abs(M[j][i])==4?1:3);}}
   bank.push_back({r,ub,bits});
  }
  int m=bank.size();if(!m)return false;if(m>1500)return true;
  ok.assign(m,vector<char>(m));for(int j=0;j<m;j++)for(int k=0;k<=j;k++){
   int a=bank[j].v,b=bank[k].v;auto&A=atoms[a];auto&B=atoms[b];
   int z=A.mask&B.mask,sz=__builtin_popcount((unsigned)z);
   if(sz>2)continue;if(sz==2){int i=__builtin_ctz((unsigned)z),j=__builtin_ctz((unsigned)(z&(z-1)));if(abs(M[i][j])!=4)continue;}
   L u=S/63-dp(xm[a],x[b]);for(int l=0;l<N;l++)u-=L(A.wgt[l])*B.wgt[l];
   if(W(u)*u>W(A.d)*B.d)continue;
   L v=-154*S-dp(tm[a],tv[b]);if(W(v)*v>W(ds[a])*ds[b])continue;ok[j][k]=ok[k][j]=1;
  }
  vector<int>ids;for(int j=0;j<m;j++)ids.push_back(j);visits=0;return dfs(ids,target,7);
 }
 bool all(int budget){
  lim=budget;int ns=atoms.size();vector<V>xm(ns),tm(ns);vector<C>x(ns),tv(ns);vector<L>ds(ns);
  for(int i=0;i<ns;i++){
   auto z=atoms[i];int l1=0;for(int j=0;j<N;j++){
    x[i][j]=(z.pos>>j&1)?1:(z.mask>>j&1)?-1:0;tv[i][j]=(z.mask>>j&1)?60:(z.w>>j&1)?-28:-6;l1+=abs(tv[i][j]);}
   xm[i]=prod(F,x[i]);tm[i]=prod(Linv,tv[i]);ds[i]=3234*S-dp(tm[i],tv[i])+L(l1)*l1;
  }
  for(int i=0;i<N;i++)for(int s:{-1,1})if(!one(i,s,xm,tm,x,tv,ds))return false;return true;
 }
};
