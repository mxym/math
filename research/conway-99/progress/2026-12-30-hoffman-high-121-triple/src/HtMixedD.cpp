#include <bits/stdc++.h>
using namespace std;
using W=array<signed char,99>;using B=__uint128_t;int bc(int a){return __builtin_popcount(a);}int bct(B x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);} B bit(int i){return B(1)<<i;}
int n,prim2,baseid,sz[128],cap[7][7],X[7],p0,p1,rc0,rc1,cm=7,codes[99],large[40],nl;unsigned long long leaves=0,ans=0,limit=0;long long hist[22]={};bool early=false,detail=true;set<string> uniqueD;ofstream outs("HtMixDisk.txt");
void saveD(B p,B q){string v;for(int i=0;i<99;i++)v+=char(codes[i]+128*!!(p&bit(i)));string w;for(int i=0;i<99;i++)w+=char(!!(q&bit(i)));vector<int> ord(99);iota(ord.begin(),ord.end(),0);sort(ord.begin()+n,ord.end(),[&](int i,int j){return make_pair((unsigned char)v[i],(unsigned char)w[i])<make_pair((unsigned char)v[j],(unsigned char)w[j]);});string key;for(int i:ord){key+=v[i];key+=w[i];}if(!uniqueD.insert(key).second)return;
outs<<baseid<<" "<<n;for(auto i:ord)outs<<" "<<(unsigned(codes[i])|(unsigned(!!(p&bit(i)))<<7)|(unsigned(!!(q&bit(i)))<<8));outs<<endl;
}
int sq(int x){return x*x;}
struct words{int strong,root;vector<B>neglist;B pos;int cnt=0;
void build(int p,int r,const B*inc){root=r;strong=p;pos=0;for(int a=0;a<n;a++)if(p>>a&1)pos|=bit(a);
 B fixed=0;vector<B> amb; for(int aa=0;aa<n;aa++)if(p>>aa&1) for(int bb=aa+1;bb<n;bb++)if(p>>bb&1){B both=inc[aa]&inc[bb];if(!((1<<aa|1<<bb)&r)){if(bct(both)!=2)abort();amb.push_back(both);}else fixed|=both;}
 if(amb.size()!=3)abort();neglist.clear();for(int a=0;a<8;a++){B ee=fixed;for(int j=0;j<3;j++){auto v=amb[j],l=v&(-v);ee|=(a>>j&1)?v^l:l;}if(bct(ee)!=16||(pos&ee))abort();neglist.push_back(ee);}
}};
struct Field{B p,m;};long long dot(const Field&f,const Field&g){return bct(f.p&g.p)+bct(f.m&g.m)-bct(f.p&g.m)-bct(f.m&g.p);}
bool shortok(const Field&x,const Field&y){int nn=42-2*dot(x,y);bool du=(x.p&y.m)||(x.m&y.p);return (nn>=14&&nn!=16&&nn!=20&&nn!=24&&(nn!=26||du)&&(nn>24||!du));}
void doit(){
 ++leaves;B inc[7]={};int index=0;auto add=[&](int w){codes[index]=w;for(int i=0;i<n;i++)if(w>>i&1)inc[i]|=bit(index);index++;};
 for(int i=0;i<n;i++)add(X[i]);for(int k=1;k<(1<<n);k++)for(int i=0;i<sz[k];i++)add(k);while(index<99)add(0);if(index!=99)abort();
 words g[2];g[0].build(p0,rc0,inc);g[1].build(p1,rc1,inc);array<vector<pair<Field,Field>>,2> l;for(int ij=0;ij<2;ij++){auto&s=g[ij];B pp=s.pos;int a=__builtin_ctz(s.root),b=__builtin_ctz(s.root^(1<<a));for(B m:s.neglist){bool ok=true;Field f{pp,m},v{0,0};for(int i=0;i<n&&ok;i++){int val=(f.p&bit(i)?1:(f.m&bit(i)?-1:0));if(i<3&&val!=1){ok=false;break;}
 int np=bct(inc[i]&f.p),nm=bct(inc[i]&m);if(nm!=np+2+4*val||(val==-1&&np!=2)||(val==0&&(np>2||(np>1&&(X[i]&s.root))))){ok=false;break;}}
 if(!ok)continue;B rs=bit(a)|bit(b);v.p=rs|(m&~(inc[a]|inc[b]));v.m=(pp&~rs)|((inc[a]^inc[b])&~(m|rs))|(inc[a]&inc[b]);if(bct(v.p)!=5||bct(v.m)!=16||(v.p&v.m))abort();
 for(int i=0;i<n&&ok;i++){int val=(v.p&bit(i)?1:(v.m&bit(i)?-1:0));int np=bct(inc[i]&v.p),nm=bct(inc[i]&v.m);if(nm!=np+2+4*val||(val==-1&&np!=2)||(val==0&&(np>2||(np>1&&(X[i]&s.root)))))ok=false;}
 if(ok)l[ij].push_back({f,v});}}
 bool good=false;for(auto [y,yr]:l[0])for(auto [z,zr]:l[1]){
  if(!shortok(y,z)||!shortok(yr,z)||!shortok(y,zr)||!shortok(yr,zr))continue;
  int j=dot(y,z);int H=15+2*j;if(H<21||j<0||j>21)continue;
  // D_T-y-z has same values on T as a high 121, but would see only two missed T-pair cap slots instead of five negatives when H=21.
  if(j==3)continue;
  hist[j]++;good=true;saveD(y.m,z.m);
 }
 if(good)ans++;if(limit&&leaves>=limit)early=true;
}
void enumerate(int k){
 if(early)return;if(k==nl){
 int deg[7]={};for(int m=1;m<(1<<n);m++)if(bc(m)>=3&&sz[m])for(int a=0;a<n;a++)if(m>>a&1)deg[a]+=sz[m];
 for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){int m=1<<a|1<<b;sz[m]=cap[a][b];deg[a]+=sz[m];deg[b]+=sz[m];}
 for(int a=0;a<n;a++){sz[1<<a]=14-bc(X[a])-deg[a];if(sz[1<<a]<0)return;}
 doit();return;}
 int m=large[k],lim=2;for(int a=0;a<n;a++)if(m>>a&1)for(int b=a+1;b<n;b++)if(m>>b&1)lim=min(lim,cap[a][b]);
 for(int j=0;j<=lim;j++){sz[m]=j;enumerate(k+1);if(early)return;for(int a=0;a<n;a++)if(m>>a&1)for(int b=a+1;b<n;b++)if(m>>b&1)cap[a][b]--;}
 for(int a=0;a<n;a++)if(m>>a&1)for(int b=a+1;b<n;b++)if(m>>b&1)cap[a][b]+=lim+1;sz[m]=0;
}
int main(int argc,char**argv){int only=argc>1?atoi(argv[1]):-1;if(argc>2)limit=atoll(argv[2]);
 for(int size:{6,7})for(int bs=0;bs<(size==6?2:16);bs++){int key=100*size+bs;if(only>=0&&key!=only)continue;
 uniqueD.clear();baseid=key;n=size;memset(X,0,sizeof X);auto E=[](int i,int j){X[i]|=1<<j;X[j]|=1<<i;};E(0,3);E(1,5);int ts=n==6?4:6;
 if(bs&1)E(3,5);if(bs&2)E(3,6);if(bs&4)E(4,5);if(bs&8)E(4,6);
 p0=31;p1=7|32|(1<<ts);rc0=1|8;rc1=2|32;bool ok=true;memset(sz,0,sizeof sz);
 for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){cap[a][b]=2-((X[a]>>b)&1)-bc(X[a]&X[b]);if(cap[a][b]<0)ok=false;}for(int a=0;a<n;a++)if(bc(X[a]&p0)>2||bc(X[a]&p1)>2)ok=false;if(!ok){cout<<key<<" invalid base"<<endl;continue;}
 nl=0;for(int m=1;m<(1<<n);m++)if(bc(m)>=3&&bc(m&p0)<=2&&bc(m&p1)<=2)large[nl++]=m;
 sort(large,large+nl,[](int a,int b){return bc(a)>bc(b);});leaves=ans=0;early=false;memset(hist,0,sizeof hist);enumerate(0);cout<<key<<" leaves="<<leaves<<" good="<<ans<<" distinct="<<uniqueD.size()<<" j";for(int j=0;j<22;j++)if(hist[j])cout<<" "<<j<<":"<<hist[j];cout<<endl;
 }}
