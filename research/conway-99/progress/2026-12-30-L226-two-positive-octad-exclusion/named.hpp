bool part2(int use){
 ++px_calls;int n=28,k=0;LL gg[40]{},e=Eu,ip=EP0,ii=Is,nn[4]{},pp0[4]{},bm=0,kb=0,unk=0;
 for(int h=0;h<4;h++){nn[h]=neg[h];pp0[h]=pos[h];}for(int i=0;i<28;i++)gg[i]=g[i];
 for(int h=0;h<ecur.size();h++)if(use>>h&1){int x=n++;k++;e|=b64(x);if(ecur[h].w)ip|=b64(x);for(int j=0;j<4;j++)if(ecur[h].m>>j&1)nn[j]|=b64(x);
  gg[x]=selected[h];for(LL z=gg[x];z;)gg[po64(z)]|=b64(x);}
 assert(pp64(ip)==2);int w[40]{},nf[40]{},dp[40]{};
 for(int i=0;i<n;i++){LL bit=b64(i);int ne=pp64(gg[i]&e);nf[i]=-1;dp[i]=pp64(gg[i]&ip);
  w[i]=bit&e?(bit&ip?1:-1):bit&ii?-2:0;
  if(ne>2)throw 1;if(bit&e||bit&leaves)nf[i]=0;else if(bit&ii)nf[i]=dp[i];else if(i>=24&&i<28)nf[i]=norm(fcur.h[i==24?0:i==25?2:i==26?1:3])/2;else if(ne)nf[i]=1;
  if(nf[i]>1||nf[i]>=0&&2*nf[i]<ne)throw 1;
  if(nf[i]<0)unk|=bit;else if(nf[i])bm|=bit;else kb|=bit;
 }
 using tag=array<int,2>;map<tag,int>specs;for(int h:{1,3}){
  int es=fcur.h[h],npos=0,no=norm(es);int counts[4];for(int j=0;j<4;j++)counts[j]=h==j?4:(h-j)%2?5:0;
  for(int j=0;j<no;j++){int m=es>>(4*j)&15;npos+=!m;for(int l=0;l<4;l++)counts[l]-=m>>l&1;}
  int mi=15^(1<<((h+2)%4)),ni=2+npos-no/2;specs[{h,mi}]=ni;for(int j=0;j<4;j++)if(h!=(j+2)%4)specs[{h,1<<j}]=counts[j]-ni;}
 int ys[4]={5,5,5,5},nfi=0;for(int j=0;j<6;j++){int m=0;for(int h:pa[j]){m|=1<<h;ys[h]-=fcur.far[j];}specs[{-1,m}]=fcur.far[j];nfi+=fcur.far[j];}
 specs[{-1,0}]=51-nfi-ys[0]-ys[1]-ys[2]-ys[3];
 for(int h=0;h<ecur.size();h++)if(!(use>>h&1)){assert(!ecur[h].w);specs[{ecur[h].c==2?-1:1+2*ecur[h].c,ecur[h].m}]++;}
 Exact X;vector<int>lr[2];map<tag,int>T;for(auto [a,s]:specs)if(s)T[a]=X.mk(s);
 int cD[40],cI[40],cB[40],cM[40],nr[40][4]{},pr[40][40]{};
 for(int i=0;i<n;i++){
  cD[i]=X.mk(14-pp64(gg[i]));cI[i]=X.mk(4+2*w[i]+dp[i]-(nf[i]>0)-pp64(gg[i]&ii));
  cB[i]=X.mk((e&b64(i)?14:8)-(nf[i]>0)-pp64(gg[i]&bm));
  cM[i]=X.mk((nf[i]<0?2:2*nf[i])-pp64(gg[i]&e)); // all P named; only remaining M need counting
  for(int h=0;h<4;h++)nr[i][h]=X.mk(4+4*(int(!!(pp0[h]&b64(i)))-int(!!(nn[h]&b64(i))))+pp64(gg[i]&pp0[h])-pp64(gg[i]&nn[h]));
  for(int j=0;j<i;j++)pr[i][j]=pr[j][i]=X.mk(2-int(gg[i]>>j&1)-pp64(gg[i]&gg[j]));}
 for(LL z=unk;z;){int i=po64(z);int a=X.mk(1),b=X.mk(1),eq=X.mk(1);for(int d=0;d<2;d++){lr[d].push_back(a);lr[d].push_back(b);}
  vector<int>y{a,eq,cI[i],cB[i]};for(LL m=gg[i];m;)y.push_back(cB[po64(m)]);X.add(y);
  X.add({a,cM[i]});X.add({b});X.add({b,cM[i],eq});}
 vector<LL> pairs[2];
 for(int d=0;d<2;d++)for(LL z=gg[24+d];z;){int i=po64(z);for(LL v=z;v;){int j=po64(v);if((gg[i]&b64(j))||X.d[pr[i][j]]!=1)continue;pairs[d].push_back(b64(i)|b64(j));lr[d].push_back(pr[i][j]);}}
 for(LL l:pairs[0])for(LL r:pairs[1]){if((l^r)&(3ull<<26))continue;LL near=l|r;int cap=near&b64(26)?1:near&b64(27)?3:-1;
 for(int s=0;s<(1<<k);s++){LL v=near|((LL)s<<28);int np=pp64(v&ip),no=pp64(v&e);if(no>2)continue;
  bool ok=1;vector<int>pre;for(int i=0;i<n;i++)if(pp64(v&gg[i])+int(!!(v&b64(i)))>2)ok=0;
  for(LL z=v;z;){int i=po64(z);if(!X.d[cD[i]])ok=0;pre.push_back(cD[i]);for(LL y=z;y;){int j=po64(y);if(!X.d[pr[i][j]])ok=0;pre.push_back(pr[i][j]);}}
  if(!ok)continue;
  for(auto [cm,ro]:T){auto[c,m]=cm;if(cap!=c)continue;int b=c<0?-pc(m):1-pc(m);
   if(b==-1&&no||b==-2&&(np>1||v&ii))continue;
   auto base=pre;base.push_back(ro);ok=1;
   for(LL z=v;z;){int i=po64(z);if(b==-2)base.push_back(cI[i]);if(b==-1)base.push_back(cM[i]);}
   for(int h=0;h<4;h++){int deg=4*(1-int(m>>h&1))+pp64(v&pp0[h]);if(pp64(v&nn[h])>deg||pp64(v&~nn[h])>14-deg)ok=0;
    if(m>>h&1)for(LL z=v;z;)base.push_back(nr[po64(z)][h]);}
   if(!ok)continue;
   for(int bright=0;bright<2;bright++){if(b==-1&&bright||b==-2&&np!=bright||no>2*bright)continue;
    int di=4+2*b+np-bright,db=b==-1?14:8-bright;if(pp64(v&ii)>di||pp64(v&~ii)>14-di||pp64(v&bm)>db||pp64(v&kb)>14-db)continue;
    auto rows=base;if(bright)for(LL z=v;z;)rows.push_back(cB[po64(z)]);bool fair=1;for(int i:rows)if(!X.d[i])fair=0;
    if(fair)X.add(rows);}
  }
 }}
 px_cols+=X.col.size();if(!possible(X,lr,0,0))return false;++px_live;return true;
}

