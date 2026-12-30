const int ND=48;long long stages[12]{};int mask_v[99][12],g12[12][12];bool f32init=false;int VS[33],nVS,M0[33][33];using R64=unsigned long long;
long long cfull,capfull=20000;int kernels=0,cellCount=0;int nGlobal,kw0[33];unsigned RIM[33],RR33[33],allI=(1<<15)-1;
struct Group{int site,leaf,num,C,M;bool must;vector<int>masks;};vector<Group> grO;string oregfile;int multiplicity[99];int outerCall=0,stopReason=0,psdskip=0;int valw(int x){return bc(sites[x].C)-bc(sites[x].M);}
void init33(){
 if(f32init)return;f32init=true;int q[12];for(int j=0;j<12;j++)q[j]=(j>=4&&j<8)?2:1;
 for(int i=0;i<99;i++)for(int j=0;j<4;j++){mask_v[i][j]=i==j?3:-(sites[i].C>>j&1);mask_v[i][j+4]=i<4?((i+j)%2?1:-(i!=j)):-(sites[i].M>>j&1);mask_v[i][j+8]=i==4+j?3:-(i<4&&(i==j||i==(j+1)%4));}
 for(int j=0;j<8;j++)for(int k=0;k<8;k++)for(int i=0;i<99;i++)g12[j][k]+=mask_v[i][j]*mask_v[i][k];
 for(int j=0;j<8;j++)for(int k=0;k<4;k++)g12[j][8+k]=g12[8+k][j]=7*mask_v[4+k][j]+2*q[j];
 for(int j=0;j<4;j++)for(int k=0;k<4;k++)g12[8+j][8+k]=2+21*(j==k);
 for(auto s:sites)multiplicity[s.i]++;
 ifstream fp(oregfile);assert(fp.good());string line;while(getline(fp,line)){stringstream st(line);int x,l;string w;st>>x>>l>>w;if(valw(x)||x<8)continue;vector<int>mm;string u;stringstream ft(w);while(getline(ft,u,','))if(!u.empty())mm.push_back(stoi(u));int C0=sites[x].C,Mr=sites[x].M,nm=0;
 if(C0){int i=__builtin_ctz((unsigned)C0),b=__builtin_ctz((unsigned)Mr);for(int h=0;h<4;h++)nm+=(i==(h+2)%4&&b==(h+1)%4)||(i==(h+3)%4&&b==h);}
 int n=l?1:multiplicity[sites[x].i]-nm;if(C0&&n)grO.push_back({x,l,n,C0,Mr,true,move(mm)});else if(!C0)grO.push_back({x,l,multiplicity[sites[x].i],0,0,false,move(mm)});}
 sort(grO.begin(),grO.end(),[](auto&a,auto&b){if(a.must!=b.must)return a.must>b.must;return a.masks.size()<b.masks.size();});}
void buildbound(int g,int m,int H[48][48]);
bool gp33(){
 init33();nVS=0;for(int i=0;i<8;i++)VS[nVS++]=i;for(int x:O)VS[nVS++]=x;for(int k=0;k<NI;k++)if(seen[k])VS[nVS++]=ii[k];
 memset(M0,0,sizeof M0);
 for(int i=0;i<nVS;i++)for(int j=0;j<i;j++){int u=VS[i],v=VS[j],a=0;if(j<8)a=mask_v[u][j<4?j:j+4]<0;else if(i<18)a=ng[i-8]>>(j-8)&1;else if(j<18){int k=find(ii.begin(),ii.end(),u)-ii.begin();a=maskI[k]>>(j-8)&1;}M0[i][j]=M0[j][i]=a;}
return true;}
using B64=uint64_t; int pc64(B64 x){return __builtin_popcountll(x);}int ctz64(B64 x){return __builtin_ctzll(x);}B64 n33[33],sat33[33];int avail33[4][4],e33,sel4;int farn0;
bool extrapsd(int site,int leaf,B64 v){return Xrow(site,leaf,v);}
bool check33(Group const&g,B64 v){
 for(int i=0;i<33;i++)if(pc64(n33[i]&v)>2-int(v>>i&1))return false;
 for(B64 p=v;p;p&=p-1)if(sat33[ctz64(p)]&v)return false;
 int wx[4],b[4]={},tot=0,rows=0;for(int i=0;i<4;i++){wx[i]=2-int(v>>i&1)-pc64(n33[i]&v);b[i]=4-4*(g.M>>i&1);for(B64 Q=v;Q;Q&=Q-1)b[i]+=mask_v[VS[ctz64(Q)]][4+i];if(wx[i]<0||b[i]<0)return false;tot+=b[i];rows+=wx[i];}
 if(rows!=tot||tot+pc64(v)>14)return false;
 for(int j=1;j<16;j++){int req=0,cap=0;for(int i=0;i<4;i++)if(j>>i&1)req+=b[i];for(int i=0;i<4;i++){int a=0;for(int l=0;l<4;l++)if(j>>l&1){int x=avail33[i][l]-int((g.C>>i&1)&&(g.M>>l&1));if((g.M>>l&1)&&((g.C>>l&1)||i==l))x=0;a+=x;}cap+=min(wx[i],a);}if(cap<req)return false;}
 return extrapsd(g.site,g.leaf,v);}
