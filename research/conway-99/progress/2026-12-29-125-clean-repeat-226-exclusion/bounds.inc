 string bounds(){
  int n=cols.size();vector<int> lo(n),hi(n);
  vector<vector<pair<int,int>>> ri(nr);
  for(int j=0;j<n;j++){
   auto [t,m]=tags[j];hi[j]=pc(m)>=3?1:sz[t];
   for(auto [r,x]:cols[j]){ri[r].push_back({j,x});if(r<signhand)hi[j]=min(hi[j],b[r]/x);}
  }
  bool more=true;
  while(more){more=false;
   for(int r=0;r<nr;r++){int lb=0,ub=0;
    for(auto [j,c]:ri[r]){
     if(c>0){lb+=lo[j]*c;ub+=hi[j]*c;}else{lb+=hi[j]*c;ub+=lo[j]*c;}
    }
    if(b[r]<lb||b[r]>ub)return "interval";
    for(auto [j,c]:ri[r])if(hi[j]>lo[j]){
     int a=lo[j],h=hi[j],nl,nu;
     if(c>0){nl=max(a,h-(ub-b[r])/c);nu=min(h,a+(b[r]-lb)/c);}
     else{nl=max(a,h-(b[r]-lb)/(-c));nu=min(h,a+(ub-b[r])/(-c));}
     if(nl>nu)return "interval";
     if(nl!=a||nu!=h){lo[j]=nl;hi[j]=nu;more=true;}
    }
   }
   if(!more){
    vector<ui> forbid(n);vector<array<int,3>> degs(n);vector<int> avail(n),possible;
    for(int j=0;j<n;j++)if(hi[j]){
     possible.push_back(j);auto [t,m]=tags[j];int d[T];assert(row(t,m,d));
     for(int k=0;k<3;k++)degs[j][k]=d[K+k];
     for(int u=0;u<K;u++)if(pc(m&a[u])==2-int(m>>u&1))forbid[j]|=1u<<u;
    }
    for(int j:possible)if(hi[j]){
     auto [t,m]=tags[j];ui low=0,dbl=0;int supply[3]={};ui maskNeed=0,dblNeed=0;
     for(int u=0;u<K;u++){int g=2-int(m>>u&1)-pc(m&a[u]);if(g)maskNeed|=1u<<u;if(g==2)dblNeed|=1u<<u;}
     for(int i:possible)if(hi[i]){
      auto [tt,mm]=tags[i];
      if(!degs[j][tt-K]||!degs[i][t-K]||(forbid[j]&mm)||(forbid[i]&m))continue;
      ui u=m&mm;if(u&&(u&(u-1)))continue;
      if(t==K&&tt==K&&(u&(ps[0]|ps[1])))continue;
      int cnt=hi[i]-(i==j);if(cnt<=0)continue;
      supply[tt-K]+=cnt;dbl|=low&mm;low|=mm;if(cnt>1)dbl|=mm;
     }
     bool ok=(low&maskNeed)==maskNeed&&(dbl&dblNeed)==dblNeed;
     for(int t=0;t<3;t++)if(supply[t]<degs[j][t])ok=false;
     if(!ok){if(lo[j])return "star";hi[j]=0;more=true;}
    }
   }
  }
  vector<vector<term>> good;vector<pair<int,ui>> wg;
  for(int j=0;j<n;j++)if(hi[j]){good.push_back(move(cols[j]));wg.push_back(tags[j]);}
  cols.swap(good);tags.swap(wg);
  return "live";
 }
