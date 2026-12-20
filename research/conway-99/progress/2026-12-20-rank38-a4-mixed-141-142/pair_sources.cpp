#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pop(U w){return __builtin_popcountll(w);}const int NB=32;
struct Bits{array<U,NB>b{};};int pc(const Bits&x){int c=0;for(auto z:x.b)c+=pop(z);return c;}
int N,nh,sg,k,bd,oldE,oo[36],D[36],use[36],target[36],Q[36][36],W[36][36],pairs[36][36],sel[8];struct Word{array<int,6>x;U m;int s;};vector<Word>A;vector<int>opts;vector<Bits>ban;Bits axis[36];long long nodes[9],hits;
void rec(int t,Bits bs,int cost){
 nodes[t]++;int left=k-t;if(!left){for(int a=0;a<36;a++)if(use[a]<target[a])return;hits++;for(int i=0;i<k;i++)printf("%d ",sel[i]);putchar('\n');return;}
 int total=0,rs[36],sz=0;U fill=0;for(int a=0;a<36;a++){int n=target[a]-use[a];if(n<1)continue;if(n>left)return;total+=n;rs[sz++]=a;fill|=1ULL<<a;if(n==left)for(int u=0;u<NB;u++)bs.b[u]&=axis[a].b[u];}
 if(total>6*left||pc(bs)<left)return;
 if(t>=2)for(int i=0;i<sz;i++)for(int j=0;j<i;j++){int x=rs[j],y=rs[i];if(target[x]-use[x]+target[y]-use[y]>left+Q[x][y]-pairs[x][y])return;}
 int ax=-1,sh=99999,need=0;for(int i=0;i<sz;i++){int x=rs[i],n=0,r=target[x]-use[x];for(int u=0;u<NB;u++)n+=pop(bs.b[u]&axis[x].b[u]);if(n<r)return;if(n-r<sh){sh=n-r;need=r;ax=x;}}
 Bits rest=bs;int zcount=sh+need;for(int u=0;u<NB;u++)for(U w=bs.b[u]&(ax<0?~0ULL:axis[ax].b[u]);w;w&=w-1){if(ax>=0&&zcount--<need)return;
 int i=__builtin_ctzll(w),ii=64*u+i,x=opts[ii];rest.b[u]&=~(1ULL<<i);auto&v=A[x];if(pop(v.m&fill)<total-6*(left-1))continue;
 int xc=cost;bool ok=true;for(int a:v.x){xc+=oo[a]==sg;for(int b:v.x)if(a<b&&pairs[a][b]>=Q[a][b])ok=false;}if(!ok||xc>bd)continue;Bits nb;for(int h=0;h<NB;h++)nb.b[h]=rest.b[h]&~ban[ii].b[h];
 for(int a:v.x){use[a]++;for(int b:v.x)if(a<b)++pairs[a][b];}sel[t]=x;rec(t+1,nb,xc);
 for(int a:v.x){--use[a];for(int b:v.x)if(a<b)--pairs[a][b];}
 }}
int main(int argc,char**argv){sg=atoi(argv[2]);assert(sg==1||sg==-1);k=atoi(argv[3]);int m=atoi(argv[4]);bd=10000;FILE*in=fopen(argv[1],"r");assert(in&&fscanf(in,"%d%d",&N,&nh)==2);for(int&x:D)assert(fscanf(in,"%d",&x)==1);for(int&x:oo)assert(fscanf(in,"%d",&x)==1);A.resize(N);for(auto&v:A)assert(fscanf(in,"%d",&v.s)==1);int z;
 for(int i=0;i<36;i++)assert(fscanf(in,"%d",&z)==1);for(auto&v:A)for(int &a:v.x){assert(fscanf(in,"%d",&a)==1);v.m|=1ull<<a;}for(auto&r:Q)for(int&v:r)assert(fscanf(in,"%d",&v)==1);for(auto&r:W)for(int&v:r)assert(fscanf(in,"%d",&v)==1);for(int a=0;a<36;a++){for(int b=0;b<a;b++)oldE+=(oo[a]==sg&&oo[b]==sg&&W[a][b]);target[a]=max(0,D[a]*sg);}
 for(int i=0;i<N;i++)if(A[i].s==sg){int off=4;for(int a:A[i].x)off+=sg*oo[a];if(off>=-(k-1)&&off<=k)opts.push_back(i);}assert(opts.size()<=NB*64);ban.resize(opts.size());Bits bs;for(int i=0;i<(int)opts.size();i++){auto&v=A[opts[i]];bs.b[i/64]|=1ull<<(i%64);for(int a:v.x)axis[a].b[i/64]|=1ull<<(i%64);for(int j=0;j<(int)opts.size();j++)if(pop(A[opts[j]].m&v.m)>2)ban[i].b[j/64]|=1ull<<(j%64);}

 if(argc>5){ifstream pr(argv[5]);map<pair<int,int>,int> bad;int a,b,e,s,t,v;unsigned long long mask;
 while(pr>>a>>b>>e>>s>>t>>v>>mask)bad[{a,b}]|=1<<e;
 long long blocked=0;for(int i=0;i<(int)opts.size();i++)for(int j=0;j<i;j++){
 int a=opts[j],b=opts[i];auto&x=A[a];auto&y=A[b];int ov=pop(x.m&y.m),possible=ov<=2?1:0;
 bool validpair=true;for(int u:x.x)for(int v:x.x)if(u<v&&(y.m>>u&1)&&(y.m>>v&1)&&Q[u][v]<2)validpair=false;
 if(ov<=1){bool can=true;for(int u:x.x){int nb=2-int(y.m>>u&1);for(int v:y.x)nb-=W[u][v];if(!nb)can=false;}for(int u:y.x){int nb=2-int(x.m>>u&1);for(int v:x.x)nb-=W[u][v];if(!nb)can=false;}if(can)possible|=2;}
 auto it=bad.find({a,b});if(it!=bad.end())possible&=~it->second;
 if(!validpair||!possible){ban[i].b[j/64]|=1ULL<<(j%64);ban[j].b[i/64]|=1ULL<<(i%64);blocked++;}
 }cerr<<"pair-blocked "<<blocked<<" of "<<opts.size()<<" source words\n";}
 rec(0,bs,oldE);fprintf(stderr,"source %d sign=%d k=%d signedold=%d budget=%d solutions=%lld nodes",N,sg,k,oldE,bd,hits);for(int i=0;i<=k;i++)fprintf(stderr," %lld",nodes[i]);fputc('\n',stderr);}
