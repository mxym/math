#include <cstdio>

#include <cassert>
#include <algorithm>
#include <array>
#include <vector>
#include <cstdint>
#include <cstdlib>
#include <unordered_map>
#include <chrono>
using namespace std;using U=uint64_t;const U FULL=(1ull<<36)-1;
struct Word{int id;U mask=0,sat=0,zer=0;unsigned char t[6]{},tg[3]{},v[3][144]{},base=0,norm=0;};
struct Mode{int w,g;int v,first;};
vector<Word>D;vector<Mode>M;U wm[36]{},sng=0,dbl=0,nul=0;int d=0,ng=0,fc=0,root=-1,rx,ry;vector<int>grp[6],rep[6],allf,chosen,found;
using ll=long long;using Wide=__int128;
struct Row{ll c[36],base,d;};vector<Row> H;ll SD;int form=1,rootmode=0,vroot=0,rad=0,rootcase=0;unsigned char dot3[343][343];int norm3[343],Q0[343],canon[343],ridx[343][3];vector<unsigned char>cur;vector<vector<unsigned short>> aut,sub;vector<int> bucket[7][7];vector<ll> hxpair;
void fullOrth(){
 for(int i=0;i<343;i++){ridx[i][0]=i/49;ridx[i][1]=(i/7)%7;ridx[i][2]=i%7;}
 for(int i=0;i<343;i++)for(int j=0;j<343;j++)dot3[i][j]=(ridx[i][0]*ridx[j][0]+ridx[i][1]*ridx[j][1]+form*ridx[i][2]*ridx[j][2])%7;
 for(int i=0;i<343;i++){norm3[i]=dot3[i][i];if(i&&!rad&&!norm3[i])rad=i;}assert(rad);
 for(int i=0;i<343;i++)if(norm3[i]==1)for(int j=0;j<343;j++)if(norm3[j]==1&&!dot3[i][j])for(int k=0;k<343;k++)if(norm3[k]==form&&!dot3[i][k]&&!dot3[j][k]){
 vector<unsigned short>d(343);for(int t=0;t<343;t++){int y=0;for(int p=0;p<3;p++)y=y*7+(ridx[t][0]*ridx[i][p]+ridx[t][1]*ridx[j][p]+ridx[t][2]*ridx[k][p])%7;d[t]=y;}aut.push_back(d);if(d[rad]==rad)sub.push_back(d);}assert(aut.size()==672&&sub.size()==14);
}
inline ll hg(int i,int j,int e){auto&x=H[i];auto&t=D[j].t;return x.base+x.c[t[0]]+x.c[t[1]]+x.c[t[2]]+x.c[t[3]]+x.c[t[4]]+x.c[t[5]]-(e?SD:0);}
inline bool ps2(int i,int j,ll k){return H[i].d>=0&&H[j].d>=0&&(Wide)H[i].d*H[j].d>=(Wide)k*k;}
struct U192{uint64_t v[3]{};void prod(uint64_t a,uint64_t b,uint64_t c){using WW=__uint128_t;WW p=WW(a)*b,u=WW(uint64_t(p))*c,t=WW(uint64_t(p>>64))*c+(u>>64);WW s=WW(v[0])+uint64_t(u);v[0]=s;WW q=WW(v[1])+uint64_t(t)+(s>>64);v[1]=q;v[2]+=uint64_t(t>>64)+uint64_t(q>>64);}};
inline bool wide3(ll a,ll b,ll c,ll x,ll y,ll z){U192 p,n;p.prod(a,b,c);ll X=llabs(x),Y=llabs(y),Z=llabs(z);U192 &t=((x<0)^(y<0)^(z<0))?n:p;t.prod(X,Y,Z);t.prod(X,Y,Z);n.prod(a,Z,Z);n.prod(b,Y,Y);n.prod(c,X,X);for(int k=2;k>=0;k--)if(p.v[k]!=n.v[k])return p.v[k]>n.v[k];return true;}
inline bool ps3(int i,int j,int e){ll z=hg(i,j,e);if(!ps2(i,j,z))return false;
 ll a=H[root].d,b=H[i].d,c=H[j].d,x=hxpair[i],y=hxpair[j];if(SD>500000000000ll)return wide3(a,b,c,x,y,z);return (Wide)a*b*c+2*(Wide)x*y*z>=(Wide)a*z*z+(Wide)b*y*y+(Wide)c*x*x;}
