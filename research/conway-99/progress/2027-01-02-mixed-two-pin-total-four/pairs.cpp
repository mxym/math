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
struct Test{array<int,14> t,u;int cnt[89]{},req[89]{},se[4]{},ct[4]{},ids[14]{},tar[14]{},z=0,last=-1;vector<pair<int,int>> pool[4];
 bool board(){int a[14],b[14],n=24;U gg[64]{},K[64]{},s[4]{},ms[64]{};for(int i=0;i<16;i++)gg[i]=D[i];for(int i=16;i<24;i++)ms[i]=H[i-16];for(int i=0;i<14;i++){a[i]=t[i]<24?t[i]:n++;if(a[i]>=24)ms[a[i]]=actual[t[i]];}
 for(int i=0;i<14;i++){b[i]=ids[i]>=0?a[ids[i]]:u[i]<24?u[i]:n++;if(b[i]>=24)ms[b[i]]=actual[u[i]];}for(int i=16;i<n;i++){gg[i]=ms[i];for(U q=ms[i];q;q&=q-1)gg[__builtin_ctzll(q)]|=bit(i);}
 for(int f=0;f<2;f++){int*aa=f?b:a;for(int i=0;i<14;i++){s[2*f+(i>=7)]|=bit(aa[i]);for(int j=0;j<14;j++)if(F[i]>>j&1)gg[aa[i]]|=bit(aa[j]);}}
 for(int i=16;i<n;i++)if((gg[i]&65535)!=ms[i]||(i<24&&(gg[i]&0xff0000)))return false;
 for(int f=0;f<2;f++){int*aa=f?b:a;U S=s[2*f]|s[2*f+1];for(int i=0;i<14;i++)if(pc(gg[aa[i]]&S)!=4)return false;
  for(int i=0;i<n;i++)if(!(S>>i&1)&&(pc(gg[i]&s[2*f])>1||pc(gg[i]&s[2*f+1])>1))return false;}
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(gg[i]&gg[j])>2-int(gg[i]>>j&1))return false;
 if(depth){for(int i=0;i<n;i++)K[i]=i<16?bit(n)-1:i<24?0xffffff:65535;for(int f=0;f<2;f++){U S=s[2*f]|s[2*f+1];for(int i=0;i<n;i++)if(S>>i&1)K[i]|=S;}
 int v=z==0?0:z<=4?1:z<=6?2:4;int Z[4]{0,v,v,0};if(!possible(n,gg,K,s,2,Z))return false;}
 return true;}
 bool dfs(int c,int start){if(c==4){for(int j=0;j<89;j++)if(req[j]>0)return false;return board();}
  if(ct[c]==types[z][c])return dfs(c+1,0);for(int l=start;l<int(pool[c].size());l++){auto [i,j]=pool[c][l];if(ids[j]!=-1||tar[i]!=-1)continue;
   bool ok=true;for(int y=0;y<14;y++)if(ids[y]>=0&&((F[i]>>ids[y]&1)!=(F[j]>>y&1))){ok=false;break;}if(!ok)continue;
   ids[j]=i;tar[i]=j;ct[c]++;req[t[i]]--;bool res=dfs(c,l+1);req[t[i]]++;ct[c]--;tar[i]=ids[j]=-1;if(res)return true;}return false;}
 int go(int m,array<int,14>A,array<int,14>B){t=A;u=B;fill(ids,ids+14,-1);fill(tar,tar+14,-1);for(auto&x:pool)x.clear();fill(cnt,cnt+89,0);int r=0;for(auto i:A)cnt[i]++;for(auto i:B)cnt[i]++;int need=0;for(int j=0;j<89;j++)need+=max(0,req[j]=cnt[j]-cap[j]);
 for(int i=0;i<14;i++)for(int j=0;j<14;j++)if(A[i]==B[j])pool[2*(i>=7)+(j>=7)].emplace_back(i,j);
 for(z=0;z<9;z++)if(m>>z&1&&accumulate(types[z],types[z]+4,0)>=need){bool ok=true;for(int j=0;j<4;j++)if(pool[j].size()<size_t(types[z][j]))ok=false;if(ok&&dfs(0,0))r|=1<<z;}return r;}};
int main(int argc,char**argv){depth=argc>1?atoi(argv[1]):0;set<array<int,3>> sel;if(argc>2){ifstream f(argv[2]);int h,i,j;while(f>>h>>i>>j)sel.insert({h,i,j});}int L=argc>4?atoi(argv[2]):-1,RH=argc>3?atoi(argv[3]):2000;
 int d[8]={43,86,89,101,149,172,178,202};for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(d[i]>>j&1){D[i]|=1<<(j+8);D[j+8]|=1<<i;}
 for(int i=0;i<7;i++)for(int t:{0,1,2,4}){int j=(i+t)%7+7;F[i]|=1<<j;F[j]|=1<<i;}
 int nh;cin>>nh;for(int g=0;g<nh;g++){int h,n;cin>>h>>n;one=0;fill(cap,cap+24,1);cap[88]=11;actual[88]=0;for(int &s:H)cin>>s;for(int i=0;i<64;i++){cin>>cap[24+i];if(cap[24+i]==1)one|=bit(i);actual[24+i]=1<<(i/8)|1<<(8+i%8);}
 R.assign(n,{});for(auto&r:R){int nt;cin>>nt>>r.x>>r.y>>r.p>>r.m>>r.w>>r.a[0]>>r.b[0]>>r.a[1]>>r.b[1];r.ts.resize(nt);for(auto&t:r.ts)for(int&v:t){cin>>v;v=encode(v);}r.s[0]=bit(r.x)|bit(r.y)|U(r.p)<<16;r.s[1]=U(r.m)<<16;r.blind[0]=3+pc(r.p);r.blind[1]=pc(r.m)-3;}
 if(!sel.empty()&&none_of(sel.begin(),sel.end(),[&](auto t){return t[0]==h;}))continue;Test obj;cout<<"HOST "<<h<<" "<<n<<"\n";for(int i=0;i<n;i++)for(int j=0;j<i;j++){if(!sel.empty()&&!sel.count({h,i,j}))continue;auto&f=R[i];auto&g=R[j];int tar=typem(f,g),got=0;
  for(auto &a:f.ts){if(got==tar)break;for(auto &b:g.ts){if(got==tar)break;got|=obj.go(tar&~got,a,b);}}
  if(got)cout<<i<<" "<<j<<" "<<got<<"\n";}
 cout<<"END "<<h<<"\n"<<flush;}}
