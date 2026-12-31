// Each of the original 26 vertices chooses an actual subset of the 16 new I vertices.
// Arithmetic is entirely integral; revision of either side only deletes states
// having no individually compatible state on the other side.
vector<u> vc[N];
bool reduceDual(){
 const int inf=99;int md[D][N][2],mv[D][N][2];for(int j=0;j<D;j++)for(int i=0;i<N;i++)for(int b=0;b<2;b++)md[j][i][b]=99;
 for(int j=0;j<D;j++)for(auto &op:dom[j])for(int i=0;i<N;i++){int b=op.mask>>i&1;md[j][i][b]=min(md[j][i][b],pc(op.mask&A[i]));}
 // Compute the feasible vertical masks. Fixing the sixteen labels is valid:
 // every repeated role is enumerated by its full original anonymous domain.
 for(int i=0;i<N;i++){
  vc[i].clear();const int common=(1<<0)|(1<<1)|(1<<2)|(1<<3)|(1<<4)|(1<<7)|(1<<10)|(1<<11)|(1<<12)|(1<<13);const vector<u>*allowed=nullptr;if(!supportY.empty()&&!(common>>i&1)){auto z=supportY.find({templID,wh[i],int(A[i]&common)});if(z==supportY.end())return false;allowed=&z->second;}u must=0,may=0;for(int j=0;j<D;j++){if(md[j][i][0]==99)must|=1<<j;if(md[j][i][1]!=99)may|=1<<j;}
  if(must&~may||pc(must)>base[i]||pc(may)<base[i])return false;u free=may&~must;vector<u> cand;if(allowed){for(u v:*allowed)if((v&must)==must&&!(v&~may))cand.push_back(v);}else {for(u s=free;;s=(s-1)&free){cand.push_back(s|must);if(!s)break;}}
  for(u m:cand){if(pc(m)==base[i]){
   bool ok=true;for(int j=0;j<D;j++)if(md[j][i][(m>>j)&1]+int(m>>j&1)+pc(m&R[j])>2){ok=false;break;}
   if(ok){int a[4],b[4];copy(finance[i].needW,finance[i].needW+4,a);copy(preB[i],preB[i]+4,b);
    for(u t=m;t;t&=t-1){int v=lb(t);for(int z=0;z<4;z++){a[z]-=wi[rnew[v]]>>z&1;b[z]-=bm[rnew[v]]>>z&1;}}
    if(finance[i].final(a,b,14-pc(A[i])-pc(m)))vc[i].push_back(m);}
  }}
  if(vc[i].empty())return false;
 }
 for(bool ch=true;ch;){ch=false;
  for(int i=0;i<N;i++){
   auto &vv=vc[i];size_t n=vv.size();vv.erase(remove_if(vv.begin(),vv.end(),[&](u m){
    for(int j=0;j<D;j++){int b=m>>j&1;if(md[j][i][b]+b+pc(m&R[j])>2)return true;}
    for(int z=0;z<N;z++)if(z!=i&&vv.size()*vc[z].size()<=150000){
     bool ok=false;for(u t:vc[z])if(pc(t&m)<=cap[i][z]){ok=true;break;}if(!ok)return true;
    }return false;}),vv.end());if(vv.empty())return false;ch|=(vv.size()!=n);
  }
  for(int j=0;j<D;j++)for(int i=0;i<N;i++)for(int z=0;z<2;z++)mv[j][i][z]=99;
  for(int i=0;i<N;i++)for(u m:vc[i])for(int j=0;j<D;j++){int b=m>>j&1;mv[j][i][b]=min(mv[j][i][b],pc(m&R[j]));}
  for(int j=0;j<D;j++){auto &v=dom[j];size_t n=v.size();v.erase(remove_if(v.begin(),v.end(),[&](const opt&o){
   for(int i=0;i<N;i++){int b=o.mask>>i&1;if(b+pc(o.mask&A[i])+mv[j][i][b]>2)return true;}return false;}),v.end());
   if(v.empty())return false;ch|=(v.size()!=n);}
  if(ch){for(int j=0;j<D;j++)for(int i=0;i<N;i++)for(int z=0;z<2;z++)md[j][i][z]=99;
   for(int j=0;j<D;j++)for(auto &o:dom[j])for(int i=0;i<N;i++){int b=o.mask>>i&1;md[j][i][b]=min(md[j][i][b],pc(o.mask&A[i]));}}
 }return true;
}
