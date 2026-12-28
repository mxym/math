#include <cstdio>
#include <iostream>
#include <vector>
#include <array>
#include <unordered_map>
#include <algorithm>
#include <cassert>
#include <cstring>
#include <cmath>
using namespace std;
using U=unsigned long long;
int pop(U x){return __builtin_popcountll(x);}
int deg(U x,int i){return x>>i&1;}
int nAdj[6][6],signs[4][6],deck[16],del[64],nrow[22][64],targ[22];
vector<int> words;bool zz[64],allow[64][3][3][3][3]; vector<vector<int>> els;
struct Deck{int nn[16],tag[16],seg[16],loc[16],k;};
struct Side{int i,j,ok;};
struct Core{int nmask[32],sig[32],src[32],k;};
vector<Deck> D[4]; vector<Side> SA,SB;
int hists[64];
void readin(){
 int cnt;cin>>cnt;
 while(cnt--){int m,a,b,c,d,w;cin>>m>>a>>b>>c>>d>>w;allow[m][a+1][b+1][c+1][d+1]=true;if(!(a||b||c||d))zz[m]=1;}
 for(auto & r:nAdj)for(int & z:r)cin>>z;for(auto &r:signs)for(int &z:r)cin>>z;
 for(int &i:deck)cin>>i;cin>>cnt;words.resize(cnt);for(int&i:words)cin>>i;
 for(int h=0;h<4;h++){cin>>cnt;D[h].resize(cnt);
 for(auto &r:D[h]){int a[6],w[6]={};for(int i=0;i<6;i++)cin>>a[i];for(int i=0;i<6;i++)if(a[i]<0)cin>>w[i];r.k=0;
 for(int v=0;v<16;v++){auto it=find(a,a+6,v);if(it!=a+6){r.tag[v]=it-a;continue;}int m=0;
 for(int i=0;i<6;i++)m+=(a[i]>=0?deg(deck[v],a[i]):deg(w[i],v))<<i;r.loc[r.k]=v;r.nn[r.k]=m;r.seg[r.k]=v<8?1:-1;r.tag[v]=-1-r.k;r.k++;}}}
 for(int m=0;m<64;m++)del[m]=pop(m&12)-pop(m&3);
 targ[0]=93;for(int m=0;m<64;m++){nrow[0][m]=1;int k=1;for(int i=0;i<6;i++)nrow[k++][m]=deg(m,i);for(int i=0;i<6;i++)for(int j=0;j<i;j++)nrow[k++][m]=deg(m,i)*deg(m,j);}
 for(int i=0;i<6;i++){targ[1+i]=14;for(int j=0;j<6;j++)targ[1+i]-=nAdj[i][j];}int k=7;for(int i=0;i<6;i++)for(int j=0;j<i;j++){targ[k]=2-nAdj[i][j];for(int t=0;t<6;t++)targ[k]-=nAdj[i][t]*nAdj[j][t];k++;}
 cin>>cnt; els.resize(cnt);for(auto&r:els){r.resize(22);for(auto &z:r)cin>>z;}
}
void addDeck(U* adj,Deck& d,int offset){int map0[16];for(int i=0;i<16;i++)map0[i]=d.tag[i]>=0?d.tag[i]:offset-1-d.tag[i];
 for(int z=0;z<d.k;z++){auto m=d.nn[z];adj[z+offset]|=m;for(int i=0;i<6;i++)if(deg(m,i))adj[i]|=1ULL<<(z+offset);}
 for(int v=0;v<16;v++){U& w=adj[map0[v]];for(int j=0;j<16;j++)if(deg(deck[v],j))w|=1ULL<<map0[j];}}