int pc(U v){return __builtin_popcountll(v);}int md(int z){return (z%7+7)%7;}int gg(int i,int j){auto&x=D[i];auto&y=D[j];return md(x.base-x.v[0][y.tg[0]]-x.v[1][y.tg[1]]-x.v[2][y.tg[2]]);}
inline bool ok(int i,int j,int e){auto&u=M[i];auto&v=M[j];auto &a=D[u.w],&b=D[v.w];U overlap=a.mask&b.mask;if(e){if(overlap||(a.sat&b.mask)||(b.sat&a.mask))return false;}
 else if(overlap&(overlap-1))return false;
 return md((int)a.base-a.v[0][b.tg[0]]-a.v[1][b.tg[1]]-a.v[2][b.tg[2]]+dot3[u.v][v.v])==4-e&&ps3(a.id,b.id,e);
}
int n;unsigned long long nodes,fNodes,hist[10],lim=0;bool cut=false;
void readAll(){
 uint32_t nn;assert(fread(&nn,4,1,stdin)==1);n=nn;unsigned char W[36][36];assert(fread(W,1,1296,stdin)==1296);
 for(int i=0;i<36;i++)for(int j=0;j<36;j++)if(W[i][j])wm[i]|=1ull<<j;D.resize(n);
 for(int i=0;i<n;i++){unsigned char arr[44];assert(fread(arr,1,44,stdin)==44);auto&x=D[i];x.id=i;x.base=arr[42];x.norm=arr[43];
 for(int k=0;k<6;k++){x.t[k]=arr[k];x.mask|=1ull<<arr[k];}for(int h=0;h<3;h++){x.tg[h]=12*(x.t[2*h]%12)+(x.t[2*h+1]%12);for(int a=0;a<12;a++)for(int b=0;b<12;b++)x.v[h][12*a+b]=(arr[6+12*h+a]+arr[6+12*h+b])%7;}
 for(int j=0;j<36;j++){int k=pc(x.mask&wm[j])+((x.mask>>j)&1);if(k>=2)x.sat|=1ull<<j;if(k==1)x.zer|=1ull<<j;}
 }
}
void readH(){H.resize(n);assert(fread(&SD,8,1,stdin)==1);assert(SD>0&&SD<(1ll<<55));assert(fread(&form,4,1,stdin)==1);assert(form==1||form==3);assert(fread(H.data(),sizeof(Row),n,stdin)==(size_t)n);hxpair.resize(n);cur.resize(n);assert(fread(cur.data(),1,n,stdin)==(size_t)n);fullOrth();}
void setup(int x){root=x;M.clear();allf.clear();for(int i=0;i<6;i++){grp[i].clear();rep[i].clear();}chosen.clear();found.clear();nodes=fNodes=0;fill(hist,hist+10,0);cut=false;
 auto &R=D[x];nul=R.sat;sng=R.zer;dbl=FULL&~(nul|sng);
 int lab[36];fill(lab,lab+36,-1);d=0;for(int i:R.t)if(R.zer>>i&1)lab[i]=d++;
 fc=8-d;assert(d==0||d==2||d==4||d==6);
 auto &syn=rootcase?sub:aut;for(int i=0;i<343;i++){int t=i;for(auto&perm:syn)if(perm[vroot]==vroot)t=min(t,(int)perm[i]);canon[i]=t;}
 for(int i=0;i<n;i++){if(i==x||(!rootcase&&cur[i]))continue;auto &u=D[i];U ov=R.mask&u.mask;if((ov&(ov-1))||(R.sat&u.mask)||(u.sat&R.mask))continue;
 hxpair[i]=hg(x,i,1);if(!ps2(x,i,hxpair[i]))continue;int g=ov?lab[__builtin_ctzll(ov)]:6;if(g<0)continue;int g0=md(3-gg(x,i));for(int v:bucket[u.norm][rootcase?cur[i]:0]){if(dot3[vroot][v]!=g0)continue;int id=M.size();bool repr=v==canon[v];M.push_back({i,g,v,repr});if(g<6){grp[g].push_back(id);if(repr)rep[g].push_back(id);}else allf.push_back(id);}}

}
inline bool covered(U p1,U p2,U u){return !(((sng&~p1)|(dbl&~p2))&~u);}


