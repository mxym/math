#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U m){return __builtin_popcountll(m);}const int hx[10]={3,12,5,5,10,10,9,9,6,6};struct Mom{int id,mode,hp[3],exc,l[8],dest[8];};
struct Perm{array<int,4>x;array<int,10>h;};
vector<Perm>perms(int mode){vector<Perm>gg;array<int,4>x={0,1,2,3};do{bool good=true;for(int i=0;i<4;i++)if(x[i^1]!=(x[i]^1))good=false;if(!good)continue;
 for(int s=0;s<16;s++){Perm z;z.x=x;for(int h=0;h<10;h++){int u=0;for(int i=0;i<4;i++)if(hx[h]>>i&1)u|=1<<x[i];int i=find(hx,hx+10,u)-hx;z.h[h]=i+(h<2?0:((h%2)^(s>>(i/2-1)&1)));}
  if(mode==1&&min(z.h[0],z.h[1])!=0)continue;
  if(mode==2&&!(min(z.h[2],z.h[4])==2&&max(z.h[2],z.h[4])==4))continue;gg.push_back(z);
 }}while(next_permutation(x.begin(),x.end()));return gg;}
vector<array<int,25>> gms[32];int cur; set<array<U,36>> canon;
void addcanon(const U*a){
 array<U,36>best;best.fill(~U(0));
 for(const auto& gm:gms[cur]){
  array<int,36>g;for(int i=0;i<17;i++)g[i]=gm[i];for(int i=0;i<8;i++)g[20+i]=gm[17+i];
  array<pair<int,int>,3>nm;for(int j=0;j<3;j++){int m=0;for(U w=(a[17+j]>>4)&1023;w;w&=w-1)m|=1<<(g[4+__builtin_ctzll(w)]-4);nm[j]={m,j};}sort(nm.begin(),nm.end());
  for(int j=0;j<3;j++)g[17+nm[j].second]=17+j;
  for(int j=0;j<8;j++){U u=a[28+j]&15;int x=__builtin_ctzll(u);int ai=(a[28+j]>>(20+x*2))&3;assert(ai==1||ai==2);g[28+j]=28+(g[20+x*2+(ai==2)]-20);}
  array<U,36>w;for(int j=0;j<36;j++){U m=0;for(U tt=a[j];tt;tt&=tt-1)m|=1ull<<g[__builtin_ctzll(tt)];w[g[j]]=m;}if(w<best)best=w;
 }canon.insert(best);
}
struct Board{
 U a[36]={};int need[8],right[8],xr[8];bool edge(int p,int q){U pm=1ull<<p,qm=1ull<<q;if(pc(a[p]&a[q])>1)return false;
  for(U w=a[q];w;w&=w-1){int v=__builtin_ctzll(w);if(pc(a[p]&a[v])>=2-int(a[p]>>v&1))return false;}
  for(U w=a[p];w;w&=w-1){int v=__builtin_ctzll(w);if(pc(a[q]&a[v])>=2-int(a[q]>>v&1))return false;}
  a[p]|=qm;a[q]|=pm;return true;
 }
 void erase(int p,int q){a[p]^=1ull<<q;a[q]^=1ull<<p;}
 bool init(const Mom&l,const Mom&r,const Perm&g,int who1,int who2){
  if(!edge(0,1)||!edge(2,3))abort();int md=l.mode;
  if(md==1)assert(edge(4,5));if(md==2)assert(edge(6,8));
  for(int h=0;h<10;h++)for(int x=0;x<4;x++)if(hx[h]>>x&1)if(!edge(h+4,x))return false;
  for(int side=0;side<2;side++){
   const Mom&u=side?r:l;int P=14+3*side,A=20+8*side;
   for(int j=0;j<3;j++)for(int h=0;h<10;h++)if(u.hp[j]>>h&1)if(!edge(P+j,4+(side?g.h[h]:h)))return false;
   for(int i=0;i<8;i++){int x=side?g.x[i/2]:i/2;if(side)xr[i]=x;
    if(!edge(x,A+i))return false;for(int p=0;p<3;p++)if(u.l[i]>>p&1)if(!edge(P+p,A+i))return false;
    if(u.dest[i]>=0&&!edge(4+(side?g.h[u.dest[i]]:u.dest[i]),A+i))return false;
   }
  }
  if(md==0){
   int lp=-1,rp=-1;for(int p=0;p<3;p++){if(pc(l.hp[p])==1)lp=p;if(pc(r.hp[p])==1)rp=p;}assert(lp>=0&&rp>=0);
   int x1=l.exc;int oppR=find(g.x.begin(),g.x.end(),x1)-g.x.begin();int x2=g.x[r.exc];
   if(!edge(14+lp,28+2*oppR+who1)||!edge(17+rp,20+2*x2+who2))return false;
  }
  for(int i=0;i<8;i++){need[i]=4+pc((a[20+i]>>17)&7)-pc(l.l[i]);right[i]=4+pc((a[28+i]>>14)&7)-pc(r.l[i]);}
  return true;
 }
 bool match(int bits){for(int a0=0;a0<8;a0++){
  int x=a0/2;int b=find(xr,xr+8,x)-xr;b+=((a0%2)^(bits>>x&1));if(!edge(20+a0,28+b))return false;
  need[a0]--;right[b]--;
 }return true;}
 long long complete=0,live=0;
 void search(int rem){if(!rem){for(int b:right)if(b)return;complete++;addcanon(a);return;}
  int best=INT_MAX,bi=-1;vector<int>sets;
  for(int i=0;i<8;i++)if(rem>>i&1){int nc=0;int mask=0;
   for(int b=0;b<8;b++)if(xr[b]!=i/2&&right[b]&&edge(20+i,28+b)){erase(20+i,28+b);mask|=1<<b;}
   vector<int>ss;for(int m=mask;;m=(m-1)&mask){if(pc(m)==need[i])ss.push_back(m);if(!m)break;}if(ss.empty())return;
   if(int(ss.size())<best){best=ss.size();bi=i;sets=move(ss);}
  }
  for(int s:sets){int used=0;bool ok=true;for(int b=0;b<8;b++)if(s>>b&1){if(!edge(20+bi,28+b)){ok=false;break;}right[b]--;used|=1<<b;}
   if(ok)search(rem^(1<<bi));for(int b=0;b<8;b++)if(used>>b&1){right[b]++;erase(20+bi,28+b);}
  }
 }
};
int main(){
 FILE*in=fopen("isomom.txt","r");int ii,nn;while(fscanf(in,"%d%d",&ii,&nn)==2){for(int j=0;j<nn;j++){array<int,25>x;for(int& u:x)assert(fscanf(in,"%d",&u)==1);gms[ii].push_back(x);}}fclose(in); vector<Mom> all;Mom z;while(scanf("%d%d%d%d%d%d",&z.id,&z.mode,&z.hp[0],&z.hp[1],&z.hp[2],&z.exc)==6){for(int &k:z.l)assert(scanf("%d",&k)==1);for(int &k:z.dest)assert(scanf("%d",&k)==1);all.push_back(z);}
 for(auto& l:all){cur=l.id;long long seed=0,prep=0,mat=0,fin=0;auto G=perms(l.mode);
  for(auto&r:all)if(l.mode==r.mode)for(auto&g:G)for(int c1=0;c1<(l.mode?1:2);c1++)for(int c2=0;c2<(l.mode?1:2);c2++){seed++;Board B;if(!B.init(l,r,g,c1,c2))continue;prep++;
   for(int sw=0;sw<16;sw++){Board C=B;if(!C.match(sw))continue;mat++;C.search(255);fin+=C.complete;}
  }printf("%d %lld %lld %lld %lld\n",l.id,seed,prep,mat,fin);fflush(stdout);
 }

 FILE*o=fopen("boards36.txt","w");for(const auto&aa:canon){for(auto t:aa)fprintf(o,"%llx ",(unsigned long long)t);fputc(10,o);}fclose(o);printf("orbits %zu",canon.size());puts("");
}
