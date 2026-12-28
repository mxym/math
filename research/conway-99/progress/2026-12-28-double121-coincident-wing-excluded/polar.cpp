#include <bits/stdc++.h>
using namespace std;
using ul=uint64_t; using W=array<ul,6>; using V=array<int,3>; using C39=array<ul,39>;
static int inv7[]={0,1,4,5,2,3,6}; int md(int i){return (i%7+7)%7;} int pop(ul x){return __builtin_popcountll(x);} int ct(ul x){return __builtin_ctzll(x);}
namespace foreign{
#define main allcols_entry
#include "allcols_long.hpp"
#undef main
}
struct Three{int c; V coord[343]; unsigned char dot[343][343]{};W cuts[343][128]{},sector[7]{}; vector<array<unsigned short,343>> group;
Three(int c):c(c){for(int i=0;i<343;i++)coord[i]={i%7,(i/7)%7,i/49};for(int i=0;i<343;i++)for(int j=0;j<343;j++){auto a=coord[i],b=coord[j];dot[i][j]=md(a[0]*b[0]+a[1]*b[1]+c*a[2]*b[2]);}for(int i=0;i<343;i++){sector[dot[i][i]][i/64]|=1ULL<<(i%64);for(int j=0;j<343;j++)cuts[i][1<<dot[i][j]][j/64]|=1ULL<<(j%64);for(int m=1;m<128;m++)if(m&(m-1))for(int w=0;w<6;w++)cuts[i][m][w]=cuts[i][m&(m-1)][w]|cuts[i][m&-m][w];}
for(int a=0;a<343;a++)if(dot[a][a]==1)for(int b=0;b<343;b++)if(dot[b][b]==1&&!dot[a][b])for(int d=0;d<343;d++)if(dot[d][d]==c&&!dot[a][d]&&!dot[b][d]){array<unsigned short,343>per;for(int i=0;i<343;i++){V z;for(int j=0;j<3;j++)z[j]=md(coord[i][0]*coord[a][j]+coord[i][1]*coord[b][j]+coord[i][2]*coord[d][j]);per[i]=z[0]+7*z[1]+49*z[2];}group.push_back(per);}assert(group.size()==672);}
};
struct PSD{
 array<array<long long,39>,39> Q{};array<long long,39>u{};long long c=0;int dg,base,coef,scale=128;
 PSD(C39 a,int f,int g,int v):dg(v+f),base(f),coef(g){
  long double aug[39][78]{};int h[39][39];long long w[39][39],sw[39][39]{};
  for(int i=0;i<39;i++)for(int j=0;j<39;j++){h[i][j]=v*(i==j)+f+g*int(a[i]>>j&1);aug[i][j]=h[i][j]+(i==j?0.015625L:0.L);aug[i][j+39]=(i==j);}
  for(int i=0;i<39;i++){int b=i;for(int j=i+1;j<39;j++)if(abs(aug[j][i])>abs(aug[b][i]))b=j;assert(abs(aug[b][i])>1e-14);for(int k=0;k<78;k++)swap(aug[i][k],aug[b][k]);
   long double z=aug[i][i];for(int k=0;k<78;k++)aug[i][k]/=z;
   for(int j=0;j<39;j++)if(j!=i){z=aug[j][i];for(int k=0;k<78;k++)aug[j][k]-=z*aug[i][k];}}
  for(int i=0;i<39;i++)for(int j=0;j<39;j++){w[i][j]=llrintl(scale*aug[i][39+j]);assert(llabs(w[i][j])<=100000);}
  for(int i=0;i<39;i++)for(int j=0;j<39;j++)for(int k=0;k<39;k++)sw[i][j]+=h[i][k]*w[k][j];
  for(int i=0;i<39;i++)for(int j=0;j<39;j++){long long x=-scale*(w[j][i]+w[i][j]);for(int k=0;k<39;k++)x+=w[k][i]*sw[k][j];assert(llabs(x)<=10000000000LL);Q[i][j]=x;u[i]+=x;c+=x;}
 }
 vector<pair<long long,array<long long,39>>>tags;vector<long long>diag;
 long long val(int i,ul y)const{auto&v=tags[i];long long x=v.first;for(ul h=y;h;h&=h-1)x+=v.second[ct(h)];return x;}
 void add(ul x){array<long long,39>b;for(int i=0;i<39;i++){long long z=u[i]*base;for(ul h=x;h;h&=h-1)z+=coef*Q[i][ct(h)];b[i]=z*coef;}long long v=c*base*base;for(ul h=x;h;h&=h-1)v+=coef*base*u[ct(h)];tags.emplace_back(v,b);diag.push_back(val(tags.size()-1,x)+scale*scale*dg);}
 bool pair_ok(int i,int j,ul m,int a)const {long long u=val(i,m)+scale*scale*(base+a*coef);return (__int128)u*u<=(__int128)diag[i]*diag[j];}
 void select(vector<int>&ix){auto y=move(tags);auto z=move(diag);tags.clear();diag.clear();for(int i:ix)tags.push_back(y[i]),diag.push_back(z[i]);}
};

