
#include<bits/stdc++.h>
using namespace std;extern "C" int start28(uint64_t const*,uint64_t,uint64_t);extern "C" int allow28(uint64_t);extern "C" int filt(int,uint64_t const*,uint64_t,uint64_t,uint64_t,long long*);long long global[14]{},calls;namespace twopins{using V=uint32_t;int pc(V v){return __builtin_popcount(v);}int lo(V v){return __builtin_ctz(v);}V bt(int i){return 1U<<i;}
struct Scan{
 array<V,16>D;array<V,14>F;int x,y;V X,Y,P,E,Bright;vector<V> HH,masks;
 map<V,int>cap;array<int,7> ord;array<V,7> N{},pos{};array<vector<V>,7> opt;long long cnt[8]{};
 void set(int a,int b,array<V,16>g,array<V,14>s,vector<V>h){x=a;y=b;D=g;F=s;HH=h;X=bt(x);Y=bt(y);P=X|Y;E=65535^P;Bright=D[x]|D[y];masks.clear();cap.clear();
  for(int a=0;a<8;a++)for(int b=8;b<16;b++)cap[bt(a)|bt(b)]=2-int(D[a]>>b&1);
  for(V m:h){++cap[m];for(V a=m&255;a;a&=a-1)for(V b=m&65280;b;b&=b-1)--cap[(a&-a)|(b&-b)];}cap[0]=11;
  for(auto [m,v]:cap)if(v)masks.push_back(m);
  for(int j=0;j<7;j++){
   V p=((F[j+7]&1)?X:0)|((F[j+7]&2)?Y:0);opt[j].clear();ord[j]=j;
   for(V m:masks)if((m&P)==p)opt[j].push_back(m);
  }sort(ord.begin(),ord.end(),[&](int a,int b){return opt[a].size()<opt[b].size();});}
 void complete(){
  V G[28]{};for(int u=0;u<16;u++)G[u]=D[u];int ids[14];ids[0]=x;ids[1]=y;for(int i=2;i<14;i++)ids[i]=14+i;
  auto edge=[&](int i,int j){G[i]|=bt(j);G[j]|=bt(i);};
  for(int j=2;j<14;j++){int u=ids[j];V m=j>=7?N[j-7]:pos[j];for(V q=m;q;q&=q-1)edge(u,lo(q));}
  for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(F[i]>>j&1)edge(ids[i],ids[j]);V hi=0,f=P|(bt(28)-bt(16)),wd=0;
  for(int i=16;i<28;i++)if(pc(G[i]&65535)==4)hi|=bt(i);
  for(int i=0;i<16;i++)if(!(f&bt(i))&&!(G[i]&f))wd|=bt(i);
  for(V a=hi;a;a&=a-1)if(G[lo(a)]&hi)return;for(V a=wd;a;a&=a-1)if(G[lo(a)]&wd)return;
  cnt[4]++;
  for(int i=0;i<28;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])>2-int(G[i]>>j&1))return;
  
    cnt[5]++;int e[2]{};for(int k=0;k<2;k++){int pin=k?y:x;V R=0;for(int i=0;i<28;i++){int z=3*(pin==i)-int(G[pin]>>i&1);int f=(i==x||i==y||(16<=i&&i<=20))?1:i>=21?-1:0,d=i<8?1:i<16?-1:0;z-=f+(k?-1:1)*d;if(z==1)R|=bt(i);}assert(pc(R)==7);for(V z=R;z;z&=z-1)e[k]+=pc(R&G[lo(z)]);e[k]/=2;}
    if(getenv("BOTH") ? min(e[0],e[1])==0 : max(e[0],e[1])<2)return;
    static const int perms[][14]={{0,1,2,3,4,5,6,7,8,9,10,11,12,13},{0,1,4,3,2,6,5,7,9,8,12,11,10,13},{0,1,5,3,6,2,4,11,8,9,12,7,10,13},{0,1,6,3,5,4,2,11,9,8,10,7,12,13}};array<V,14> ft;ft[0]=65536+x;ft[1]=65536+y;for(int i=2;i<14;i++)ft[i]=(i<7?pos[i]:N[i-7]);
    for(auto &p:perms){array<V,14> tt;for(int i=0;i<14;i++)tt[p[i]]=ft[i];if(tt<ft)return;}
    cnt[6]++;
    ::U Ugraph[60]{},known[60]{},Fsig[2]{};int remap[14];remap[0]=x;remap[1]=y;
    for(int i=0;i<16;i++){Ugraph[i]=D[i];known[i]=(1u<<24)-1;}
    for(int i=0;i<8;i++){Ugraph[i+16]=HH[i];known[i+16]=(1u<<24)-1;for(V t=HH[i];t;t&=t-1)Ugraph[lo(t)]|=::U(1)<<(16+i);}
    int n=24;for(int i=2;i<14;i++){V m=ft[i];auto it=find(HH.begin(),HH.end(),m);int u=(it==HH.end()?n++:16+int(it-HH.begin()));remap[i]=u;
      for(int j=0;j<16;j++){known[u]|=::U(1)<<j;known[j]|=::U(1)<<u;if(m>>j&1){Ugraph[u]|=::U(1)<<j;Ugraph[j]|=::U(1)<<u;}}}
    for(int i=0;i<14;i++){Fsig[i>=7]|=::U(1)<<remap[i];for(int j=0;j<14;j++){int u=remap[i],v=remap[j];bool edge=F[i]>>j&1;if((known[u]>>v&1)&&bool(Ugraph[u]>>v&1)!=edge)return;known[u]|=::U(1)<<v;if(edge)Ugraph[u]|=::U(1)<<v;}}
    int Z[1]{0};if(!possible(n,Ugraph,known,Fsig,1,Z))return;cnt[7]++;
        int n2=28;using W=uint64_t;W base[45]{},dam=65535,fh=0,wb=0,posf=0,negf=0;for(int i=0;i<28;i++)base[i]=G[i];for(int i=0;i<7;i++){posf|=W(1)<<ids[i];negf|=W(1)<<ids[7+i];}W fs=posf|negf;
    for(int j=0;j<16;j++)if(!(W(1)<<j&fs)&&!(base[j]&fs))wb|=W(1)<<j;if(::bc(wb)!=2)return;int wf=0;for(int j=7;j<14;j++)wf+=!ft[j];if(wf>1)return;
    if(!::start28(base,posf,negf))return;vector<vector<W>> rows;for(V m:HH){int i=2;for(;i<14;i++)if(ft[i]==m)break;if(i<14){fh|=W(1)<<ids[i];continue;}int u=n2++;fh|=W(1)<<u;base[u]=m;for(V b=m;b;b&=b-1)base[lo(b)]|=W(1)<<u;}
    for(int u=28;u<n2;u++){W b=base[u];vector<W> o;if(!(b&(fs|wb))&&::allow28(b))o.push_back(0);for(W a=posf;a;a&=a-1)for(W z=negf;z;z&=z-1){W m=(a&-a)|(z&-z);if((m&dam)!=(b&fs)||m&fh)continue;W v=b|m;bool ok=true;for(int j=0;j<28;j++)if(::bc(base[j]&v)>2-int(v>>j&1))ok=false;if(ok&&::allow28(v))o.push_back(m);}if(o.empty())return;rows.push_back(o);}
    static long long gg[14]{};auto ext=[&](auto&&self,int u,int nw)->void{if(nw>2-wf||nw+n2-u<1)return;if(u==n2){long long cost[3]{};int z=::filt(n2,base,posf,negf,fh,cost);++gg[z];if(z==0&&emit){printf("LAST %d %d %d %d",host,x,y,n2);for(int i=0;i<n2;i++)printf(" %llu",(unsigned long long)base[i]);puts("");fflush(stdout);}return;}
      W prev=base[u];for(auto m:rows[u-28]){base[u]=prev|m;W add=m&~dam;for(W b=add;b;b&=b-1)base[::lo(b)]|=W(1)<<u;bool ok=true;for(int i=0;i<n2&&ok;i++)for(int j=0;j<i;j++)if(::bc(base[i]&base[j])>2-int(base[i]>>j&1)){ok=false;break;}if(ok)self(self,u+1,nw+!m);for(W b=add;b;b&=b-1)base[::lo(b)]^=W(1)<<u;}
      base[u]=prev;};ext(ext,28,0);if(++calls%500==0)fprintf(stderr,"Step %lld %lld %.12s\n",calls,gg[0],"geometry");copy(gg,gg+14,global);


 }
 int host;bool emit=false;
 void plus(int i,V unused){
  if(i==7){if(unused)return;cnt[3]++;complete();return;}
  for(V v:masks)if(!(v&~unused)&&cap[v]>0){
   bool ok=true;
   for(int r=0;r<16;r++){
    int co=pc((D[r]&v));for(int j=0;j<7;j++)if((F[i]>>(7+j)&1)&&(N[j]>>r&1))co++;
    if(co>2-int(v>>r&1)){ok=false;break;}}
   if(!ok)continue;
   pos[i]=v;--cap[v];plus(i+1,unused^v);++cap[v];}
 }
 void neg(int ii,V taken){
  if(ii==7){if((taken&Bright)!=Bright)return;V absent=E&~taken;int a=pc(absent&255),b=pc(absent&65280);
   if(a!=1||b!=1)return;cnt[0]++;if(a&&D[lo(absent&255)]&absent)return;
   cnt[1]++;plus(2,taken&~Bright);return;}
  int j=ord[ii];for(V v:opt[j])if(cap[v]&&!(v&taken)){
   bool ok=true;
   for(int r=0;r<16;r++){int co=pc(D[r]&v);if(co>2-int(v>>r&1)){ok=false;break;}}
   if(ok){N[j]=v;--cap[v];neg(ii+1,taken|(v&E));++cap[v];}}
 }
};
}
int main(int argc,char**argv){using namespace twopins;Scan s;array<V,16>d;array<V,14>f;for(auto &x:d)cin>>x;for(auto &x:f)cin>>x;int n;cin>>n;for(int z=0;z<n;z++){int h,x,y;cin>>h>>x>>y;vector<V>H(8);for(auto&m:H)cin>>m;s.host=h;s.emit=argc>1;s.set(x,y,d,f,H);s.neg(0,0);}fprintf(stderr,"CENSUS");for(auto v:global)fprintf(stderr," %lld",v);fprintf(stderr,"\n");fprintf(stderr,"RESULT %d",n);for(long long v:s.cnt)fprintf(stderr," %lld",v);fprintf(stderr,"\n");}
