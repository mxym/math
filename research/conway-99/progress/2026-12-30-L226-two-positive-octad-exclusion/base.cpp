#include "common.hpp"
long bx_calls=0,bx_live=0,bx_cols=0;
bool base2(int use){
 ++bx_calls;int n=28,k=0;LL gg[40]{},e=Eu,ip=EP0,ii=Is,nn[4]{},pp0[4]{},bm=0,kb=0,unk=0;
 for(int h=0;h<4;h++){nn[h]=neg[h];pp0[h]=pos[h];}for(int i=0;i<28;i++)gg[i]=g[i];
 for(int h=0;h<ecur.size();h++)if(use>>h&1){int x=n++;k++;e|=b64(x);if(ecur[h].w)ip|=b64(x);for(int j=0;j<4;j++)if(ecur[h].m>>j&1)nn[j]|=b64(x);
  gg[x]=selected[h];for(LL z=gg[x];z;)gg[po64(z)]|=b64(x);}
 int w[40]{},dp[40]{};using Sx=array<int,3>;vector<Sx> state[40];LL bb=0,zz=0;
 for(int i=0;i<n;i++){int te=pp64(gg[i]&e),tp=pp64(gg[i]&ip);w[i]=(e&b64(i))?((ip&b64(i))?1:-1):(ii&b64(i))?-2:0;
  int ec=i<24?-1:norm(fcur.h[i==24?0:i==25?2:i==26?1:3]);for(int b=0;b<2;b++)for(int p=0;p<=2*b;p++){
   if(ec>=0&&ec!=2*b||e&b64(i)&&b||bool(ii&b64(i))&&p!=b||leaves&b64(i)&&b)continue;
   if(p<tp||2*b-p<te-tp||p-tp>2-pp64(ip)||2*b-p-(te-tp)>6-pp64(e^ip))continue;
   if(4+2*w[i]+p-b<pp64(gg[i]&ii))continue;
   state[i].push_back({b,p,4+2*w[i]+p-b});
  }if(state[i].empty())throw 1;
  if(all_of(state[i].begin(),state[i].end(),[](Sx a){return a[0];}))bb|=b64(i);
  if(all_of(state[i].begin(),state[i].end(),[](Sx a){return !a[0];}))zz|=b64(i);
 }
 using tag=array<int,2>;map<tag,int>specs;for(int h:{1,3}){
  int es=fcur.h[h],npos=0,no=norm(es);int counts[4];for(int j=0;j<4;j++)counts[j]=h==j?4:(h-j)%2?5:0;
  for(int j=0;j<no;j++){int m=es>>(4*j)&15;npos+=!m;for(int l=0;l<4;l++)counts[l]-=m>>l&1;}
  int mi=15^(1<<((h+2)%4)),ni=2+npos-no/2;specs[{h,mi}]=ni;for(int j=0;j<4;j++)if(h!=(j+2)%4)specs[{h,1<<j}]=counts[j]-ni;}
 int wingOcc=0;for(int v:fcur.h)wingOcc+=!!norm(v);
 for(int h=0;h<ecur.size();h++)if(ecur[h].c!=2&&!(use>>h&1))specs[{1+2*ecur[h].c,ecur[h].m}]++;
 int wc=0,wm=0;for(int h=0;h<ecur.size();h++)if(ecur[h].c==2){assert(!(use>>h&1));wc++;}
 // all far E are single-negative octad points. Their total is fixed by the four wings.
 int fi=6+wingOcc;Exact X;vector<int>lr[2];map<tag,int>T;
 for(auto [a,s]:specs)if(s)T[a]=X.mk(s);
 int farbit[4];for(int h=0;h<4;h++)farbit[h]=X.mk(5);
 int fr=X.mk(fcur.far[4]);int bypc[3]={X.mk(51-fi-wc),X.mk(wc),X.mk(fi)};
 for(int m=0;m<16;m++)if(pc(m)<=2&&X.d[bypc[pc(m)]])T[{-1,m}]=bypc[pc(m)];
 int cD[40],cI[40],cB[40],cM[40],cP[40],nr[40][4]{},pr[40][40]{};
 for(int i=0;i<n;i++){
  cD[i]=X.mk(14-pp64(gg[i]));int imax=0;for(auto v:state[i])imax=max(imax,v[2]);cI[i]=X.mk(imax-pp64(gg[i]&ii));
  cB[i]=X.mk((e&b64(i)?14:8));
  cM[i]=X.mk(2-pp64(gg[i]&(e^ip)));cP[i]=X.mk(2-pp64(gg[i]&ip));
  for(int h=0;h<4;h++)nr[i][h]=X.mk(4+4*(int(!!(pp0[h]&b64(i)))-int(!!(nn[h]&b64(i))))+pp64(gg[i]&pp0[h])-pp64(gg[i]&nn[h]));
  for(int j=0;j<i;j++)pr[i][j]=pr[j][i]=X.mk(2-int(gg[i]>>j&1)-pp64(gg[i]&gg[j]));}
 for(int i=0;i<n;i++){
  const auto &vs=state[i];int imax=0;for(auto v:vs)imax=max(imax,v[2]);int nn=vs.size(),lanes=2;for(auto v:vs)lanes=max(lanes,imax-v[2]);
  int bin[8],eq[8][6];for(int l=0;l<lanes;l++){bin[l]=X.mk(1);lr[0].push_back(bin[l]);lr[1].push_back(bin[l]);for(int s=0;s<nn;s++)if(l)eq[l][s]=X.mk(1);}
  for(int l=0;l<lanes;l++)for(int s=0;s<nn;s++){auto[b,p,ir]=vs[s];vector<int> col{bin[l]};
   if(!l){for(int k=1;k<lanes;k++)col.push_back(eq[k][s]);}else for(int j=0;j<nn;j++)if(s!=j)col.push_back(eq[l][j]);
   if(l<2-p)col.push_back(cP[i]);if(l<2-(2*b-p))col.push_back(cM[i]);if(l<imax-ir)col.push_back(cI[i]);
   if(!l&&b){col.push_back(cB[i]);for(LL y=gg[i];y;)col.push_back(cB[po64(y)]);}X.add(col);}
 }
 vector<LL> pairs[2];
 for(int d=0;d<2;d++)for(LL z=gg[24+d];z;){int i=po64(z);for(LL v=z;v;){int j=po64(v);if((gg[i]&b64(j))||X.d[pr[i][j]]!=1)continue;pairs[d].push_back(b64(i)|b64(j));lr[d].push_back(pr[i][j]);}}
 for(LL l:pairs[0])for(LL r:pairs[1]){if((l^r)&(3ull<<26))continue;LL near=l|r;int cap=near&b64(26)?1:near&b64(27)?3:-1;
 for(int s=0;s<(1<<k);s++){LL v=near|((LL)s<<28);int np=pp64(v&ip),no=pp64(v&e);if(no>2)continue;
  bool ok=1;vector<int>pre;for(int i=0;i<n;i++)if(pp64(v&gg[i])+int(!!(v&b64(i)))>2)ok=0;
  for(LL z=v;z;){int i=po64(z);if(!X.d[cD[i]])ok=0;pre.push_back(cD[i]);for(LL y=z;y;){int j=po64(y);if(!X.d[pr[i][j]])ok=0;pre.push_back(pr[i][j]);}}
  if(!ok)continue;
  for(auto [cm,ro]:T){auto[c,m]=cm;if(cap!=c)continue;int b=c<0?-pc(m):1-pc(m);
   if((b==1||b==-1)&&no||b==-2&&(np>1||v&ii))continue;auto base=pre;base.push_back(ro);ok=1;
   if(c==-1){for(int u=0;u<4;u++)if(m>>u&1)base.push_back(farbit[u]);if(m==10)base.push_back(fr);}
   for(LL z=v;z;){int i=po64(z);if(b==-2)base.push_back(cI[i]);if(b==-1)base.push_back(cM[i]);if(b==1)base.push_back(cP[i]);}
   for(int h=0;h<4;h++){int deg=4*(1-int(m>>h&1))+pp64(v&pp0[h]);if(pp64(v&nn[h])>deg||pp64(v&~nn[h])>14-deg)ok=0;
    if(m>>h&1)for(LL z=v;z;)base.push_back(nr[po64(z)][h]);}
   if(!ok)continue;
   for(int bright=0;bright<2;bright++){if((b==1||b==-1)&&bright||no>2*bright)continue;int db=(b==1||b==-1)?14:8-bright;
    if(pp64(v&bb)>db||pp64(v&zz)>14-db)continue;bool avail=0;for(int pp=np;pp<=min(2*bright,np+2-pp64(ip));pp++){
     if(2*bright-pp<no-np||b==-2&&pp!=bright)continue;int degI=4+2*b+pp-bright;if(pp64(v&ii)<=degI&&pp64(v&~ii)<=14-degI)avail=1;}
    if(!avail)continue;auto rows=base;if(bright)for(LL z=v;z;)rows.push_back(cB[po64(z)]);bool fair=1;for(int i:rows)if(!X.d[i])fair=0;if(fair)X.add(rows);}
  }
 }}
 bx_cols+=X.col.size();if(!possible(X,lr,0,0))return false;++bx_live;return true;
}

