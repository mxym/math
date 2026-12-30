int fY[35][12],cn35[4][35],nl[35][35],maWC[35][4][16];int am[35];struct Rt{int wing,b,leaf,cap;};vector<Rt> remaining[35];
using u32=uint32_t;using u64=uint64_t;
vector<u32> ticket[35][4][3];unordered_map<u64,char> memo[35];bool prepared=false;
u32 stamp(int b,int lf){u32 x=1u<<(b*4);for(int k=0;k<4;k++)if(lf>>k&1)x+=1u<<(16+4*k);return x;}
void preTicket(){if(prepared)return;prepared=true;for(int y=0;y<35;y++)for(int c=0;c<4;c++){
 auto&op=remaining[y];auto &v=ticket[y][c];v[0]={0};for(int i=0;i<op.size();i++)if(op[i].wing==c){
 auto f=stamp(op[i].b,op[i].leaf);v[1].push_back(f);
 for(int j=i;j<op.size();j++)if(op[j].wing==c&&(i!=j||op[i].cap>=2))v[2].push_back(f+stamp(op[j].b,op[j].leaf));}
 for(int a=0;a<=2;a++){sort(v[a].begin(),v[a].end());v[a].erase(unique(v[a].begin(),v[a].end()),v[a].end());}}}
bool fitflow(int y,const int*a,const int*b,const int*l,int nb){
 u64 key=nb;for(auto p:{a,b,l})for(int k=0;k<4;k++)key=(key<<4)|p[k];
 auto&mx=memo[y];auto it=mx.find(key);if(it!=mx.end())return it->second;
 int wing[4]={0,1,2,3};sort(wing,wing+4,[&](int u,int v){return ticket[y][u][a[u]].size()<ticket[y][v][a[v]].size();});
 u32 B=0,L=0;for(int k=0;k<4;k++){B+=u32(b[k])<<(4*k);L+=u32(l[k])<<(4*k+16);}
 auto sub=[&](int n,u32 v,auto&sub)->bool{
   for(int k=0;k<4;k++){int h=(v>>(4*k+16))&15;if(h>l[k]||((v>>(4*k))&15)>b[k])return false;if(n==4&&l[k]-h>nb)return false;}
   if(n==4)return (v&65535)==B;
   int w=wing[n];for(u32 q:ticket[y][w][a[w]])if(sub(n+1,v+q,sub))return true;return false;};
 bool r=sub(0,0,sub);mx.emplace(key,r);return r;}
void transPrepare(){preTicket();for(int k=0;k<8;k++){fill(fY[k],fY[k]+12,0);for(int c=0;c<4;c++){if(k<4){fY[k][c]=(c==k?3:-int((c-k)&1));fY[k][4+c]=c==k?0:((c-k+4)%4==2?-1:1);fY[k][8+c]=-int(k==c||k==(c+1)%4);}else{fY[k][c]=-int(c==k-4||c==(k-3)%4);fY[k][4+c]=-1;fY[k][8+c]=3*int(k==4+c);}}}
 for(int k=8;k<35;k++)copy(fld[k-8],fld[k-8]+12,fY[k]);for(int r=0;r<35;r++){for(int c=0;c<4;c++)for(int s=0;s<16;s++){int sum=0;for(auto x:remaining[r])if(x.wing==c&&((s>>x.b)&1))sum+=x.cap;maWC[r][c][s]=sum;}}}
bool portsOK(int z,int m){int y=z<19?z+8:27+z-19;uint64_t near=z<19?(uint64_t(C[y])|(uint64_t(m)<<27)):((uint64_t(m)<<8)|(1<<cw[z-19])|(uint64_t(geo[z-19])<<27));int a[4],b[4],l[4];int st=0,bv=0,nb=14-__builtin_popcountll(near);
 for(int c=0;c<4;c++){uint64_t w=C[c];for(int r=0;r<8;r++)if(cw[r]==c)w|=1ull<<(27+r);a[c]=2-(int)((near>>c)&1)-__builtin_popcountll(w&near);if(a[c]<0||a[c]>2)return false;st+=a[c];
 l[c]=2-(int)((near>>(4+c))&1)-__builtin_popcountll(near&C[4+c]);if(l[c]<0||l[c]>2)return false;
 b[c]=4+4*fY[y][4+c];for(uint64_t q=near;q;q&=q-1)b[c]+=fY[__builtin_ctzll(q)][4+c];if(b[c]<0)return false;bv+=b[c];}
 if(st!=bv||nb<st)return false;for(int s=1;s<15;s++){int u=0,v=0;for(int j=0;j<4;j++){if(s>>j&1)u+=b[j];v+=min(a[j],maWC[y][j][s]);}if(u>v)return false;}return fitflow(y,a,b,l,nb-st);}
