


struct Item {bool ok=true;std::array<int,45> z[2]{};std::array<long long,45> x[2]{},kx[2]{};};
static std::map<V,int> itemids;static std::vector<Item> items;
static long long resid[2][110][110];static bool ready[110][110];
extern "C" void resetitems(){itemids.clear();items.clear();memset(ready,0,sizeof(ready));}
static int additem(V mask){auto it=itemids.find(mask);if(it!=itemids.end())return it->second;Item a;int j=items.size();itemids[mask]=j;
for(int k=0;k<2;k++){auto &g=core[k];auto &z=a.z[k];for(int i=0;i<28;i++)z[i]=k?-2+11*int(mask>>i&1):1-9*int(mask>>i&1);if(k==0)z[28]=mask&fc0?-2:7;for(int i=0;i<g.n;i++){double v=0;for(int t=0;t<g.n;t++)v+=g.I[i][t]*z[t];if(!std::isfinite(v)||std::abs(v)>100000){a.ok=false;break;}a.x[k][i]=llround(256*v);}
if(!a.ok)break;for(int i=0;i<g.n;i++)for(int t=0;t<g.n;t++)a.kx[k][i]+=g.D[i][t]*a.x[k][t];}
items.push_back(a);return j;}
extern "C" int partial(int n,V const* ms){if(n<2)return 1;int ids[8];for(int i=0;i<n;i++){ids[i]=additem(ms[i]);if(ids[i]>=110||!items[ids[i]].ok)return 1;}for(int i=0;i<n;i++)for(int j=0;j<=i;j++){int a=ids[i],b=ids[j];if(ready[a][b])continue;auto &v=items[a],&w=items[b];for(int k=0;k<2;k++){__int128 z=int64_t(65536)*(k?(i==j?42:-2):(i==j?28:1));for(int t=0;t<core[k].n;t++)z+=(__int128)v.x[k][t]*w.kx[k][t]-256LL*(v.x[k][t]*w.z[k][t]+w.x[k][t]*v.z[k][t]);if(z>1e15||z< -1e15)return 1;resid[k][a][b]=resid[k][b][a]=(long long)z;}ready[a][b]=ready[b][a]=true;}
for(int k=0;k<2;k++){long long m[8][8];for(int i=0;i<n;i++){for(int j=0;j<n;j++)m[i][j]=resid[k][ids[i]][ids[j]];if(m[i][i]<0)return 0;for(int j=0;j<i;j++)if((__int128)m[i][i]*m[j][j]<(__int128)m[i][j]*m[i][j])return 0;}for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int l=0;l<j;l++){long long a=m[i][i],b=m[j][j],c=m[l][l],u=m[i][j],v=m[j][l],w=m[l][i];if(std::max({a,b,c,std::abs(u),std::abs(v),std::abs(w)})>1000000000000LL)continue;using big=__int128;if(big(a)*b*c+2*big(u)*v*w-big(a)*v*v-big(b)*w*w-big(c)*u*u<0)return 0;}
 if(n>=4){double mat[64],ev[8],wk[512];int z=512,err=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)mat[i+n*j]=double(m[i][j]);char job='V',up='U';dsyev_(&job,&up,&n,mat,&n,ev,wk,&z,&err);if(!err&&ev[0]<0){long long x[8];for(int i=0;i<n;i++)x[i]=llround(32768*mat[i]);__int128 g=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)g+=(__int128)x[i]*m[i][j]*x[j];if(g<0)return 0;}}}
return 1;}
