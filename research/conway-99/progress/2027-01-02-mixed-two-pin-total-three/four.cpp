#include<bits/stdc++.h>
using namespace std;using U=uint64_t;constexpr int lim=100;
int pc(U t){return __builtin_popcountll(t);}U bit(int i){return U(1)<<i;}
int H[8],D[16],F[14],CA[64],cap[101],actual[101];U one=0;
int encode(int m){if(m<0)return -1-m; if(m==0)return 88;for(int i=0;i<8;i++)if(m==H[i])return 16+i;int a=__builtin_ctz(m&255),b=__builtin_ctz(m>>8);return 24+8*a+b;}
struct Rec{int x,y,p,m,w;U a[2],b[2],s[2];int blind[2];vector<array<int,14>>ts;};vector<Rec>R;
int types[9][4]={{1,1,1,1},{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1},{1,0,0,1},{0,1,1,0},{2,0,0,2},{0,2,2,0}};
long long stats[8]{};
int typem(Rec&f,Rec&g){int mask=511;
 for(int k=0;k<2;k++)for(int l=0;l<2;l++){int v=pc(f.s[k]&g.s[l]),low=v+pc(f.a[k]&g.a[l]&one)+pc((f.b[k]&g.a[l])|(f.a[k]&g.b[l]))+pc(f.b[k]&g.b[l]);int up=v+pc(f.a[k]&g.a[l])+pc(f.b[k]&g.b[l])+min(f.blind[k],g.blind[l]);for(int i=0;i<9;i++)if(types[i][2*k+l]<low||types[i][2*k+l]>up)mask&=~(1<<i);}
 return mask;}
extern "C" int possible(int,U*,U*,const U*,int,const int*);
int depth=0;
struct Align{array<int,14> ids; int z;}; vector<Align> aa; struct Test{array<int,14> t,u;int cnt[89]{},req[89]{},se[4]{},ct[4]{},ids[14]{},tar[14]{},z=0,last=-1;vector<pair<int,int>> pool[4];
 bool board(){int a[14],b[14],n=24;U gg[64]{},K[64]{},s[4]{},ms[64]{};for(int i=0;i<16;i++)gg[i]=D[i];for(int i=16;i<24;i++)ms[i]=H[i-16];for(int i=0;i<14;i++){a[i]=t[i]<24?t[i]:n++;if(a[i]>=24)ms[a[i]]=actual[t[i]];}
 for(int i=0;i<14;i++){b[i]=ids[i]>=0?a[ids[i]]:u[i]<24?u[i]:n++;if(b[i]>=24)ms[b[i]]=actual[u[i]];}for(int i=16;i<n;i++){gg[i]=ms[i];for(U q=ms[i];q;q&=q-1)gg[__builtin_ctzll(q)]|=bit(i);}
 for(int f=0;f<2;f++){int*aa=f?b:a;for(int i=0;i<14;i++){s[2*f+(i>=7)]|=bit(aa[i]);for(int j=0;j<14;j++)if(F[i]>>j&1)gg[aa[i]]|=bit(aa[j]);}}
 for(int i=16;i<n;i++)if((gg[i]&65535)!=ms[i]||(i<24&&(gg[i]&0xff0000)))return false;
 for(int f=0;f<2;f++){int*aa=f?b:a;U S=s[2*f]|s[2*f+1];for(int i=0;i<14;i++)if(pc(gg[aa[i]]&S)!=4)return false;
  for(int i=0;i<n;i++)if(!(S>>i&1)&&(pc(gg[i]&s[2*f])>1||pc(gg[i]&s[2*f+1])>1))return false;}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(gg[i]&gg[j])>2-int(gg[i]>>j&1))return false;
 if(depth){for(int i=0;i<n;i++)K[i]=i<16?bit(n)-1:i<24?0xffffff:65535;for(int f=0;f<2;f++){U S=s[2*f]|s[2*f+1];for(int i=0;i<n;i++)if(S>>i&1)K[i]|=S;}
 int v=z==0?0:z<=4?1:z<=6?2:4;int Z[4]{0,v,v,0};if(!possible(n,gg,K,s,2,Z))return false;}
 Align v;copy(ids,ids+14,v.ids.begin());v.z=z;aa.push_back(v);return false;}
 bool dfs(int c,int start){if(c==4){for(int j=0;j<89;j++)if(req[j]>0)return false;return board();}
  if(ct[c]==types[z][c])return dfs(c+1,0);for(int l=start;l<int(pool[c].size());l++){auto [i,j]=pool[c][l];if(ids[j]!=-1||tar[i]!=-1)continue;
   bool ok=true;for(int y=0;y<14;y++)if(ids[y]>=0&&((F[i]>>ids[y]&1)!=(F[j]>>y&1))){ok=false;break;}if(!ok)continue;
   ids[j]=i;tar[i]=j;ct[c]++;req[t[i]]--;bool res=dfs(c,l+1);req[t[i]]++;ct[c]--;tar[i]=ids[j]=-1;if(res)return true;}return false;}
 int go(int m,array<int,14>A,array<int,14>B){t=A;u=B;fill(ids,ids+14,-1);fill(tar,tar+14,-1);for(auto&x:pool)x.clear();fill(cnt,cnt+89,0);int r=0;for(auto i:A)cnt[i]++;for(auto i:B)cnt[i]++;int need=0;for(int j=0;j<89;j++)need+=max(0,req[j]=cnt[j]-cap[j]);
 for(int i=0;i<14;i++)for(int j=0;j<14;j++)if(A[i]==B[j])pool[2*(i>=7)+(j>=7)].emplace_back(i,j);
 for(z=0;z<9;z++)if(m>>z&1&&accumulate(types[z],types[z]+4,0)>=need){bool ok=true;for(int j=0;j<4;j++)if(pool[j].size()<size_t(types[z][j]))ok=false;if(ok&&dfs(0,0))r|=1<<z;}return r;}};