bool valid(U*adj,int n){for(int i=0;i<n;i++){if(pop(adj[i])>14)return 0;for(int j=0;j<i;j++)if(pop(adj[i]&adj[j])>2-deg(adj[i],j))return 0;}return 1;}
void getCore(int ha,Side s,Core &u){auto& a=D[ha][s.i];auto& b=D[ha+2][s.j];int k=0;for(auto d:{&a,&b}){int h=d==&a?ha:ha+2;for(int t=0;t<d->k;t++){u.src[k]=h;u.nmask[k]=d->nn[t];u.sig[k]=d->seg[t];k++;}}u.k=k;}
vector<Side> boards(int ha){
 vector<Side> out; U anc[40]={};for(int i=0;i<6;i++)for(int j=0;j<6;j++)anc[i]|=U(nAdj[i][j])<<j;
 for(int i=0;i<(int)D[ha].size();i++){auto a=D[ha][i];U ad[40];memcpy(ad,anc,sizeof(ad));addDeck(ad,a,6);
 for(int j=0;j<(int)D[ha+2].size();j++){auto&b=D[ha+2][j];U adj[40];memcpy(adj,ad,sizeof(adj));addDeck(adj,b,6+a.k);if(valid(adj,6+a.k+b.k))out.push_back({i,j,1});}}
 return out;
}
int tar[200],elf[200][64],hn;
void setup(){hn=els.size();assert(hn<70);for(int i=0;i<hn;i++)for(int j=0;j<22;j++){
 tar[i]+=targ[j]*els[i][j];for(int m=0;m<64;m++)elf[i][m]+=els[i][j]*nrow[j][m];}}
string key(int ha,Side s){Core u;getCore(ha,s,u);string ky(128+2*hn,'\0');int eq[80]={};
 for(int i=0;i<u.k;i++){int m=u.nmask[i];int sign=u.sig[i]*(u.src[i]<2?1:-1);if(ha && del[m]==0)sign=-sign;if(abs(del[m])!=1)ky[2*m+(sign>0)]++;
 if(!ha || abs(del[m])==1)for(int j=0;j<hn;j++)eq[j]+=elf[j][m];}
 for(int j=0;j<hn;j++){short t=ha?tar[j]-eq[j]:eq[j];ky[128+2*j]=t&255;ky[129+2*j]=(t>>8)&255;}return ky;}
long long stats[15]={};vector<array<signed char,22>> wa,wb;
array<signed char,22> weights(int ha,Side s){Core u;getCore(ha,s,u);array<signed char,22> a={};for(int t=0;t<u.k;t++){
 int m=u.nmask[t];if(!ha||abs(del[m])==1)for(int j=0;j<22;j++)a[j]+=nrow[j][m];}return a;}
int pairno(int i,int j){if(i<j)swap(i,j);return 7+i*(i-1)/2+j;}
struct Hist{int r[22];bool term(){int t=r[0],p=r[5],q=r[6],b=r[pairno(5,4)];int c[4]{t-p-q+b,p-b,q-b,b};for(int i=0;i<4;i++)if(c[i]<0||(c[i]&&!zz[i<<4]))return false;return true;}
 bool sub(int b,int left,int k){
 if(b==4)return term();int mask=(1<<(b/2))|(1<<(2+b%2));int need=r[pairno(b/2,2+b%2)];
 if(left<0)left=need;
 if(!left)return sub(b+1,-1,0);
 for(int i=k;i<4;i++){int m=mask+(i<<4);if(!zz[m])continue;bool ok=true;for(int j=0;j<22;j++){r[j]-=nrow[j][m];if(r[j]<0)ok=false;}
 if(ok&&sub(b,left-1,i))return true;for(int j=0;j<22;j++)r[j]+=nrow[j][m];}return false;}
};
unordered_map<string,bool> hc;
bool histok(int a,int b){Hist h;string key(22,'\0');for(int k=0;k<22;k++){int r=targ[k]-wa[a][k]-wb[b][k];if(r<0)return false;h.r[k]=r;key[k]=r;}auto i=hc.find(key);if(i!=hc.end())return i->second;return hc[key]=h.sub(0,-1,0);}
int globalWant[4];vector<U>wordmatch[65536];int maxOutput=5;
struct Glue{
 Core a,b; const Deck* deckptr[4]; int root[4][16],mat[32],need[32],ord[32],kc,dc[4],ds[32][32]; unsigned int opts[32],used; int nexts,cb,ca,basisid;
 bool ok(int m,int h,int sg,int j=-1,int r=0){int t[4]={1,1,1,1};t[h]=sg+1;if(j>=0)t[j]=r+1;return allow[m][t[0]][t[1]][t[2]][t[3]];}
 int aloc[32],bloc[32]; // source local station map for each private
 signed char arow[32][32],brow[32][32];
 void prep(Core &u,bool isb){int off=0;int *loc=isb?bloc:aloc;auto &row=isb?brow:arow;
 for(int z=0;z<2;z++){auto d=deckptr[2*int(isb)+z];for(int i=0;i<d->k;i++)loc[off+i]=d->loc[i];off+=d->k;}
 for(int i=0;i<u.k;i++)for(int j=0;j<u.k;j++)row[i][j]=u.src[i]==u.src[j]?deg(deck[loc[i]],loc[j]):-1;}
bool extend(U* adj,U* fixed,U* dm,int n){U all=(1ULL<<n)-1;
 for(int rep=0;rep<45;rep++){
 bool change=false;U no[64]={},yes[64]={};
 for(int x=0;x<n;x++){
 if(pop(adj[x])>14)return false;if(pop(adj[x])==14)no[x]|=all&~adj[x];
 for(int y=0;y<x;y++){int c=pop(adj[x]&adj[y]),a=deg(adj[x],y);if(c>2-a)return false;
 if(c==2&&!a){no[x]|=1ULL<<y;no[y]|=1ULL<<x;}if(c==2-a){no[x]|=adj[y]&~adj[x];no[y]|=adj[x]&~adj[y];}}
 }
 for(int z=0;z<4;z++){U hi=0;for(int v=0;v<n;v++){if(deg(dm[z],v))continue;int on=0,fr=0;for(int i=0;i<16;i++){if(deg(adj[v],root[z][i]))on|=1<<i;if(deg(fixed[v],root[z][i]))fr|=1<<i;}
 bool found=false,high=true;int add=65535,possible=0;for(int w:words)if((w&fr)==on){found=1;add&=w;possible|=w;high&=pop(w)==4;}
 if(!found)return false;if(high)hi|=1ULL<<v;
 for(int i=0;i<16;i++)if(deg(add,i))yes[v]|=1ULL<<root[z][i];else if(!deg(possible,i))no[v]|=1ULL<<root[z][i];}
 for(int i=0;i<n;i++)if(deg(hi,i))no[i]|=hi;}
 for(int i=0;i<n;i++){U nw=no[i]&~(1ULL<<i),p=yes[i];if(nw&adj[i]||p&nw||p&fixed[i]&~adj[i])return 0;
 U ch=(nw|p)&~fixed[i];if(!ch)continue;change=1;
 while(ch){int v=__builtin_ctzll(ch);ch&=ch-1;fixed[v]|=1ULL<<i;if(deg(p,v))adj[v]|=1ULL<<i;}fixed[i]|=nw|p;adj[i]|=p;}
 if(!change)break;
 }
 return true;
}

