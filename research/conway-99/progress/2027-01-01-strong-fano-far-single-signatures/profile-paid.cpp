#include <bits/stdc++.h>
using namespace std;using B=unsigned __int128;using U=unsigned;
B bit(int i){return B(1)<<i;}int pc(B w){return __builtin_popcountll((uint64_t)w)+__builtin_popcountll(w>>64);}int idx(B w){return (uint64_t)w?__builtin_ctzll((uint64_t)w):64+__builtin_ctzll(w>>64);}
int lab[84][2],orbit[168][16];vector<int>slots[8][8];U G[34][24];int arms[2][14],binlabel[2][7]={{1,2,4,7,5,6,3},{3,7,1,5,2,6,4}};
struct ticket{B lo[86]{},hi[86]{},p[2]{},n[2]{};int no;};vector<ticket>T;
struct profile{int m[24],a[2],b[2];B gp,gn;};
struct receipt{U xp,xn,yp,yn;int cost,diag,op,w; bool operator<(const receipt&x)const{return tie(xp,xn,yp,yn,cost,diag,op,w)<tie(x.xp,x.xn,x.yp,x.yn,x.cost,x.diag,x.op,x.w);}};
using LAY=array<unsigned long long,4>;LAY ll[168][128];set<pair<receipt,LAY>> sale[2];long long raw=0,angle=0,ind=0,ex=0;
bool mixed(B gp,B gn,B p,B n,int&cost,int&op){
 int pp=pc(gp&p),nn=pc(gn&n),pn=pc(gp&n),np=pc(gn&p),a=pp+nn-pn-np;
 if(abs(a)>4||abs(pp-nn+np-pn)>1)return false; // sum of the ORDINARY on the Fano
 if(a<0){swap(nn,np);swap(pp,pn);a=-a;}
 if(a==0)return max({pp,nn,np,pn})<=1;
 if(a>=2&&(pn||np))return false;
 if(a==1&&(pn>1||np>1))return false;
 cost+=(a==3);op+=(a==1&&pn+np==2);return true;
}
using V64=unsigned long long;
using key=pair<receipt,LAY>;set<key> chosen;map<key,set<vector<V64>>> pr;
unsigned short possibles(int v,B e,int *root){int r=0;for(int j=0;j<14;j++)if(e&bit(root[j]))r|=1<<j;return r;}
V64 decode[1<<14]; int sgmask[50];
void issue(int h,int z,const key&key0,profile&P,const ticket&t,int im){
 int rt[14];for(int j=0;j<14;j++)rt[j]=P.m[arms[1-z][j]];bool used[86]{};for(int j:P.m)used[j]=true;
 vector<V64> u;for(int a=1;a<=7;a++)for(int b=1;b<=7;b++){
  int typ=0;vector<V64> pair;
  for(int j:slots[orbit[im][a]][orbit[im][8+b]])if(!used[j]){
   int l=possibles(j,t.lo[j],rt),m=possibles(j,t.hi[j],rt);V64 x=0;
   for(int w=0;w<50;w++)if((sgmask[w]&l)==l && (sgmask[w]&m)==sgmask[w])x|=1ull<<w;
   if(!x)return;pair.push_back(x);
  }
  sort(pair.begin(),pair.end());u.insert(u.end(),pair.begin(),pair.end());
 }
 // The thirteen remaining anonymous w-blind vertices have no edges to w or to the two
 // owner-blind v-private roots; they may meet v's eight w-bright roots.
 V64 y=0;int al=0;for(int j=0;j<14;j++)if(rt[j]>=14 && rt[j]<84)al|=1<<j;
 for(int w=0;w<50;w++)if((sgmask[w]&al)==sgmask[w])y|=1ull<<w;
 u.insert(u.end(),13,y);if(u.size()!=75)abort();pr[key0].insert(u);
}
void verify(int h,int z,profile &P,int im){
 B gp=P.gp,gn=P.gn,R=gp|gn;int far[2]={-1,-1};
 for(int v=0;v<86;v++)if((R>>v&1)&&v>=84)far[v-84]=v;
 for(auto&t:T){
  auto ck=ll[im][&t-T.data()];auto sk=ck;swap(sk[0],sk[2]);swap(sk[1],sk[3]);if(chosen.begin()->second!=ck && chosen.begin()->second!=sk)continue;raw++;int m3=0,b12=0;
  if(!mixed(gp,gn,t.p[0],t.n[0],m3,b12)||!mixed(gp,gn,t.p[1],t.n[1],m3,b12))continue;
  angle++;bool ok=true;
  // Exact adjacency on the 24-site chart. Root charts contain two named w-blind sites.
  for(int i=0;i<24&&ok;i++){int x=P.m[i];for(int j=0;j<i;j++){int y=P.m[j];int l=t.lo[x]>>y&1,hi=t.hi[x]>>y&1,edge=G[h][i]>>j&1;
    if(l>edge||hi<edge){ok=false;break;}}}if(!ok)continue;ind++;
  for(int u=0;u<84&&ok;u++)if(!(R>>u&1)){
    int a=pc(t.lo[u]&gp),b=pc(t.lo[u]&gn);
    if(a>1||b>1||a>pc(t.hi[u]&gn)||b>pc(t.hi[u]&gp))ok=false;
  }if(!ok)continue;ex++;
  receipt r{0,0,0,0,m3,0,b12,0};U* o[]={&r.xp,&r.xn,&r.yp,&r.yn};B O[]={t.p[0],t.n[0],t.p[1],t.n[1]};
  for(int k=0;k<4;k++)for(int i=0;i<24;i++)if(O[k]>>P.m[i]&1)*o[k]|=1u<<i;
  LAY layout=ll[im][&t-T.data()]; if(tie(r.xp,r.xn)>tie(r.yp,r.yn)){swap(r.xp,r.yp);swap(r.xn,r.yn); swap(layout[0],layout[2]);swap(layout[1],layout[3]);}
  for(int j:arms[z]){if((r.xp&r.yp)>>j&1)r.diag=j;if((r.xn&r.yn)>>j&1)r.w=j;}
  if(chosen.count({r,layout}))issue(h,z,{r,layout},P,t,im);
 }
}
void arm(int h,int z){
 int v=1-z;int id[24][2]{};for(int k=0;k<14;k++)id[arms[z][k]][k/7]=binlabel[k/7][k%7];
 for(auto&o:orbit){vector<int> cand[24];profile P{};
  for(int i=0;i<24;i++){
   if(id[i][0]||id[i][1]){int a=id[i][0]?o[id[i][0]]-1:6+o[8+id[i][1]];cand[i].push_back(a);continue;}
   int a=0,b=0;for(int k=0;k<14;k++)if(G[h][i]>>arms[z][k]&1)(k<7?a:b)=o[(k/7*8)+binlabel[k/7][k%7]];
   if(!a&&!b)cand[i].push_back(i==8+10*v?84:85);
   else if(a&&b)cand[i]=slots[a][b];else abort();
  }
  auto go=[&](auto&&go,int i,B used)->void{
   if(i==24){P.gp=P.gn=0;for(int k=0;k<14;k++)(k<7?P.gp:P.gn)|=bit(P.m[arms[v][k]]);verify(h,z,P,int(&o-orbit));return;}
   for(int x:cand[i])if(!(used>>x&1)){P.m[i]=x;go(go,i+1,used|bit(x));}
  };go(go,0,0);
 }
}
int main(int ac,char**av){
 {ifstream in(av[1]);for(auto&r:lab){in>>r[0]>>r[1];}for(int i=14;i<84;i++)slots[lab[i][0]][lab[i][1]].push_back(i);}
 {ifstream in(av[2]);string s;while(in>>s){if(s!="CASE"){getline(in,s);continue;}ticket t;in>>t.no;
 for(int a=0;a<2;a++)for(int i=0,j;i<16;i++){in>>j;(i<8?t.p[a]:t.n[a])|=bit(j);}
 for(int i=0;i<84;i++){in>>s;if(s.size()!=84)abort();for(int j=0;j<84;j++){if(s[j]=='1')t.lo[i]|=bit(j);if(s[j]!='0')t.hi[i]|=bit(j);}}
 for(int i=14;i<84;i++)for(int j:{84,85}){t.hi[i]|=bit(j);t.hi[j]|=bit(i);}T.push_back(t);
 }if(T.size()!=128)abort();}
 {ifstream in(av[3]);for(int i=0,id;i<34;i++){in>>id;if(id!=i)abort();for(U&j:G[i])in>>j;}}
 {ifstream in(av[4]);for(auto&r:orbit)for(int&i:r)in>>i;}
 for(int k=0;k<168;k++)for(int i=0;i<128;i++)for(int a=1;a<8;a++)for(int b=1;b<8;b++){
  vector<int>&z=slots[orbit[k][a]][orbit[k][8+b]];if(z.empty())abort();
  B o[]={T[i].p[0],T[i].n[0],T[i].p[1],T[i].n[1]};
  for(int c=0;c<4;c++){
   int fl=o[c]>>z[0]&1;for(int x:z)if(int(o[c]>>x&1)!=fl)abort();
   if(fl)ll[k][i][c]|=1ull<<((a-1)*7+b-1);
  }
 }
 for(int z=0;z<2;z++){auto&f=arms[z];int j=10*z;int r[]={0,1,4+j,5+j,6+j,7+j,8+j,2,3,9+j,10+j,11+j,12+j,13+j};copy(r,r+14,f);}
 for(int a=0;a<7;a++)for(int b=0;b<7;b++)sgmask[7*(binlabel[0][a]-1)+binlabel[1][b]-1]=(1<<a)|(1<<(b+7));
 int targetH=atoi(av[5]),targetZ=atoi(av[6]),targetI=atoi(av[7]);int no=0;
 {ifstream f(av[8]);int h,z;receipt r;LAY l;while(f>>h>>z>>r.xp>>r.xn>>r.yp>>r.yn>>r.cost>>r.diag>>r.op>>r.w>>l[0]>>l[1]>>l[2]>>l[3])
  if(h==targetH&&z==targetZ&&(r.cost||r.op)){if(no==targetI)chosen.insert({r,l});no++;}}if(chosen.size()!=1)abort();
 for(int h=targetH;h==targetH;h++){
  for(int z:{targetZ}){sale[z].clear();raw=angle=ind=ex=0; arm(h,z);
   cerr<<h<<" side "<<z<<" raw "<<raw<<" ang "<<angle<<" embed "<<ind<<" ext "<<ex<<" traces "<<sale[z].size()<<endl;
   for(auto&[key,vs]:pr){cerr<<"profiles "<<vs.size()<<endl;for(auto&vv:vs){for(auto v:vv)cout<<v<<" ";cout<<"\n";}}

  }
 }
}