bool test33(Group const&g);
extern vector<array<int,16>>hist33;
struct Sup{int total=0;array<short,33*33>b{};};
bool allCols=false;Sup current;int idp(int i,int j){return 33*i+j;}
void record(B64 v){current.total++;for(B64 a=v;a;a&=a-1){int i=ctz64(a);for(B64 z=a;z;z&=z-1){int j=ctz64(z),k=idp(i,j);if(current.b[k]<32000)current.b[k]++;}}}
bool cutgroups(){
 vector<Sup>P;for(auto&g:grO){current=Sup{};allCols=true;test33(g);allCols=false;P.push_back(current);}
 for(auto&h:hist33){bool good=true;int mi[33*33]={},ma[33*33]={};for(int r=0;r<(int)grO.size();r++){auto&g=grO[r];int n=g.must?g.num:h[g.leaf];if(!n)continue;int t=P[r].total;if(n>t){good=false;break;}auto&ct=P[r].b;
 for(int i=0;i<33;i++)for(int j=i;j<33;j++){int k=idp(i,j);ma[k]+=min<int>(n,ct[k]);if(ct[k]<32000)mi[k]+=max<int>(0,n-(t-ct[k]));}}
 if(!good)continue;
 for(int i=0;i<33&&good;i++)for(int j=i;j<33;j++){int n=i==j?14-pc64(n33[i]):2-M0[i][j]-pc64(n33[i]&n33[j]);if(n<mi[idp(i,j)]||n>ma[idp(i,j)]){good=false;break;}}
 if(good)return true;}
 return false;}

bool test33(Group const&g){
 for(auto m:g.masks){int sz=bc(m);if(sz==4&&sel4==5-e33/4)continue;int di=4+bc(m&pbit)-sz/2-bc(g.leaf);if(di<0)continue;
 B64 pre=(B64(m)<<8)|g.C|(g.leaf<<4);bool ok=true;B64 impossible=0;for(B64 p=pre;p;p&=p-1)impossible|=sat33[ctz64(p)];if(impossible&pre)continue;
 for(int j=0;j<18;j++)if(pc64(n33[j]&pre)>2-int(pre>>j&1))ok=false;
 unsigned allowed=allI&~(impossible>>18);for(int i=18;i<33;i++){int c=pc64(n33[i]&pre);if(c>2)ok=false;if(c>1)allowed&=~(1u<<(i-18));}if(!ok||bc(allowed)<di)continue;
 for(unsigned sub=allowed;;sub=(sub-1)&allowed){if(bc(sub)==di&&check33(g,pre|(B64(sub)<<18))){if(!allCols)return true;record(pre|(B64(sub)<<18));}if(!sub)break;}}
 return false;}
vector<array<int,16>>hist33;
bool full33(){
 needExact=true;cfull++;if(cfull>capfull){stopReason=1;return true;}if(!gp33())return false;
 int Nf=0;memset(avail33,0,sizeof avail33);for(int i=8;i<99;i++)if(!valw(i)){auto z=sites[i];if(z.C)avail33[__builtin_ctz((unsigned)z.C)][__builtin_ctz((unsigned)z.M)]++;else Nf++;}
 if(hist33.empty()){vector<int>big;for(int m=0;m<16;m++)if(bc(m)>=3)big.push_back(m);assert(big.size()==5);
 for(int num=0;num<32;num++){array<int,16>F{};for(int k=0;k<5;k++)F[big[k]]=num>>k&1;
 for(int m=15;m>=1;m--)if(bc(m)<=2){int f=bc(m)==1?10:((m==5||m==10)?2:1);for(int z=m+1;z<16;z++)if((m&z)==m)f-=F[z];F[m]=f;}
 F[0]=Nf-accumulate(F.begin()+1,F.end(),0);if(*min_element(F.begin(),F.end())>=0)hist33.push_back(F);}}
 sel4=0;for(int i=0;i<33;i++){B64 d=0;for(int j=0;j<33;j++)if(M0[i][j])d|=B64(1)<<j;n33[i]=d;sel4+=bc((d>>8)&1023)==4;}if(sel4>5-e33/4){stages[2]++;return false;}
 for(int i=0;i<33;i++){sat33[i]=0;for(int j=0;j<33;j++)if(j!=i){int u=pc64(n33[i]&n33[j])+M0[i][j];if(u>2){stages[3]++;return false;}if(u==2)sat33[i]|=B64(1)<<j;}}
 unsigned fl=0;for(auto&g:grO){if(g.must){if(!test33(g)){stages[4]++;return false;}}else if(test33(g))fl|=1u<<g.leaf;}
 for(auto&h:hist33){bool ok=true;for(int i=0;i<16;i++)if(h[i]&&!(fl>>i&1))ok=false;if(ok){if(!cutgroups()){stages[7]++;return false;}stages[6]++;return true;}}stages[5]++;return false;}