 void test(){stats[4]++;int gb[32],n=6+a.k;for(int j=0;j<b.k;j++)gb[j]=mat[j]<0?n++:6+mat[j];assert(n<64);
 U adj[64]={},fixed[64],dm[4]={};for(int i=0;i<n;i++)fixed[i]=i<6?((1ULL<<n)-1):63;
 for(int i=0;i<6;i++)for(int j=0;j<6;j++)adj[i]|=U(nAdj[i][j])<<j;
 for(auto u:{&a,&b})for(int i=0;i<u->k;i++){int v=u==&a?6+i:gb[i];int m=u->nmask[i];adj[v]|=m;while(m){int j=__builtin_ctz(m);adj[j]|=1ULL<<v;m&=m-1;}}
 for(int z=0;z<4;z++){auto p=deckptr[z];int off=z%2?deckptr[z-1]->k:0;for(int i=0;i<16;i++){int ix=p->tag[i];root[z][i]=ix>=0?ix:(z<2?6+off-1-ix:gb[off-1-ix]);dm[z]|=1ULL<<root[z][i];}
 for(int i=0;i<16;i++){int v=root[z][i];fixed[v]|=dm[z];for(int j=0;j<16;j++)if(deg(deck[i],j))adj[v]|=1ULL<<root[z][j];}}
 for(int z=0;z<4;z++)for(int i=0;i<16;i++){int v=root[z][i];if(pop(adj[v]&dm[z])!=pop(deck[i]))return;}
 stats[5]++;if(!valid(adj,n))return;stats[6]++;
 for(int z=0;z<4;z++){for(int v=0;v<n;v++){if(deg(dm[z],v))continue;int on=0,fr=0;for(int i=0;i<16;i++){if(deg(adj[v],root[z][i]))on|=1<<i;if(deg(fixed[v],root[z][i]))fr|=1<<i;}
 bool found=false;for(int w:words)if((w&fr)==on){found=true;break;}if(!found)return;}}
 stats[7]++;for(int i=0;i<n;i++)fixed[i]|=1ULL<<i;if(!extend(adj,fixed,dm,n))return;stats[8]++;if(stats[8]<=maxOutput){cerr<<"live "<<n<<" #"<<stats[7]<<endl;}
 }
 void rec(int s){
 if(s==kc){for(int i=0;i<4;i++)if(dc[i]!=globalWant[i])return;test();return;}
 int i=ord[s];unsigned int choices=opts[i]&~used;while(choices){int j=__builtin_ctz(choices);choices&=choices-1;bool compat=true;
 for(int u=0;u<s;u++){int t=ord[u],v=need[t];if(arow[i][t]>=0&&brow[j][v]>=0&&arow[i][t]!=brow[j][v]){compat=false;break;}}
 if(!compat)continue;
 int k=(a.src[i]/2)*2+b.src[j]/2;dc[k]+=ds[i][j];mat[j]=i;need[i]=j;used|=1U<<j;rec(s+1);used^=1U<<j;mat[j]=-1;dc[k]-=ds[i][j];}
 }
 void solve(Side A,Side B){
 getCore(0,A,a);getCore(1,B,b);kc=used=0;fill(dc,dc+4,0);fill(mat,mat+32,-1);
 deckptr[0]=&D[0][A.i];deckptr[1]=&D[2][A.j];deckptr[2]=&D[1][B.i];deckptr[3]=&D[3][B.j];int nb=0;
 for(int j=0;j<b.k;j++)if(abs(del[b.nmask[j]])!=1)nb++;else if(!ok(b.nmask[j],b.src[j],b.sig[j]))return;
 for(int i=0;i<a.k;i++){int m=a.nmask[i];if(abs(del[m])==1){if(!ok(m,a.src[i],a.sig[i]))return;continue;}
 ord[kc++]=i;opts[i]=0;for(int j=0;j<b.k;j++)if(m==b.nmask[j]&&ok(m,a.src[i],a.sig[i],b.src[j],b.sig[j])){opts[i]|=1U<<j;ds[i][j]=a.sig[i]*b.sig[j];}if(!opts[i])return;}
 if(nb!=kc)return;
 for(int j=0;j<b.k;j++){if(abs(del[b.nmask[j]])==1)continue;bool fo=false;for(int t=0;t<kc;t++)if(deg(opts[ord[t]],j)){fo=true;break;}if(!fo)return;}
 sort(ord,ord+kc,[&](int p,int q){return pop(opts[p])<pop(opts[q]);});stats[3]++;prep(a,false);prep(b,true);rec(0);}
};

