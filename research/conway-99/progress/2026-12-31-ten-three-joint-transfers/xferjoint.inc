struct XTab{std::array<std::array<std::array<int,5>,3>,99> id{}; std::vector<unsigned char> mask;int n;};
std::map<std::tuple<int,int,int,int>,XTab> xytabs;XTab* xt;int oid[18],xrow[16];
void readx(const char* path){std::ifstream f(path);assert(f);int e,ep,a,k,n;while(f>>e>>ep>>a>>k>>n){auto&x=xytabs[{e,ep,a,k}];x.n=n;
 for(auto&r:x.id)for(auto&s:r)s.fill(-1);
 for(int i=0;i<n;i++){int r,u,h;f>>r>>u>>h;assert(r>=0&&r<99&&u>=0&&u<=2&&h>=0&&h<=4&&x.id[r][u][h]==-1);x.id[r][u][h]=i;}
 x.mask.resize(n*n);for(auto&v:x.mask){int b;f>>b;assert(f&&b>=0&&b<=3);v=b;}}}
int xid(int site,int om){int u=bc(om);if(u%2||u>4)return -1;return xt->id[sites[site].i][u/2][bc(om&pbit)];}
bool xpair(int i,int j,int a){return i>=0&&j>=0&&bool((xt->mask[i*xt->n+j]>>a)&1);}
bool xodd(int e,int k){int ep=0,a=0;for(int i=0;i<10;i++)if(pbit>>i&1){ep+=bc(ng[i]&pbit);a+=bc(ng[i]&~pbit);}auto it=xytabs.find({e,ep/2,a,k});assert(it!=xytabs.end());xt=&it->second;if(!xt->n)return false;
 for(int i=0;i<18;i++){int site=i<8?i:O[i-8],nO=0;if(i<4){for(int l=0;l<10;l++)if(oc[l]>>i&1)nO|=1<<l;}else if(i>=8)nO=ng[i-8];oid[i]=xid(site,nO);if(oid[i]<0)return false;
 for(int j=0;j<i;j++){bool edge=j<8?mask_v[site][j<4?j:j+4]<0:ng[i-8]>>(j-8)&1;if(!xpair(oid[i],oid[j],edge))return false;}
 }return true;}
bool xI(int k,int m){int cl=xid(ii[k],m);if(cl<0)return false;for(int j=0;j<18;j++){int ed=j<4?C[k]>>j&1:j<8?0:m>>(j-8)&1;if(!xpair(cl,oid[j],ed))return false;}return true;}
bool xIglobal(){for(int k=0;k<NI;k++){xrow[k]=xid(ii[k],maskI[k]);if(xrow[k]<0)return false;for(int l=0;l<k;l++)if(!xpair(xrow[k],xrow[l],mateI[k]==l))return false;}return true;}
bool xoutside(int site,uint64_t mask){int id=xid(site,(mask>>8)&1023);if(id<0)return false;for(int j=0;j<nVS;j++){int idj=j<18?oid[j]:xrow[j-18];if(!xpair(id,idj,mask>>j&1))return false;}return true;}
