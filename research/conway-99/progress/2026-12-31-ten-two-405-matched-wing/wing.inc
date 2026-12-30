long long wingNodes=0,wingLim=40000,wingReject[4]={},wingOpen=0;int targetWing=-1,wingGroup;vector<pair<int,B64>> vecW;
bool rqPSD(int,long long [10][10]);
struct Wcopy{int w[2][48]{};long long x[2][48]{},dd[2]{};};
long long matchK=0,matchOut=0;
bool wingOK(int c){
 int need[33];for(int i=0;i<33;i++)need[i]=i==c?14-pc64(n33[c]):2-M0[c][i]-pc64(n33[c]&n33[i]);
 int nz=need[c];need[c]=0;bool any=false;
 vector<int>base;vector<B64>B;vector<int>group;
 vector<int>ro(grO.size());for(int g=0;g<(int)grO.size();g++)if(grO[g].must&&grO[g].C==(1<<c))ro[g]=grO[g].num;
 targetWing=c;vecW.clear();
 for(int t=0;t<(int)grO.size();t++)if(ro[t]){wingGroup=t;test33(grO[t]);}targetWing=-1;
 B64 erase=B64(1)<<c;
 for(auto [g,m]:vecW){m&=~erase;bool good=true;for(B64 q=m;q;q&=q-1)if(!need[ctz64(q)])good=false;if(good){base.push_back(B.size());B.push_back(m);group.push_back(g);}}
 vector<Wcopy>cp(B.size());
 for(int i=0;i<(int)B.size();i++){auto const&gg=grO[group[i]];auto&d=cp[i];B64 vx=B[i]|erase;
  for(int h=0;h<2;h++){auto&T=bg[h];if(!T.good)continue;
   if(h){for(int j=0;j<33;j++)d.w[h][j]=-2+11*int(vx>>j&1);}
   else{for(int j=0;j<12;j++){int val=j<4?-int(gg.C>>j&1):j<8?-int(gg.M>>(j-4)&1):-int(gg.leaf>>(j-8)&1);d.w[h][j]=7*(1+(j>=4&&j<8))+63*val;}for(int j=8;j<33;j++)d.w[h][j+4]=7-63*int(vx>>j&1);}
   long long tt=0;for(int a=0;a<T.n;a++){long long b=0;for(int j=0;j<T.n;j++)b+=T.T[a][j]*d.w[h][j];d.x[h][a]=b;tt+=b*d.w[h][a];}
   d.dd[h]=1LL*SCR*SCR*(h?42:196)-tt;assert(d.dd[h]>=0);
  }
 }
 auto residual=[&](int h,int i,int j,int ed){auto &T=bg[h];long long v=1LL*SCR*SCR*(h?(-2+11*ed):(7-63*ed));for(int a=0;a<T.n;a++)v-=cp[i].x[h][a]*cp[j].w[h][a];return v;};
 auto edgeOK=[&](int i,int j,int ed){if(ed){
   if((B[i]|B[j])&n33[c]||B[i]&B[j]||group[i]==group[j]&&(grO[group[i]].M&(1<<c)))return false;
   for(B64 t=B[i];t;t&=t-1){int v=ctz64(t);if(pc64(n33[v]&(B[j]|erase))>=2)return false;}
   for(B64 t=B[j];t;t&=t-1){int v=ctz64(t);if(pc64(n33[v]&(B[i]|erase))>=2)return false;}
  }
  for(int h=0;h<2;h++)if(bg[h].good){auto v=residual(h,i,j,ed);if((__int128)v*v>(__int128)cp[i].dd[h]*cp[j].dd[h])return false;}return true;
 };
 vector<int>ids;auto complete=[&](){
  int n=ids.size();assert(n<=10);int free=0,pm[10];fill(pm,pm+10,-1);for(int i=0;i<n;i++)if(!(B[ids[i]]&n33[c]))free|=1<<i;
  auto recmat=[&](auto&&self,int f)->bool{if(!f){
    for(int h=0;h<2;h++)if(bg[h].good){long long R[10][10]={};for(int i=0;i<n;i++){R[i][i]=cp[ids[i]].dd[h];for(int j=0;j<i;j++)R[i][j]=R[j][i]=residual(h,ids[i],ids[j],pm[i]==j);}if(!rqPSD(n,R))return false;}
    return true;}
   int t=__builtin_ctz((unsigned)f);f^=1<<t;for(int b=f;b;b&=b-1){int j=__builtin_ctz((unsigned)b);if(!edgeOK(ids[t],ids[j],1))continue;
    bool ok=true;for(int i=0;i<n;i++)if(i!=t&&i!=j&&(!edgeOK(ids[t],ids[i],0)||!edgeOK(ids[j],ids[i],0))){ok=false;break;}
    if(!ok)continue;pm[t]=j;pm[j]=t;bool v=self(self,f^(1<<j));pm[t]=pm[j]=-1;if(v)return true;
   }return false;};
  for(int i=0;i<n;i++)if(!(free>>i&1))for(int j=0;j<n;j++)if(i!=j&&!edgeOK(ids[i],ids[j],0))return false;
  matchK++;bool ok=recmat(recmat,free);matchOut+=ok;return ok;
 };
 vector<int>have(33),gr(ro.size());vector<pair<int,B64>>picked;long long nodes=0;bool cap=false;
 auto rec=[&](auto&&self,int left,vector<int>const&V)->bool{
  if(++nodes>wingLim){cap=true;return true;}if(!left){for(int j=0;j<33;j++)if(need[j])return false;return accumulate(ro.begin(),ro.end(),0)==0&&complete();}
  fill(have.begin(),have.end(),0);fill(gr.begin(),gr.end(),0);vector<int>ok;B64 non=0;for(int j=0;j<33;j++)if(!need[j])non|=B64(1)<<j;
  for(int idx:V){int g=group[idx];B64 m=B[idx];if(!ro[g]||(non&m))continue;bool f=true;for(auto [gg,previous]:picked)if(pc64(m&previous)>1){f=false;break;}if(!f)continue;for(int j:ids)if(!edgeOK(idx,j,0)&&!edgeOK(idx,j,1)){f=false;break;}if(!f)continue;
   ok.push_back(idx);gr[g]++;for(B64 q=m;q;q&=q-1)have[ctz64(q)]++;}
  int pivot=-1,br=INT_MAX;for(int j=0;j<33;j++)if(need[j]){if(have[j]<need[j])return false;if(have[j]<br)br=have[j],pivot=j;}
  for(int g=0;g<(int)ro.size();g++)if(ro[g]){if(gr[g]<ro[g])return false;if(gr[g]<br)br=gr[g],pivot=33+g;}if(pivot<0)return false;
  const auto hits=[&](int idx){return pivot<33?bool(B[idx]>>pivot&1):group[idx]==pivot-33;};
  for(int idx:ok)if(hits(idx)){int g=group[idx];B64 m=B[idx];vector<int>nxt;for(int z:ok)if(z!=idx&&(!hits(z)||z>idx))nxt.push_back(z);
   ro[g]--;for(B64 q=m;q;q&=q-1)need[ctz64(q)]--;picked.push_back({g,m});ids.push_back(idx);bool v=self(self,left-1,nxt);ids.pop_back();picked.pop_back();for(B64 q=m;q;q&=q-1)need[ctz64(q)]++;ro[g]++;if(v)return true;}
  return false;};bool v=rec(rec,nz,base);wingNodes+=nodes;wingOpen+=cap;return v;
}