void phase(){SA=boards(0);SB=boards(1);cerr<<"side "<<SA.size()<<" "<<SB.size()<<" eq "<<hn<<endl;
 unordered_map<string,vector<int>> ba,bb;for(int i=0;i<(int)SA.size();i++)ba[key(0,SA[i])].push_back(i);for(int i=0;i<(int)SB.size();i++)bb[key(1,SB[i])].push_back(i);
 for(auto s:SA)wa.push_back(weights(0,s));for(auto s:SB)wb.push_back(weights(1,s));int k0=0;for(int ha:{0,2})for(int hb:{1,3}){int v=((ha==0&&hb==1)||(ha==2&&hb==3))?2:-2;for(int i=0;i<6;i++)v-=signs[ha][i]*signs[hb][i];globalWant[k0++]=v;}
 long long sg=0; for(auto& [k,as]:ba)if(bb.count(k))sg+=(long long)as.size()*bb[k].size();cerr<<"signed anchors "<<sg<<" buckets "<<ba.size()<<" "<<bb.size()<<" common ";int co=0;for(auto& [k,as]:ba)if(bb.count(k))co++;cerr<<co<<endl;Glue g;for(auto& [k,as]:ba)if(bb.count(k)){auto &bs=bb[k];for(int a:as)for(int b:bs){stats[0]++;if(!histok(a,b))continue;stats[2]++;g.solve(SA[a],SB[b]);}}
 for(int i=0;i<9;i++)cerr<<" "<<stats[i];cerr<<" hist "<<hc.size()<<endl;
}
int main(int argc,char**argv){assert(argc==2);ios::sync_with_stdio(false);readin();assert(cin);setup();phase();const char* k=argv[1];if(!strcmp(k,"33")){assert(stats[0]==1302800 && stats[4]==17393 && stats[7]==256 && !stats[8]);}else if(!strcmp(k,"03")){assert(stats[0]==4475240 && stats[4]==371417 && stats[7]==22400 && !stats[8]);}else{assert(!strcmp(k,"00") && stats[8]>0);return 0;}cout<<"PASS "<<k<<" eliminated"<<endl;}