unsigned long long localCount=0, sumCount=0;int mostExtra=-1;
bool extension(const vector<int>&v){localCount++;int s[3]={};for(int h:v)for(int i=0;i<3;i++)s[i]+=ridx[M[h].v][i];for(int i=0;i<3;i++)if(md(s[i]-3*ridx[vroot][i]))return false;sumCount++;
 int extra=0;auto&R=D[root]; for(int j=0;j<n;j++){
  if(j==root||(!rootcase&&cur[j]))continue;bool has=false;for(int h:v)if(M[h].w==j)has=true;if(has)continue;auto&z=D[j];
  int ki=pc(R.mask&z.mask);if(ki>2)continue;int q=md(4-gg(root,j));bool any=false;
  for(int t:bucket[z.norm][rootcase?cur[j]:0]){if(dot3[vroot][t]!=q)continue;int ct=0;bool yes=true;for(int h:v){auto&o=M[h];auto&y=D[o.w];
    int e=md(4-gg(o.w,j)-dot3[o.v][t]);if(e>1){yes=false;break;}U ov=y.mask&z.mask;
    if(pc(ov)>2-e||(e&&((y.sat&z.mask)||(z.sat&y.mask)))){yes=false;break;}ct+=e;
   }if(yes&&ct==2-ki){any=true;break;}
  }if(any)extra++;
 }
 mostExtra=max(mostExtra,extra);return extra>=51;
}
struct Pair{int a,b;U u;};
bool crossP(const Pair&u,const Pair&v){return ok(u.a,v.a,0)&&ok(u.a,v.b,0)&&ok(u.b,v.a,0)&&ok(u.b,v.b,0);}
bool packPairs(const vector<Pair>&ps,int left,U p1,U p2,vector<int>&picked,int lower=-1){
 fNodes++;if(lim&&fNodes+nodes>lim){cut=true;return true;}
 const U forbid=nul|p2|(p1&sng), need1=(sng&~p1)|(dbl&p1&~p2),need2=dbl&~p1,need=need1|need2;
 if(left==2){
  for(int i=0;i<(int)ps.size();i++){auto&e=ps[i];if(need2||e.u!=need)continue;bool good=true;for(int v:picked)if(!crossP(ps[v],e)){good=false;break;}
  if(good){auto z=chosen;for(int v:picked){z.push_back(ps[v].a);z.push_back(ps[v].b);}z.push_back(e.a);z.push_back(e.b);if(extension(z)){found=z;return true;}}}
  return false;
 }
 vector<int>eligible;eligible.reserve(ps.size());U seen=0;
 for(int i=0;i<(int)ps.size();i++){auto&e=ps[i];if((e.u&forbid)||(left==4&&(need2&~e.u)))continue;eligible.push_back(i);seen|=e.u;}
 if((need&~seen)||eligible.empty())return false;
 if(left==4){
  unordered_multimap<U,int>index;index.reserve(eligible.size()*2+8);for(int v:eligible)index.emplace(ps[v].u,v);
  for(int i:eligible){auto&e=ps[i];U other=need2|(need1&~e.u);auto rng=index.equal_range(other);for(auto it=rng.first;it!=rng.second;it++){
   int j=it->second;if(j<=i||!crossP(e,ps[j]))continue;bool good=true;for(int p:picked)if(!crossP(ps[p],e)||!crossP(ps[p],ps[j])){good=false;break;}
   if(good){auto z=chosen;for(int p:picked){z.push_back(ps[p].a);z.push_back(ps[p].b);}z.push_back(e.a);z.push_back(e.b);z.push_back(ps[j].a);z.push_back(ps[j].b);if(extension(z)){found=z;return true;}}
   }}return false;
 }
 int ct[36]{};U reach2=0,reach1=0;for(int i:eligible){auto&m=ps[i];reach2|=reach1&m.u;reach1|=m.u;for(U t=m.u&need;t;t&=t-1)ct[__builtin_ctzll(t)]++;}
 if(need2&~reach2)return false;
 int v=-1;for(U t=need;t;t&=t-1){int h=__builtin_ctzll(t);if(v<0||ct[h]<ct[v])v=h;}
 assert(v>=0);U bit=1ull<<v;for(int i:eligible){auto&e=ps[i];if(!(bit&e.u))continue;bool good=true;for(int p:picked)if(!crossP(ps[p],e)){good=false;break;}
 if(good){picked.push_back(i);if(packPairs(ps,left-2,p1|e.u,p2|(p1&e.u),picked))return true;picked.pop_back();}}
 return false;
}
bool closeFree(const vector<int>&fr,int left,U p1,U p2){
 fNodes++;if(lim&&fNodes+nodes>lim){cut=true;return true;}if((int)fr.size()<left)return false;
 U once=(sng&~p1)|(dbl&p1&~p2),twice=(dbl&~p1),need=once|twice,forbid=nul|p2|(p1&sng);
 if(left==8&&chosen.empty()){
  int c[36]{};for(int m:fr)if(M[m].first){U u=D[M[m].w].mask&need;while(u){c[__builtin_ctzll(u)]++;u&=u-1;}}
  int v=-1;for(U t=need;t;t&=t-1){int i=__builtin_ctzll(t);if(v<0||c[i]<c[v])v=i;}U bit=1ull<<v;
  for(int a:fr){U u=D[M[a].w].mask;if(!M[a].first||!(u&bit))continue;for(int b:fr)if(ok(a,b,1)){
   U m=u|D[M[b].w].mask,p=p1|m,q=p2|(p1&m),no=nul|q|(p&sng);vector<int> ff;
   for(int h:fr)if(!(D[M[h].w].mask&no)&&ok(a,h,0)&&ok(b,h,0))ff.push_back(h);
   chosen={a,b};if(closeFree(ff,6,p,q))return true;chosen.clear();
  }}return false;
 }
 vector<Pair>ps;for(size_t i=0;i<fr.size();i++){int a=fr[i];U u=D[M[a].w].mask;
  if(left==4&&pc(twice&~u)>6)continue;if(left==2&&(twice||(u&~need)))continue;
  for(size_t j=0;j<i;j++){int b=fr[j];U m=u|D[M[b].w].mask;
   if((m&forbid)||(left==4&&(twice&~m))||(left==2&&m!=need))continue;
   if(ok(a,b,1))ps.push_back({a,b,m});}}
 if(ps.empty())return false;vector<int> p;return packPairs(ps,left,p1,p2,p);
}
bool go(array<vector<int>,6>&gs,int used,vector<int>&fr,U p1,U p2){
 nodes++;int k=chosen.size();hist[k]++;if(lim&&nodes+fNodes>lim){cut=true;return true;}
 if(k==d)return closeFree(fr,fc,p1,p2);
 if(k>=3){bool any=false;for(size_t i=0;i<fr.size()&&!any;i++)for(size_t j=0;j<i;j++)if(ok(fr[i],fr[j],1)){any=true;break;}if(!any)return false;}
 int best=1000000000,g=-1;for(int j=0;j<d;j++)if(!(used>>j&1)){int sz=(!k?rep[j]:gs[j]).size();if(sz<best){g=j;best=sz;}}
 auto&cand=k?gs[g]:rep[g];int nu=used|(1<<g);for(int o:cand){U a=D[M[o].w].mask,p=p1|a,q=p2|(p1&a),no=nul|q|(p&sng),reach=0;array<vector<int>,6>nxt;bool good=true;
 for(int j=0;j<d;j++)if(!(nu>>j&1)){auto &z=nxt[j];z.reserve(gs[j].size()/4+1);
  for(int m:gs[j])if(!(D[M[m].w].mask&no)&&ok(o,m,0)){z.push_back(m);reach|=D[M[m].w].mask;}
  if(z.empty()){good=false;break;}}
 if(!good)continue;vector<int>ff;ff.reserve(fr.size()/4+1);
 for(int m:fr)if(!(D[M[m].w].mask&no)&&ok(o,m,0)){ff.push_back(m);reach|=D[M[m].w].mask;}
 if((int)ff.size()<fc||!covered(p,q,reach))continue;
 chosen.push_back(o);if(go(nxt,nu,ff,p,q))return true;chosen.pop_back();
 }return false;
}
int main(int argc,char**argv){readAll();readH();int lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):lo+1;int ia=argc>3?atoi(argv[3]):-1,ib=argc>4?atoi(argv[4]):-1,df=argc>5?atoi(argv[5]):-1,nf=argc>6?atoi(argv[6]):-1;lim=argc>7?strtoull(argv[7],NULL,10):0;
 int clo=argc>8?atoi(argv[8]):0,chi=argc>9?atoi(argv[9]):2;
 for(rootcase=clo;rootcase<chi;rootcase++){for(auto &row:bucket)for(auto&b:row)b.clear();for(int i=0;i<343;i++)bucket[norm3[i]][rootcase?dot3[rad][i]:0].push_back(i);
 auto &syn=rootcase?sub:aut;array<int,343>rep0;for(int i=0;i<343;i++){int j=i;for(auto&p:syn)j=min(j,(int)p[i]);rep0[i]=j;}
 for(int x=lo;x<min(hi,n);x++){if(ia>=0&&(!(D[x].mask>>ia&1)||!(D[x].mask>>ib&1)))continue;if(nf>=0&&D[x].norm!=nf)continue;
 int dd=pc(D[x].mask&D[x].zer);if(df>=0&&dd!=df)continue;auto t=chrono::steady_clock::now();if(H[x].d<0){printf("X %d %d %d 0 0 0 0 PSD_NO\n",x,D[x].norm,dd);fflush(stdout);continue;}if(!rootcase&&cur[x]){printf("Z %d %d CURRENT_NO\n",rootcase,x);continue;}
 bool anyroot=false;for(int z:bucket[D[x].norm][rootcase?cur[x]:0])if(rep0[z]==z){vroot=z;anyroot=true;setup(x);localCount=0;sumCount=0;mostExtra=-1;array<vector<int>,6>gs;for(int j=0;j<d;j++)gs[j]=grp[j];bool ans=go(gs,0,allf,0,0);
 printf("X %d %d %d %d %d %d %zu %llu %llu %s",rootcase,x,D[x].norm,vroot,d,fc,M.size(),nodes,fNodes,cut?"CUTOFF":ans?"WIT":"NO");
 for(int m:found)printf(" %d:%d",D[M[m].w].id,M[m].v);
 printf(" | %.2fs\n",chrono::duration<double>(chrono::steady_clock::now()-t).count());fflush(stdout);}if(!anyroot){printf("Z %d %d NO_ORBIT\n",rootcase,x);fflush(stdout);}}}
}