bool valid(const array<int,14>&t){
 int x=t[0],y=t[1];int e[2]{};for(int k=0;k<2;k++){int free=(k?255:65280)&~(D[k?y:x]|1<<(k?x:y));for(int j=7;j<14;j++)if(!(F[k]>>j&1)){int v=t[j];int m=v<24?H[v-16]:actual[v];e[k]+=pc(m&free);}}return min(e[0],e[1])==0&&max(e[0],e[1])<=1;}
int absv(int z){return z==0?0:z<=4?1:z<=6?2:4;}
using Key=array<int,4>; map<Key,vector<Align>> cache;
vector<Align> const& options(int a,int b,int i,int j){Key key{a,b,i,j};auto it=cache.find(key);if(it!=cache.end())return it->second;Test t;aa.clear();
 if(valid(R[a].ts[i])&&valid(R[b].ts[j]))t.go(510&typem(R[a],R[b]),R[a].ts[i],R[b].ts[j]);
 return cache.emplace(key,aa).first->second;}

bool dumpboard=false;int Q[5],NQ=4,ns,chosen[5];const Align*rel[5][5];
bool boardtest(int k){
 int ids[5][14]{},capuse[89]{},n=24,Z[25]{};U G[64]{},K[64]{},FS[10]{};
 for(int i=0;i<16;i++)G[i]=D[i];for(int i=0;i<8;i++)G[i+16]=H[i];
 for(int u=0;u<k;u++){auto &t=R[Q[u]].ts[chosen[u]];
 for(int j=0;j<14;j++){int v=t[j],at=(v<24?v:-1);
 for(int f=0;f<u;f++){int w=rel[f][u]->ids[j];if(w<0)continue;int target=ids[f][w];if(at>=0&&at!=target)return false;at=target;}
 if(at<0){if(++capuse[v]>cap[v])return false;at=n++;G[at]=actual[v];}
 ids[u][j]=at;FS[2*u+(j>=7)]|=bit(at);}
 for(int f=0;f<u;f++){Z[f*k+u]=Z[u*k+f]=absv(rel[f][u]->z);
 for(int j=0;j<14;j++)for(int J=0;J<14;J++)if((ids[u][j]==ids[f][J])!=(rel[f][u]->ids[j]==J))return false;}
 }
 if(n>=60){if(n>60)return true;} 
 for(int i=16;i<n;i++)for(U r=G[i];r;r&=r-1)G[__builtin_ctzll(r)]|=bit(i);
 for(int i=0;i<n;i++)K[i]=i<16?bit(n)-1:i<24?0xffffff:65535;
 for(int f=0;f<k;f++)for(int i=0;i<14;i++)for(int j=0;j<14;j++){int u=ids[f][i],v=ids[f][j],e=F[i]>>j&1;if((K[u]>>v&1)&&int(G[u]>>v&1)!=e)return false;K[u]|=bit(v);if(e)G[u]|=bit(v);}
 if(!possible(n,G,K,FS,k,Z))return false;
 if(dumpboard&&k==NQ){cout<<"B "<<n;for(int i=0;i<n;i++)cout<<" "<<G[i]<<" "<<K[i];for(int i=0;i<k;i++)for(int j=0;j<14;j++)cout<<" "<<ids[i][j];cout<<"\n";return false;}return true;
}
bool search(int r,int o=0){
 if(o==r&&r>=2&&!boardtest(r+1))return false;
 if(r==NQ-1&&o==r)return true;
 if(o==r){for(int v=0;v<int(R[Q[r+1]].ts.size());v++){chosen[r+1]=v;if(search(r+1,0))return true;}return false;}
 auto&res=options(Q[o],Q[r],chosen[o],chosen[r]);for(auto &z:res){rel[o][r]=&z;if(search(r,o+1))return true;}return false;
}
bool multi(array<int,5>q){for(int i=0;i<NQ;i++)Q[i]=q[i];
 // Put cheaper records first; the orientation of every cached pair is retained.
 sort(Q,Q+NQ,[](int i,int j){return make_pair(R[i].ts.size(),i)<make_pair(R[j].ts.size(),j);});
 for(int v=0;v<int(R[Q[0]].ts.size());v++){chosen[0]=v;if(search(0,0))return true;}return false;
}
int main(int argc,char**argv){depth=argc>1?atoi(argv[1]):0;int L=argc>2?atoi(argv[2]):-1,RH=argc>3?atoi(argv[3]):2000;
 int d[8]={43,86,89,101,149,172,178,202};for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(d[i]>>j&1){D[i]|=1<<(j+8);D[j+8]|=1<<i;}
 for(int i=0;i<7;i++)for(int t:{0,1,2,4}){int j=(i+t)%7+7;F[i]|=1<<j;F[j]|=1<<i;}
 dumpboard=(argc>3);NQ=argc>2?atoi(argv[2]):4;assert(NQ>=3&&NQ<=4);map<int,vector<array<int,5>>> trials;ifstream plans(argv[1]);int hh;while(plans>>hh){array<int,5> z{};for(int i=0;i<NQ;i++)plans>>z[i];trials[hh].push_back(z);}depth=1;int nh;cin>>nh;for(int g=0;g<nh;g++){int h,n;cin>>h>>n;one=0;fill(cap,cap+24,1);cap[88]=11;actual[88]=0;for(int &s:H)cin>>s;for(int i=0;i<64;i++){cin>>cap[24+i];if(cap[24+i]==1)one|=bit(i);actual[24+i]=1<<(i/8)|1<<(8+i%8);}
 R.assign(n,{});for(auto&r:R){int nt;cin>>nt>>r.x>>r.y>>r.p>>r.m>>r.w>>r.a[0]>>r.b[0]>>r.a[1]>>r.b[1];r.ts.resize(nt);for(auto&t:r.ts)for(int&v:t){cin>>v;v=encode(v);}r.s[0]=bit(r.x)|bit(r.y)|U(r.p)<<16;r.s[1]=U(r.m)<<16;r.blind[0]=3+pc(r.p);r.blind[1]=pc(r.m)-3;}
 for(auto q:trials[h]){int z=multi(q);cout<<h;for(int i=0;i<NQ;i++)cout<<" "<<q[i];cout<<" "<<z<<endl;}cache.clear();}}