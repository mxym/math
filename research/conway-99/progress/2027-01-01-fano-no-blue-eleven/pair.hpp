bool pairlocal(){
 int ns=atoms.size();if(ns>8192)return true;
 vector<V> xm(ns),tm(ns);vector<C>x(ns),tv(ns),type(ns),caps(ns);vector<L> ds(ns);vector<int> ub(ns,99),on(ns,1);
 int deg[4][4]={{0,4,0,10},{4,0,0,10},{0,0,0,14},{1,1,3,9}};
 for(int a=0;a<ns;a++){
  auto z=atoms[a];int l1=0;
  for(int i=0;i<N;i++){
   int t=(z.pos>>i&1)?0:(z.mask>>i&1)?1:(z.w>>i&1)?2:3;
   type[a][i]=t;x[a][i]=t==0?1:t==1?-1:0;tv[a][i]=t<2?60:t==2?-28:-6;l1+=abs(tv[a][i]);
   ub[a]=min(ub[a],t<2?7:t==2?15:70);
  }
  for(int i=0;i<N;i++)for(int j=0;j<i;j++){
   int p=type[a][i],q=type[a][j];bool s=abs(M[i][j])==4;
   if(p<2&&q<2)ub[a]=min(ub[a],s?2:1);
   if((p<2&&q==2)||(q<2&&p==2))ub[a]=min(ub[a],s?1:3);
   if(p==2&&q==2)ub[a]=min(ub[a],s?5:3);
  }
  xm[a]=prod(F,x[a]);tm[a]=prod(Linv,tv[a]);
  ds[a]=3234*S-dp(tm[a],tv[a])+L(l1)*l1;assert(ds[a]>=0);
 }
 vector<vector<int>> adj(ns);
 for(int a=0;a<ns;a++)for(int b=0;b<=a;b++){
  auto&A=atoms[a];auto&B=atoms[b];if((A.pos&B.pos)||((A.pos^A.mask)&(B.pos^B.mask))||(A.w&(B.w|B.mask))||(B.w&A.mask))continue;
  unsigned z=A.mask&B.mask;if(z&&(z&(z-1))){if(__builtin_popcount(z)>2)continue;int i=__builtin_ctz(z),j=__builtin_ctz(z&(z-1));if(abs(M[i][j])!=4)continue;}
  L p=-8*S/63-dp(xm[a],x[b]);for(int l=0;l<N;l++)p-=L(A.wgt[l])*B.wgt[l];
  if(W(p)*p>W(A.d)*B.d)continue;
  L q=693*S-dp(tm[a],tv[b]);if(W(q)*q>W(ds[a])*ds[b])continue;
  adj[a].push_back(b);if(a!=b)adj[b].push_back(a);
 }
 int active=ns;bool change=true;
 while(change){change=false;for(int a=0;a<ns;a++)if(on[a]){
  int used[N][4]{};for(int b:adj[a])if(on[b])for(int j=0;j<N;j++)used[j][type[b][j]]+=ub[b];
  bool ok=true;for(int j=0;j<N&&ok;j++)for(int v=0;v<4;v++)if(used[j][v]<deg[type[a][j]][v]){ok=false;break;}
  if(!ok){change=true;on[a]=0;active--;}
 }}
 if(!active)return false;
 vector<Atom> out;for(int a=0;a<ns;a++)if(on[a])out.push_back(atoms[a]);atoms.swap(out);return true;
}