long exb_calls=0,exb_live=0,exb_cols=0;
bool baseExact(int use){
 ++exb_calls;int n=28,k=0;LL gg[40]{},e=Eu,ip=EP0,ii=Is,nn[4]{},pp0[4]{},bm=0,kb=0,unk=0;
 for(int h=0;h<4;h++){nn[h]=neg[h];pp0[h]=pos[h];}for(int i=0;i<28;i++)gg[i]=g[i];
 for(int h=0;h<ecur.size();h++)if(use>>h&1){int x=n++;k++;e|=b64(x);if(ecur[h].w)ip|=b64(x);for(int j=0;j<4;j++)if(ecur[h].m>>j&1)nn[j]|=b64(x);
  gg[x]=selected[h];for(LL z=gg[x];z;)gg[po64(z)]|=b64(x);}
 int w[40]{},dp[40]{};using Sx=array<int,3>;vector<Sx> state[40];LL bb=0,zz=0;
 for(int i=0;i<n;i++){int te=pp64(gg[i]&e),tp=pp64(gg[i]&ip);w[i]=(e&b64(i))?((ip&b64(i))?1:-1):(ii&b64(i))?-2:0;
  int ec=i<24?-1:norm(fcur.h[i==24?0:i==25?2:i==26?1:3]);for(int b=0;b<2;b++)for(int p=0;p<=2*b;p++){
   if(ec>=0&&ec!=2*b||e&b64(i)&&b||bool(ii&b64(i))&&p!=b||leaves&b64(i)&&b)continue;
   if(p<tp||2*b-p<te-tp||p-tp>2-pp64(ip)||2*b-p-(te-tp)>6-pp64(e^ip))continue;
   if(4+2*w[i]+p-b<pp64(gg[i]&ii))continue;
   state[i].push_back({b,p,4+2*w[i]+p-b});
  }if(state[i].empty())throw 1;
  if(all_of(state[i].begin(),state[i].end(),[](Sx a){return a[0];}))bb|=b64(i);
  if(all_of(state[i].begin(),state[i].end(),[](Sx a){return !a[0];}))zz|=b64(i);
 }
 using tag=array<int,2>;map<tag,int>specs;for(int h:{1,3}){
  int es=fcur.h[h],npos=0,no=norm(es);int counts[4];for(int j=0;j<4;j++)counts[j]=h==j?4:(h-j)%2?5:0;
  for(int j=0;j<no;j++){int m=es>>(4*j)&15;npos+=!m;for(int l=0;l<4;l++)counts[l]-=m>>l&1;}
  int mi=15^(1<<((h+2)%4)),ni=2+npos-no/2;specs[{h,mi}]=ni;for(int j=0;j<4;j++)if(h!=(j+2)%4)specs[{h,1<<j}]=counts[j]-ni;}
 int ys[4]={5,5,5,5},nfi=0;for(int j=0;j<6;j++){int m=0;for(int h:pa[j]){m|=1<<h;ys[h]-=fcur.far[j];}specs[{-1,m}]=fcur.far[j];nfi+=fcur.far[j];}
 specs[{-1,0}]=51-nfi-ys[0]-ys[1]-ys[2]-ys[3];
 for(int h=0;h<ecur.size();h++)if(!(use>>h&1)){specs[{ecur[h].c==2?-1:1+2*ecur[h].c,ecur[h].m}]++;}
 Exact X;vector<int>lr[2];map<tag,int>T;for(auto [a,s]:specs)if(s)T[a]=X.mk(s);
 int cD[40],cI[40],cB[40],cM[40],cP[40],nr[40][4]{},pr[40][40]{};
 for(int i=0;i<n;i++){
  cD[i]=X.mk(14-pp64(gg[i]));int imax=0;for(auto v:state[i])imax=max(imax,v[2]);cI[i]=X.mk(imax-pp64(gg[i]&ii));
  cB[i]=X.mk((e&b64(i)?14:8));
  cM[i]=X.mk(2-pp64(gg[i]&(e^ip)));cP[i]=X.mk(2-pp64(gg[i]&ip));
  for(int h=0;h<4;h++)nr[i][h]=X.mk(4+4*(int(!!(pp0[h]&b64(i)))-int(!!(nn[h]&b64(i))))+pp64(gg[i]&pp0[h])-pp64(gg[i]&nn[h]));
  for(int j=0;j<i;j++)pr[i][j]=pr[j][i]=X.mk(2-int(gg[i]>>j&1)-pp64(gg[i]&gg[j]));}
 for(int i=0;i<n;i++){
  const auto &vs=state[i];int imax=0;for(auto v:vs)imax=max(imax,v[2]);int nn=vs.size(),lanes=2;for(auto v:vs)lanes=max(lanes,imax-v[2]);
  int bin[8],eq[8][6];for(int l=0;l<lanes;l++){bin[l]=X.mk(1);lr[0].push_back(bin[l]);lr[1].push_back(bin[l]);for(int s=0;s<nn;s++)if(l)eq[l][s]=X.mk(1);}
  for(int l=0;l<lanes;l++)for(int s=0;s<nn;s++){auto[b,p,ir]=vs[s];vector<int> col{bin[l]};
   if(!l){for(int k=1;k<lanes;k++)col.push_back(eq[k][s]);}else for(int j=0;j<nn;j++)if(s!=j)col.push_back(eq[l][j]);
   if(l<2-p)col.push_back(cP[i]);if(l<2-(2*b-p))col.push_back(cM[i]);if(l<imax-ir)col.push_back(cI[i]);
   if(!l&&b){col.push_back(cB[i]);for(LL y=gg[i];y;)col.push_back(cB[po64(y)]);}X.add(col);}
 }
 vector<LL> pairs[2];
 for(int d=0;d<2;d++)for(LL z=gg[24+d];z;){int i=po64(z);for(LL v=z;v;){int j=po64(v);if((gg[i]&b64(j))||X.d[pr[i][j]]!=1)continue;pairs[d].push_back(b64(i)|b64(j));lr[d].push_back(pr[i][j]);}}
 for(LL l:pairs[0])for(LL r:pairs[1]){if((l^r)&(3ull<<26))continue;LL near=l|r;int cap=near&b64(26)?1:near&b64(27)?3:-1;
 for(int s=0;s<(1<<k);s++){LL v=near|((LL)s<<28);int np=pp64(v&ip),no=pp64(v&e);if(no>2)continue;
  bool ok=1;vector<int>pre;for(int i=0;i<n;i++)if(pp64(v&gg[i])+int(!!(v&b64(i)))>2)ok=0;
  for(LL z=v;z;){int i=po64(z);if(!X.d[cD[i]])ok=0;pre.push_back(cD[i]);for(LL y=z;y;){int j=po64(y);if(!X.d[pr[i][j]])ok=0;pre.push_back(pr[i][j]);}}
  if(!ok)continue;
  for(auto [cm,ro]:T){auto[c,m]=cm;if(cap!=c)continue;int b=c<0?-pc(m):1-pc(m);
   if((b==1||b==-1)&&no||b==-2&&(np>1||v&ii))continue;auto base=pre;base.push_back(ro);ok=1;
   for(LL z=v;z;){int i=po64(z);if(b==-2)base.push_back(cI[i]);if(b==-1)base.push_back(cM[i]);if(b==1)base.push_back(cP[i]);}
   for(int h=0;h<4;h++){int deg=4*(1-int(m>>h&1))+pp64(v&pp0[h]);if(pp64(v&nn[h])>deg||pp64(v&~nn[h])>14-deg)ok=0;
    if(m>>h&1)for(LL z=v;z;)base.push_back(nr[po64(z)][h]);}
   if(!ok)continue;
   for(int bright=0;bright<2;bright++){if((b==1||b==-1)&&bright||no>2*bright)continue;int db=(b==1||b==-1)?14:8-bright;
    if(pp64(v&bb)>db||pp64(v&zz)>14-db)continue;bool avail=0;for(int pp=np;pp<=min(2*bright,np+2-pp64(ip));pp++){
     if(2*bright-pp<no-np||b==-2&&pp!=bright)continue;int degI=4+2*b+pp-bright;if(pp64(v&ii)<=degI&&pp64(v&~ii)<=14-degI)avail=1;}
    if(!avail)continue;auto rows=base;if(bright)for(LL z=v;z;)rows.push_back(cB[po64(z)]);bool fair=1;for(int i:rows)if(!X.d[i])fair=0;if(fair)X.add(rows);}
  }
 }}
 exb_cols+=X.col.size();if(!possible(X,lr,0,0))return false;++exb_live;return true;
}


