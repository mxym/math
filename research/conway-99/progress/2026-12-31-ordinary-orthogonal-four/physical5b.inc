bool orbitprivate5(int n,JoinState &s){
 if(n<3)return true;
 int hit[73][2],nr[73]={};memset(hit,-1,sizeof(hit));int ids[9][10],owner[10]={};int remH=0;
 map<int,int> bc,hr[73];int nb=0;int foot[128]={},zsg[128][9]={};int size=0;
 for(int i=0;i<n;i++)for(int k=0;k<10;k++){
  auto&r=*rr24[i];int tag=r.M[k],ii=0;int mark=0;
  if(tag==0){int e=s.eq[2*i+int(k>=5)];if(!bc.count(e)){bc[e]=size++;nb++;}ii=bc[e];}
  else{int gid=idtab[tag],v=0,rr=s.root(10*i+k,v);
   if(mult[gid]==2){if(hr[gid].size()&&!hr[gid].count(rr))return true;hr[gid][rr]=1;mark=v;}
   if(hit[gid][mark]<0)hit[gid][mark]=size++;ii=hit[gid][mark];
  }
  foot[ii]=tag;zsg[ii][i]=k<5?1:-1;ids[i][k]=ii;
 }
 if(nb>11)return false;
 // Known adjacency bans for a pair of genuine outer stations, especially across several splits.
 bool possible[90][90]={};
 for(int a=0;a<size;a++)for(int b=0;b<a;b++){
  bool can=pc(foot[a]&foot[b])<=1 && !(pc(foot[a])==4 && pc(foot[b])==4);
  for(int i=0;i<n&&can;i++)if(zsg[a][i]&&zsg[a][i]==zsg[b][i])can=false;
  // Reject triangles already present with two native vertices: each real edge has exactly one common neighbor.
  for(int x=foot[a]&foot[b];x&&can;x&=x-1){int v=__builtin_ctz(x);if((G[v]&foot[a])||(G[v]&foot[b]))can=false;}
  possible[a][b]=possible[b][a]=can;
 }
 using BM=array<int,5>; vector<BM> opts[9];int fixed[90][90]={};bool ch=true;
 for(int i=0;i<n;i++){
  BM row={},need={};for(int k=0;k<5;k++)need[k]=4-pc(foot[ids[i][5+k]])/2;
  int okrow[5]={};for(int j=0;j<5;j++)for(int k=0;k<5;k++)if(possible[ids[i][j]][ids[i][5+k]])okrow[j]|=1<<k;
  auto extend=[&](auto&&self,int t)->void{
   if(t==5){
    for(int side=0;side<2;side++)for(int j=0;j<5;j++){
     int a=ids[i][side*5+j],rj=0;
     for(int q=0;q<5;q++)if(side?(row[q]>>j&1):(row[j]>>q&1))rj|=1<<q;
     for(int v=0;v<16;v++){int nh=pc(G[v]&foot[a]);for(int b=rj;b;b&=b-1)nh+=foot[ids[i][(1-side)*5+__builtin_ctz(b)]]>>v&1;
       if(nh>2-(foot[a]>>v&1))return;}
     if(side)for(int k=0;k<j;k++){int cc=pc(foot[a]&foot[ids[i][5+k]]);
       for(int q=0;q<5;q++)cc+=(row[q]>>j&row[q]>>k&1);if(cc>2)return;}
    }
    opts[i].push_back(row);return;}
   int a=ids[i][t],nr=4-pc(foot[a])/2;
   for(int v=okrow[t];;v=(v-1)&okrow[t]){
    if(pc(v)==nr){bool ok=true;for(int j=0;j<5;j++){int b=v>>j&1;if(need[j]<b||need[j]>4-t+b){ok=false;break;}}
     for(int j=0;j<t&&ok;j++)if(pc(foot[a]&foot[ids[i][j]])+pc(v&row[j])>2)ok=false;
     if(ok){row[t]=v;for(int j=0;j<5;j++)need[j]-=v>>j&1;self(self,t+1);for(int j=0;j<5;j++)need[j]+=v>>j&1;}
    }
    if(!v)break;
   }
  };
  extend(extend,0);if(opts[i].empty())return false;
 }
 long long visits=0;
 using OP=vector<vector<BM>>; OP pool(n);for(int i=0;i<n;i++)pool[i]=opts[i];
 struct CoreM{array<array<signed char,52>,52>v{};};
 auto recur=[&](auto&&self,OP pool,CoreM Gm)->bool{auto&fixed=Gm.v;bool ch=true;if(++visits>5000)return true;
 while(ch){ch=false;for(int i=0;i<n;i++){
   auto &o=pool[i];o.erase(remove_if(o.begin(),o.end(),[&](const BM&r){for(int j=0;j<5;j++)for(int k=0;k<5;k++){int v=fixed[ids[i][j]][ids[i][5+k]];if(v && (r[j]>>k&1)!=(v>0))return true;}return false;}),o.end());if(o.empty())return false;
   for(int j=0;j<5;j++){int all=31,any=0;for(auto&r:o)all&=r[j],any|=r[j];for(int k=0;k<5;k++){
        int a=ids[i][j],b=ids[i][5+k],val=(all>>k&1)?1:!(any>>k&1)?-1:0;if(!val)continue;
        if(fixed[a][b]&&fixed[a][b]!=val)return false;if(!fixed[a][b])ch=true;fixed[a][b]=fixed[b][a]=val;
   }}
  }
  for(int a=0;a<size;a++)for(int b=0;b<a;b++){
    int ka=pc(foot[a]&foot[b]);for(int c=0;c<size;c++)ka+=(fixed[a][c]==1&&fixed[b][c]==1);
    if(ka>2 || (ka>1&&fixed[a][b]==1))return false;
    if(ka==2&&!fixed[a][b])fixed[a][b]=fixed[b][a]=-1,ch=true;
  }
 }
 int best=-1;for(int i=0;i<n;i++)if(pool[i].size()>1&&(best<0||pool[i].size()<pool[best].size()))best=i;
 if(best<0)return true;
 vector<BM> b=pool[best];for(auto&v:b){pool[best]={v};if(self(self,pool,Gm))return true;}return false;};
 return recur(recur,pool,CoreM{});
}