struct Node{int id;ul m;};
struct Search{
 Three &s1,&s3;int q;long long lim,nodes=0;int depth=0,anchors=0,raw=0;
 vector<int>l,h;vector<ul>base;vector<array<int,2>> kl;
 PSD p0,p1; vector<vector<unsigned char>>pc;
 vector<vector<int>> lvs; int low;
 Search(C39 a,vector<ul> v,int q,long long lim,Three&t1,Three&t3):s1(t1),s3(t3),q(q),lim(lim),p0(a,1,-9,27),p1(a,-2,11,44){
  map<int,vector<int>> gm;map<int,int>rm;
  for(int i=0;i<v.size();i++){p0.add(v[i]);p1.add(v[i]);int ll=(v[i]>>3)&4095,rr=(v[i]>>15)&4095;if(!rm.count(rr))rm[rr]=rm.size();if(!gm.count(ll))gm[ll]={};if(p0.diag[i]>=0&&p1.diag[i]>=0)gm[ll].push_back(i);}
  if(gm.size()!=60||rm.size()!=60){low=0;return;}
  vector<pair<int,int>>ord;for(auto &it:gm)ord.emplace_back(it.second.size(),it.first);sort(ord.begin(),ord.end());low=ord[0].first;
  vector<int>ix;
  for(int j=0;j<q;j++)for(int i:gm[ord[j].second]){base.push_back(v[i]);l.push_back(j);h.push_back(rm[(v[i]>>15)&4095]);ix.push_back(i);}
  p0.select(ix);p1.select(ix);pc.resize(ix.size());
 }
 int pp(int i,int j){if(pc[i].empty()){auto&c=pc[i];c.resize(base.size());for(int k=0;k<base.size();k++){if(l[k]==l[i]||h[k]==h[i])continue;for(int b=0;b<2;b++)if(p0.pair_ok(i,k,base[k],b)&&p1.pair_ok(i,k,base[k],b))c[k]|=1<<b;}}return pc[i][j];}
 struct Work{
  Search &s; vector<ul>a;vector<Node>v; int sz,depth,r=0,lab[60]{},k[60][60]{},xinv[60][60]{};
  vector<array<int8_t,60>> co; vector<int>c0,d,chi,typ,amp;map<string,int> types;vector<ul> ban; vector<vector<unsigned char>> cv; vector<int> chosen;
  Work(Search&s,vector<ul>a,vector<Node>v):s(s),a(a),v(v),sz(a.size()),depth(sz-39){int z[60][120]{};assert(sz<60);
   for(int i=0;i<sz;i++)for(int j=0;j<sz;j++) k[i][j]=z[i][j]=md(27*(i==j)+1-9*int(a[i]>>j&1));
   for(int j=0;j<sz;j++){int h=r;while(h<sz&&!z[h][j])h++;if(h==sz)continue;for(int v=j;v<sz;v++)swap(z[r][v],z[h][v]);int f=inv7[z[r][j]];for(int v=j;v<sz;v++)z[r][v]=md(z[r][v]*f);for(int i=r+1;i<sz;i++)if(z[i][j]){int w=z[i][j];for(int v=j;v<sz;v++)z[i][v]=md(z[i][v]-w*z[r][v]);}lab[r++]=j;}
   for(int i=0;i<r;i++)for(int j=0;j<2*r;j++) z[i][j]=j<r?k[lab[i]][lab[j]]:int(j-r==i);
   for(int i=0;i<r;i++){int h=i;while(h<r&&!z[h][i])h++;assert(h<r);for(int j=0;j<2*r;j++)swap(z[i][j],z[h][j]);int f=inv7[z[i][i]];for(int j=0;j<2*r;j++)z[i][j]=md(z[i][j]*f);for(int j=0;j<r;j++)if(i!=j&&z[j][i]){int w=z[j][i];for(int v=0;v<2*r;v++)z[j][v]=md(z[j][v]-w*z[i][v]);}}
   for(int i=0;i<r;i++)for(int j=0;j<r;j++)xinv[i][j]=z[i][r+j];
   ul scol=0;for(int i=0;i<r;i++)scol|=1ULL<<lab[i];
   for(auto m:v){auto x=m.m;array<int8_t,60>vv{};int c=0;for(int i=0;i<r;i++){int h=0;for(int j=0;j<r;j++)h+=xinv[i][j]*(1-9*int(x>>lab[j]&1));vv[lab[i]]=md(h);c+=vv[lab[i]];} int nrm=c;for(ul t=x;t;t&=t-1)nrm-=9*vv[ct(t)];co.push_back(vv);c0.push_back(md(c));d.push_back(md(28-nrm));
    string ch;int alph=0;for(ul t=((1ULL<<sz)-1)&~scol;t;t&=t-1){int j=ct(t),dot=0;for(int h=0;h<r;h++)dot+=vv[lab[h]]*k[lab[h]][j];int aa=md(1-9*int(x>>j&1)-dot);if(!alph&&aa)alph=aa;ch.push_back(aa);}int id=0;if(alph){for(char&w:ch)w=md(w*inv7[alph]);if(!types.count(ch)){int ix=1+types.size();types[ch]=ix;}id=types[ch];}chi.push_back(bool(alph));typ.push_back(id);amp.push_back(alph);
    ul no=0;for(int i=0;i<sz;i++)if(2-int(x>>i&1)-pop(a[i]&x)<=0)no|=1ULL<<i;ban.push_back(no);
   }cv.resize(v.size());
  }
  int match(int i,int j){int cc=pop(v[i].m&v[j].m);if(cc>2)return 0;int m=s.pp(v[i].id,v[j].id);if(cc==2||(v[i].m&ban[j])||(v[j].m&ban[i]))m&=1;return m;}
  unsigned char* rr(int i){if(cv[i].empty()){auto &y=cv[i];y.resize(v.size());for(int j=0;j<v.size();j++){int ok=match(i,j);if(!ok)continue;int dot=c0[i];for(ul t=v[j].m;t;t&=t-1)dot-=9*co[i][ct(t)];if(ok&1)y[j]|=1<<md(1-dot);if(ok&2)y[j]|=1<<md(-8-dot);}}return cv[i].data();}
  struct St{int i;W w;};Three *p;
  int dfs(vector<St>&dom,ul used,const vector<int>&st){s.nodes++;s.depth=max(s.depth,pop(used));if(used+1==(1ULL<<s.q))return 1;if(s.nodes>s.lim)return 2;
    array<int,60>cnt{};for(auto&m:dom){int n=0;for(ul a:m.w)n+=pop(a);cnt[s.l[v[m.i].id]]+=n;}
    int g=-1;for(int j=0;j<s.q;j++)if(!(used>>j&1)&&(g<0||cnt[j]<cnt[g]))g=j;if(g<0||!cnt[g])return 0;
    for(auto&b:dom){int i=b.i;if(s.l[v[i].id]!=g)continue;W seen{};for(int w=0;w<6;w++)for(ul z=b.w[w];z;z&=z-1){int t=64*w+ct(z);if(seen[w]>>(t%64)&1)continue;vector<int>ns;if(st.size()>1){for(int k:st){int tt=p->group[k][t];seen[tt/64]|=1ULL<<(tt%64);if(tt==t)ns.push_back(k);}}else ns=st;auto cr=rr(i);vector<St>ne;ne.reserve(dom.size());for(auto&a:dom){if(!cr[a.i])continue;St x=a;ul ok=0;for(int u=0;u<6;u++) ok|=x.w[u]&=p->cuts[t][cr[x.i]][u];if(ok)ne.push_back(x);}int val=dfs(ne,used|1ULL<<g,ns);if(val)return val;}}
    return 0;}
  int search(ul used){
   if(used+1==(1ULL<<s.q))return 1;
   if(r>38)return 0;
   if(r>=35){int dim=38-r;for(auto t:{&s.s1,&s.s3}){if(!dim&&t==&s.s3)break;p=t;auto contains=[&](int x){return dim==3||(dim==2&&p->coord[x][1]==0)||(dim==1&&x%49==0)||(!dim&&!x);};W mask{};for(int i=0;i<343;i++)if(contains(i))mask[i/64]|=1ULL<<(i%64);int iso=0;for(int i=1;i<343;i++)if(contains(i)&&!p->dot[i][i]){iso=i;break;} for(int ix=0;ix<=(iso?int(types.size()):0);ix++){vector<int>st;for(int i=0;i<672;i++){if((dim<3&&dim>=1&&!contains(p->group[i][49]))||(dim==2&&!contains(p->group[i][1]))||(ix&&p->group[i][iso]!=iso))continue;st.push_back(i);}vector<St>dom;for(int i=0;i<v.size();i++){if(typ[i]&&typ[i]!=ix)continue;W w=p->sector[d[i]];ul z=0;for(int j=0;j<6;j++){w[j]&=mask[j];if(ix)w[j]&=p->cuts[iso][1<<amp[i]][j];z|=w[j];}if(z)dom.push_back({i,w});}int val=dfs(dom,used,st);if(val)return val;}}return 0;}
   if(sz>=48||s.nodes>=s.lim)return 2;
   array<int,60>cnt{},dry{};for(int i=0;i<v.size();i++){int g=s.l[v[i].id];cnt[g]++;dry[g]+=!d[i]&&!chi[i];}
   int g=-1;for(int j=0;j<s.q;j++)if(!(used>>j&1)&&(g<0||pair{dry[j],cnt[j]}<pair{dry[g],cnt[g]}))g=j;if(!cnt[g])return 0;
   for(int i=0;i<v.size();i++)if(s.l[v[i].id]==g){s.anchors++;auto na=a;ul x=v[i].m;na.push_back(x);for(ul t=x;t;t&=t-1)na[ct(t)]|=1ULL<<sz;vector<Node>nv;for(int j=0;j<v.size();j++){int m=match(i,j);if(m&1)nv.push_back(v[j]);if(m&2)nv.push_back({v[j].id,v[j].m|(1ULL<<sz)});}
     Work w(s,na,nv);int val=w.search(used|1ULL<<g);if(val)return val;}return 0;}
 };
};
int main(int ac,char**av){ios::sync_with_stdio(false);cin.tie(nullptr);foreign::ini();auto t1=make_unique<Three>(1),t3=make_unique<Three>(3);long long lim=ac>1?atoll(av[1]):100000;int q=ac>2?atoi(av[2]):14;string line;while(getline(cin,line)){istringstream is(line);int ky,w,z;long long u,v;is>>ky>>u>>v>>w>>z;if(!is)continue;auto a=foreign::make39(u,v,w,z);C39 aa;copy(a.begin(),a.end(),aa.begin());vector<array<int,39>>null;int rank=foreign::nulls(a,7,null);
cout<<ky<<" "<<u<<" "<<v<<" "<<w<<" "<<z<<" "<<rank;
if(ac>3&&rank>atoi(av[3])){cout<<" SKIP"<<endl;continue;}
foreign::projs.clear();int nz=0;int status=foreign::eval(a,8,&nz);if(status==4){cout<<" Rnot37"<<endl;continue;}if(status<3){cout<<" EMPTY"<<endl;continue;}vector<ul> m(foreign::projs.begin(),foreign::projs.end()); Search s(aa,m,q,lim,*t1,*t3);vector<Node>v0;for(int i=0;i<s.base.size();i++)v0.push_back({i,s.base[i]});vector<ul> A(aa.begin(),aa.end());int res=0;if(s.low){Search::Work w(s,A,v0);res=w.search(0);}cout<<" "<<m.size()<<" "<<s.base.size()<<" "<<s.anchors<<" "<<s.nodes<<" "<<s.depth<<" "<<res<<endl;
}}