long px_calls=0,px_live=0,px_cols=0;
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

static bool dfs8(int used,int dep,int size,bool any,int&cost,int budget){
 int pmask=0;for(int h=0;h<size;h++)if(liveP[h])pmask|=1<<h;
 if(is2&&!dep){try{if(!base2(0))return false;}catch(int){return false;}}
 if(is2 && (used&pmask)==pmask && (dep==pc(pmask))){try{if(!part2(used))return false;}catch(int){return false;}}
 if(++cost>budget){++trunc0;return true;}++visit;
 if(dep==size){++leaf;U br=0;
  for(int i=0;i<28;i++){
   int n=initD[i]+added[i],p=pp[i]+addedP[i];
   if(n==1)return false;if(n==2)br|=B(i);
   if((Is&B(i))&&(n==2&&!p||nnI[i]>(n==2&&p==2)||is2&&(nnI[i]||p*2!=n)))return false;
   if(!( (Eu|Is)&B(i))&&nnI[i]>4+p-n/2)return false;
  }
  for(int i=0;i<28;i++)if(pc(g[i]&br)>((Eu&B(i))?14:(br&B(i))?7:8))return false;
  for(int j=0;j<size;j++)if(pc(selected[j]&br)!=pc(selected[j]))return false;
  ++pass8;try{return outer8();}catch(int){return false;}
 }
 U sat=0,must=0,zpos=0,zneg=0;
 for(int i=0;i<28;i++){int n=initD[i]+added[i],p=pp[i]+addedP[i];if(n==1)must|=B(i);if(n>=2)sat|=B(i);
  if((Is&B(i))&&(nnI[i]||n-p>0))zneg|=B(i); // paired I or one observed E- cannot accept another E-
 } // zpos intentionally empty; PP and PM in either wing remain possible
 if(pc(must)>4*(size-dep))return false;
 if(is2){
  int rem[2]={};for(int h=0;h<size;h++)if(!(used>>h&1))rem[liveP[h]]++;
  for(U v=Is;v;){int i=pop(v);int a=pp[i]+addedP[i],b=initD[i]+added[i]-a;
   if(nnI[i]||a>1||b>1||a>b+rem[0]||b>a+rem[1])return false;
   if(a||(!b&&!rem[0]))zpos|=B(i);if(b||(!a&&!rem[1]))zneg|=B(i);
   if(a!=b)must|=B(i);
  }
 }
 int seen[28]={},nopts[8]={},best=100000,bg=-1,bv=-1;
 vector<U> val[8];
 for(int h=0;h<size;h++)if(!(used>>h&1)){
  for(U S:(*Eop)[h]){bool order=1;for(int a=0;a<size;a++)if((used>>a&1)&&ecur[h].c==ecur[a].c&&ecur[h].m==ecur[a].m&&((a<h)!=(selected[a]<S)))order=false;if(!order)continue;if(S&(sat|(liveP[h]?zpos:zneg)))continue;if(dep+1==size&&must&~S)continue;
   bool ok=true;for(U m=S;m&&ok;){int i=pop(m);for(U j=m;j;)if(!residual[i][pop(j)])ok=false;}if(!ok)continue;
   for(int a=0;a<size&&ok;a++)if((used>>a&1)&&pc(selected[a]&S)>2)ok=false;if(!ok)continue;
   for(U m=must&S;m;)seen[pop(m)]++;val[h].push_back(S);
  }
  if(val[h].empty())return false;if((!is2||!(pmask&~used)||liveP[h])&&(int)val[h].size()<best){best=val[h].size();bg=h;}
 }
 if(is2){
  U can[2]{},force[2]{};int un[2]={};
  for(int h=0;h<size;h++)if(!(used>>h&1)){U always=(1u<<28)-1,any=0;for(U S:val[h]){any|=S;always&=S;}can[liveP[h]]|=any;force[liveP[h]]|=always;++un[liveP[h]];}
  for(U v=Is;v;){int i=pop(v);int a=pp[i]+addedP[i],b=initD[i]+added[i]-a;
   if((a||force[1]&B(i))&&!b&&!(can[0]&B(i)))return false;
   if((b||force[0]&B(i))&&!a&&!(can[1]&B(i)))return false;
  }
 }
 for(U m=must;m;){int v=pop(m);if(!seen[v])return false;if((!is2||!(pmask&~used))&&seen[v]<best){best=seen[v];bv=v;}}
 for(int h=0;h<size;h++)if(!(used>>h&1)&&(bv>=0||h==bg))for(U S:val[h]){
  if(bv>=0&&!(S&B(bv)))continue;
  selected[h]=S;for(U m=S;m;){int i=pop(m);++added[i];addedP[i]+=liveP[h];for(U j=m;j;){int z=pop(j);--residual[i][z];--residual[z][i];}}
  bool ok=dfs8(used|1<<h,dep+1,size,any,cost,budget);
  for(U m=S;m;){int i=pop(m);--added[i];addedP[i]-=liveP[h];for(U j=m;j;){int z=pop(j);++residual[i][z];++residual[z][i];}}
  if(ok)return true;
 }
 return false;
}

