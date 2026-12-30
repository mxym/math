using U64=uint64_t;int pc64(U64 v){return __builtin_popcountll(v);}
struct Ext{int role,num,wing,anch,field[12];vector<pair<int,int>> cand;};vector<Ext> extdata;int calls=0;ll tests=0;
void loadExt(){int n;cin>>n;extdata.clear();for(int z=0;z<n;z++){Ext x;int cnt;cin>>x.role>>x.num;for(int&v:x.field)cin>>v;cin>>cnt;x.anch=0;x.wing=-1;for(int i=0;i<4;i++){if(x.field[i]<0)x.anch|=1<<i,x.wing=i;if(x.field[i+8]<0)x.anch|=1<<(i+4);}for(int i=0,m,o;i<cnt;i++){cin>>m>>o;x.cand.emplace_back(m,o);}extdata.push_back(move(x));}sort(extdata.begin(),extdata.end(),[](const Ext&a,const Ext&b){return a.cand.size()<b.cand.size();});}
struct Wgrp{int n,wing;vector<U64> z;};vector<Wgrp> later;
bool oneWing(vector<Wgrp>&gt, int w,U64*a,int T[35][35],long long &nodes,int cmax){
 if(++nodes>cmax)return true;int ct=0, best=INT_MAX;vector<pair<int,int>> choices,sites[35];U64 no=0;for(int h=0;h<35;h++)if(T[w][h]==0)no|=1ull<<h;
 for(int i=0;i<(int)gt.size();i++){auto&g=gt[i];if(!g.n||g.wing!=w)continue;ct+=g.n;vector<pair<int,int>> c;
   for(int k=0;k<(int)g.z.size();k++){U64 m=g.z[k];if(m&no)continue;bool ok=true;
     for(U64 u=m;u&&ok;u&=u-1){int j=__builtin_ctzll(u);for(U64 v=u&(u-1);v;v&=v-1)if(!T[j][__builtin_ctzll(v)]){ok=false;break;}}
     if(!ok)continue;c.emplace_back(i,k);for(U64 u=m;u;u&=u-1)sites[__builtin_ctzll(u)].emplace_back(i,k);}
   if(c.empty())return false;
   if((int)c.size()<best){best=c.size();choices=move(c);}}
 if(!ct){for(int j=0;j<35;j++)if(T[w][j])return false;return true;}
 for(int j=0;j<35;j++)if(T[w][j]){if(sites[j].empty())return false;if((int)sites[j].size()<best){best=sites[j].size();choices=move(sites[j]);}}
 for(auto [i,k]:choices){auto&g=gt[i];U64 m=g.z[k];g.n--;
  for(U64 u=m;u;u&=u-1){int h=__builtin_ctzll(u);T[h][h]--;for(U64 v=u&(u-1);v;v&=v-1){int j=__builtin_ctzll(v);T[h][j]--,T[j][h]--;}}
  // Diagonal budgets of named sites are total remaining valences, off-diagonal budgets their actual remaining common neighbours.
  bool v1=true;for(U64 u=m;u;u&=u-1)if(T[__builtin_ctzll(u)][__builtin_ctzll(u)]<0){v1=false;break;}
  bool ans=v1&&oneWing(gt,w,a,T,nodes,cmax);
  for(U64 u=m;u;u&=u-1){int h=__builtin_ctzll(u);T[h][h]++;for(U64 v=u&(u-1);v;v&=v-1){int j=__builtin_ctzll(v);T[h][j]++,T[j][h]++;}}
  g.n++;if(ans)return true;}return false;}
int deadcause[6]={};bool realwing(const Board&st){
 ++calls;later.clear();U64 a[35]={},sat[35]={};int tgt[4][35]={},sup[4][35]={},need[4][35]={};
 for(int i=0;i<27;i++)a[i]=C[i];for(int i=0;i<8;i++){int ft=st.d[19+i][0];a[27+i]=((U64)geo[i]<<27)|((U64)ft<<8)|(1<<cw[i]);for(int j=0;j<27;j++)if(a[27+i]>>j&1)a[j]|=1ull<<(27+i);}
 int to[35][35];for(int i=0;i<35;i++)for(int j=0;j<35;j++){int v= i==j?14-pc64(a[i]):2-(a[i]>>j&1)-pc64(a[i]&a[j]);if(v<0)return false;to[i][j]=v;if(!v)sat[i]|=1ull<<j;}
 // In N(c) exactly four anchors and ten wing tips. Every neighbor of c outside this 35-core is a remaining wing tip of c.
 for(int c=0;c<4;c++)for(int z=0;z<35;z++)tgt[c][z]=to[c][z];
 for(auto&x:extdata){later.push_back({x.num,x.wing,{}});int num=0;U64 OR=0,AND=(1ull<<35)-1,Iw=0;for(int z=0;z<35;z++)if(!tgt[x.wing][z])Iw|=1ull<<z;
 for(auto [ft,ow]:x.cand){U64 m=((U64)ow<<27)|((U64)ft<<8)|x.anch;tests++;if(m&Iw)continue;
 bool ok=1;for(U64 u=m;u;u&=u-1)if(m&sat[__builtin_ctzll(u)]){ok=false;break;}if(!ok)continue;
 for(int z=0;z<35;z++)if(pc64(m&a[z])+(m>>z&1)>2){ok=0;break;}if(!ok)continue;
 later.back().z.push_back(m);num+=pc64(m)>2?1:x.num;OR|=m;AND&=m;}
 if(num<x.num){deadcause[0]++;return false;}for(int z=0;z<35;z++){sup[x.wing][z]+=x.num*((OR>>z)&1);need[x.wing][z]+=x.num*((AND>>z)&1);}}
 for(int c=0;c<4;c++)for(int z=0;z<35;z++)if(tgt[c][z]>sup[c][z]||tgt[c][z]<need[c][z]){deadcause[1]++;return false;}for(int w=0;w<4;w++){long long nc=0;if(!oneWing(later,w,a,to,nc,12000)){deadcause[2]++;return false;}}return true;}