int globrow;void ck(int r,U b1,U b3){
 vector<Types> opts[2];U nl=0;for(U l=leaves;l;)nl|=g[pop(l)];U v[2];for(int s=0;s<2;s++){v[s]=wing(2*s);U t=v[s]&~nl;
 for(U x=t;x;x=(x-1)&t)if(pc(x)==4){bool ok=1;for(U z=x;z;){int k=pop(z);if(g[k]&z)ok=0;}if(!ok)continue;
 U p=v[s]&~(x|b1|b3),i=v[s]&x&b1&b3,e=v[s]&~(x^b1^b3);if(pc(e)!=0&&pc(e)!=2)continue;
 if(e&nl)continue;U nn[4]={s?0:x,b1,s?x:0,b3};int k=enc(p,e&~p,nn);
 opts[s].push_back({x,i,e,p,k});}}
 for(auto&x:opts[0])for(auto&y:opts[1]){
 auto it=Fs.find({x.k,y.k,r});if(it==Fs.end())continue;
 neg[0]=leaves|B(25)|x.zero;neg[1]=b1;neg[2]=leaves|B(24)|y.zero;neg[3]=b3;
 U E=x.E|y.E,Ip=leaves|x.I|y.I,Ep=x.Ep|y.Ep,Em=E&~Ep;
 bool ok=1;int mv[28],ni[28],di[28];U forb=E|leaves;
 for(int v=0;v<28;v++){int a=pc(g[v]&E),b=pc(g[v]&Ep),i=pc(g[v]&Ip);
  if(a>2||((E&B(v))&&a)||((leaves&B(v))&&a)||((Ip&B(v))&&(i>1||pc(g[v]&Em)>1||((g[v]&Em)&&i))))ok=0;
  if(i>(Ep&B(v)?6:Em&B(v)?2:Ip&B(v)?1:5))ok=0;
  if(a==2||E&B(v)||leaves&B(v))forb|=B(v);mv[v]=a;ni[v]=b;di[v]=i;
  for(int h=0;h<4;h++)if(pc(g[v]&neg[h])>4+4*((int)(pos[h]>>v&1)-(int)(neg[h]>>v&1))+pc(g[v]&pos[h]))ok=0;
 }if(!ok)continue;++ct[0];
 U ab[3][16][2]{};vector<U> R[3][16][2]; // options by c=P,Q,far; mask only E+ or E− as given
 for(int z=0;z<3;z++)for(U ne:ext[z]){if(ne&forb)continue;int c=z==2?-1:1+z*2,qnt=pc(ne&Ip);
  for(int m=0;m<16;m++){if(z==2?pc(m)!=1:(m!=0&&(pc(m)!=2||(m>>( (c+2)%4)&1))))continue;bool yes=true;int p=!m;
   if(qnt>(p?6:2))continue;for(int h=0;h<4;h++){
    if(pc(ne&neg[h])>4*(1-(m>>h&1))+pc(ne&pos[h]))yes=0;
    if(m>>h&1)for(U nn=ne;nn;){int v=pop(nn);if(pc(g[v]&neg[h])==4+4*((int)(pos[h]>>v&1)-(int)(neg[h]>>v&1))+pc(g[v]&pos[h]))yes=0;}
   }
   if(!p)for(U n=ne&Ip;n;){int v=pop(n);if(di[v]||g[v]&Em)yes=false;}
   if(yes)R[z][m][p].push_back(ne);
  }
 }
 map<array<int,4>,bool> liveR;for(auto &F:it->second){int pt=0;for(int v:F.h)for(int j=0;j<norm(v);j++)pt+=!(v>>(4*j)&15);is2=pt==2;if(is2){bool ok=1;for(U v=Ip;v;){int i=pop(v);if(di[i]||ni[i]>1)ok=0;}if(!ok)continue;}
 ++ct[1];int y[4]={5,5,5,5};for(int i=0;i<6;i++)for(int a:pa[i])y[a]-=F.far[i];vector<extE> ev;
  for(int z=0;z<2;z++){int h=F.h[1+2*z];for(int j=0;j<norm(h);j++){int m=h>>(4*j)&15;ev.push_back({z,m,!m});}}
  for(int h=0;h<4;h++)for(int a=0;a<y[h];a++)ev.push_back({2,1<<h,0});assert((int)ev.size()+pc(E)==8);
  if(any_of(ev.begin(),ev.end(),[&](extE e){return R[e.c][e.m][e.w].empty();}))continue;
  // Check optimistically possible pair hits with only 8 E. For each core site's final ev-neighborhood, count available E per sign.
  bool good=1;
  for(int v=0;v<28;v++){
   int mayP=0,mayM=0;
   for(auto e:ev){U any=0;for(auto ns:R[e.c][e.m][e.w])if(ns&B(v)){any=1;break;}if(any){if(e.w)mayP++;else mayM++;}}
   if(mv[v]==1&&!mayP&&!mayM)good=0;
   if((Ip&B(v))&&di[v]&&ni[v]+mayP<2)good=0;
  }if(!good)continue;ct[2]++;
    Eu=E;Is=Ip;EP0=Ep;fcur=F;ecur=ev;std::copy(mv,mv+28,initD);std::copy(ni,ni+28,pp);std::copy(di,di+28,nnI);
    for(int v=0;v<28;v++)for(int j=0;j<28;j++)residual[v][j]=freep[v][j];
    if(!liveR.count(F.h)){bool ok=0;try{ok=base2(0);}catch(int){}liveR[F.h]=ok;}
    bool yes=false;if(liveR[F.h]){try{yes=baseExact(0);}catch(int){}}if(yes){ct[3+pc(Ep)]++;if(getenv("TRACK8")){printf("CASE %d %d %u %u",globrow,r,x.zero,neg[2]);for(int v:F.h)printf(" %d",v);for(int v:F.far)printf(" %d",v);puts("");}}


 }
 }}
int main(int argc,char**argv){if(getenv("D8"))branchcap=atoi(getenv("D8"));FILE*f=fopen(getenv("O8F")?getenv("O8F"):"o8.frames","r");F u;while(fscanf(f,"%d",&u.h[0])==1){for(int i=1;i<4;i++)assert(fscanf(f,"%d",&u.h[i])==1);for(int &ff:u.far)assert(fscanf(f,"%d",&ff)==1);Fs[{u.h[0],u.h[2],u.far[4]}].push_back(u);}assert(!Fs.empty());int c=0;for(int i=0;i<4;i++){pos[i]=B(cor[(i+1)%4])|B(cor[(i+3)%4]);for(int j=i+1;j<4;j++)pa[c++]={i,j};}
 int id,x,y,s,r,n=0;U b1,b3;while(scanf("%d%d%d%d%d",&id,&x,&y,&s,&r)==5){for(auto &x:g)scanf("%u",&x);scanf("%u%u",&b1,&b3);++n;if(getenv("N8")&&n>atoi(getenv("N8")))break;
 if(argc>1&&id!=atoi(argv[1]))continue;if(getenv("ROWMOD")&&n%atoi(getenv("ROWMOD"))!=atoi(getenv("ROWRES")))continue;
 for(int z=0;z<3;z++)ext[z].clear();
 for(int i=0;i<28;i++)for(int j=0;j<i;j++)freep[i][j]=freep[j][i]=2-(g[i]>>j&1)-pc(g[i]&g[j]);
 for(U a=g[24];a;){int i=pop(a);for(U b=a;b;){int j=pop(b);if((g[i]&B(j))||freep[i][j]!=1)continue;U L=B(i)|B(j);
 for(U c=g[25];c;){int q=pop(c);for(U d=c;d;){int w=pop(d);if((g[q]&B(w))||freep[q][w]!=1)continue;U K=B(q)|B(w);
 if(((L^K)&(3u<<26))||((L|K)&leaves))continue;U ns=L|K;bool ok=1;
 for(U m=ns;m;){int v=pop(m);for(U x=m;x;)if(!freep[v][pop(x)])ok=0;}
 for(int v=0;v<28;v++)if(pc(g[v]&ns)+(ns>>v&1)>2)ok=0;if(ok)ext[L&B(26)?0:L&B(27)?1:2].push_back(ns);
 }}}}
 globrow=n;ck(r,b1,b3);
 if(n%1000==0){fprintf(stderr,"fullO %lld negative %ld/%ld outer %lld live %lld truncated %llu\n",leaf,negbase,negfill,ex_calls,ex_live,trunc0);fprintf(stderr,"%d %d %lld %lld %lld\n",n,id,ct[0],ct[1],ct[2]);fflush(stderr);}
 }printf("EXACT %ld live %ld options %ld\n",exb_calls,exb_live,exb_cols);printf("BASE %ld live %ld options %ld\n",bx_calls,bx_live,bx_cols);printf("PART %ld live %ld option %ld\n",px_calls,px_live,px_cols);printf("END %d ",n);for(auto x:ct)printf(" %lld",x);printf(" cover %lld live %lld options %lld\n",ex_calls,ex_live,ex_opc);printf("negative %ld %ld\n",negbase,negfill);printf("DFS %llu leaf %llu pass %llu TIME %llu\n",visit,leaf,pass8,trunc0);}
