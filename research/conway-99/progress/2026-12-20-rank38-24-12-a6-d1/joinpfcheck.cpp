#include <array>
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <vector>
#include <numeric>
#include <map>
#include <set>
using namespace std;
using U=uint64_t;struct W{int w[4],p[6],col,vec;unsigned bits;};struct E{int u,v,n,col,x,y;};struct Item{int w,e,l;};int V[4][24],H[2][12],Z[24][24],Q[24][24],D[12][12],R[12][12],i1[24][24],i2[12][12];
int dw,nq=0,nv=0,nums[640], coeff[2401][4],forms[2401][2401],g2[12],g1[12],gvec[12];
vector<W> ws;vector<E> es;vector<Item> src;vector<int> lists[640];array<U,38> mask[2401][7];int dl=2401;int siteq[24][12],totold=0,m0=0;long long scount=0,filter1=0,filtered2=0,prhits=0,binarytest=0,binarypass=0,fpause=0,szsum=0;bool solvefull=true;int mode=0;
void prep(){
 assert(scanf("%d",&dw)==1);assert(dw==4);
 for(auto&row:Z)for(int&v:row)assert(scanf("%d",&v)==1);for(auto&row:D)for(int&v:row)assert(scanf("%d",&v)==1);
 for(auto&row:V)for(int&v:row)assert(scanf("%d",&v)==1);for(auto&row:H)for(int&v:row)assert(scanf("%d",&v)==1);
 for(int i=0;i<24;i++)for(int j=0;j<i;j++){int v=2-Z[i][j]-(i/8==j/8);for(int k=0;k<24;k++)v-=Z[i][k]*Z[j][k];assert(v>=0);Q[i][j]=Q[j][i]=v;if(v){i1[i][j]=i1[j][i]=nq;nums[nq++]=v;}}m0=nq;
 for(int i=0;i<12;i++)for(int j=0;j<i;j++){int v=2-D[i][j]-(i/4==j/4);for(int k=0;k<12;k++)v-=D[i][k]*D[j][k];assert(v>=0);R[i][j]=R[j][i]=v;if(v){i2[i][j]=i2[j][i]=nq;nums[nq++]=v;E e{i,j,v,3*(j/4)+(i/4),0,0};es.push_back(e);}}
 for(int i=0;i<24;i++)for(int j=0;j<12;j++){siteq[i][j]=nq;nums[nq++]=2-(i/8==j/4);}assert(nq<=640);totold=nq;
 for(int a=0;a<24;a++)for(int b=a+1;b<24;b++)if(Q[a][b])for(int c=b+1;c<24;c++)if(Q[a][c]&&Q[b][c])for(int d=c+1;d<24;d++)if(Q[a][d]&&Q[b][d]&&Q[c][d]){
  int w[4]={a,b,c,d};if(a/8==c/8||b/8==d/8)continue;bool ok=true;for(int s=0;s<24;s++)if((s==a||s==b||s==c||s==d)+Z[s][a]+Z[s][b]+Z[s][c]+Z[s][d]>2){ok=false;break;}if(!ok)continue;
  W x{};int k=0,miss[2]{},e=0;for(int s=0;s<3;s++){int cap=2;for(int u:w)cap-=u/8==s;for(int z=0;z<cap;z++)miss[e++]=s;}assert(e==2);x.col=3*miss[0]+miss[1];
  for(int i=0;i<4;i++){x.w[i]=w[i];x.bits|=1u<<w[i];for(int j=0;j<i;j++)x.p[k++]=i1[w[i]][w[j]];}
  int mul=1;for(int j=0;j<4;j++){int f=0;for(int s:w)f+=V[j][s];x.vec+=mul*(f%7);mul*=7;}ws.push_back(x);
 }
 for(int v=0;v<2401;v++){int n=v;for(int k=0;k<4;k++){coeff[v][k]=n%7;n/=7;}}
 for(int v=0;v<2401;v++)for(int u=0;u<2401;u++){int z=0;for(int k=0;k<4;k++)z+=coeff[v][k]*coeff[u][k];z%=7;forms[v][u]=z;mask[v][z][u/64]|=1ULL<<(u%64);}
}
inline bool eqr(int a,int b){return a==b;}
struct Eq{int q,v;};vector<int> order;

int oldQ[36][36];long long ssfail=0,sspass=0,ssuk=0,ssnodes=0,supportbad=0,wipe=0;int capnode=1500;bool allsupport=true;
using VEC=array<uint64_t,9>;int lr5[800][5];
struct Bit{
 using U=uint64_t;int n=0,nw=0,site=0,kcost=0,cap=0,sels[10]{},ss[10]{},nf=0,depth=0;
 int ix[550]{},rem[36]{},t[550][5]{};U own[550]{},need1=0,need2=0;
 VEC bucket[36]{},ban[550]{},all{};bool support[550]{},uk=false;
 void make(int u,const vector<uint64_t>&im,const vector<signed char>&st){site=u;int s1=0;for(int q=0;q<36;q++)if(q!=u&&oldQ[u][q]){rem[q]=oldQ[u][q];if(rem[q]>=1)need1|=1ULL<<q;if(rem[q]==2)need2|=1ULL<<q;}
 for(int j=0;j<(int)im.size();j++)if(st[j]!=1&&(im[j]>>u&1)){
 if(n>=545){n=549;return;}int i=n++;ix[i]=j;own[i]=im[j]^(1ULL<<u);if(st[j]==2){if(nf>=10){nf=11;return;}ss[nf++]=i;}
 U v=own[i];int cnt=0;while(v){int a=__builtin_ctzll(v);v&=v-1;t[i][cnt++]=a;bucket[a][i>>6]|=1ULL<<(i&63);}assert(cnt==5);all[i>>6]|=1ULL<<(i&63);
 }nw=(n+63)/64;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(__builtin_popcountll(own[i]&own[j])>=2)ban[i][j/64]|=1ULL<<(j%64);
 }
 void push(VEC&v,U&u,U&d,int i){U f=own[i]&~d;u&=~f;d&=~own[i];for(int j=0;j<nw;j++)v[j]&=~ban[i][j];while(f){int z=__builtin_ctzll(f);f&=f-1;for(int j=0;j<nw;j++)v[j]&=~bucket[z][j];}}
 bool span(const VEC&vv,U u,U d){U base[36]{};for(int i=0;i<nw;i++){U v=vv[i];while(v){int k=i*64+__builtin_ctzll(v);v&=v-1;U x=own[k];while(x){int z=__builtin_ctzll(x);if(!base[z]){base[z]=x;break;}x^=base[z];}}}U x=u^d;while(x){int z=__builtin_ctzll(x);if(!base[z])return false;x^=base[z];}return true;}
 bool rec(VEC v,U u,U d,int k){if(++kcost>cap){uk=true;return true;}if(!u){assert(k==10);for(int i=0;i<k;i++)support[sels[i]]=true;return true;}U a=u;
 int best=999,b=-1;
 while(a){int j=__builtin_ctzll(a);a&=a-1;int m=0;for(int h=0;h<nw;h++)m+=__builtin_popcountll(v[h]&bucket[j][h]);
 int f=1+int(d>>j&1);if(m<f)return false;int kcost=m-f;if((kcost<best)||(kcost==best&&f==2)){best=kcost;b=j;}}
 if(k>=3&&k<=8&&best>0&&!span(v,u,d))return false;
 for(int z=0;z<nw;z++){U o=v[z]&bucket[b][z];while(o){U one=o&-o;o^=one;int t=64*z+__builtin_ctzll(one);VEC next=v;U U1=u,D1=d;
 push(next,U1,D1,t);sels[k]=t;if(rec(next,U1,D1,k+1))return true;v[z]^=one;}}
 return false;
 }
 bool check(vector<signed char>&st,bool prune,int limit,int &changed){
 if(n==549){ssuk++;return true;}if(nf>10||n<10)return false;
 VEC av=all;U u=need1,d=need2;for(int j=0;j<nf;j++){int i=ss[j];if(!(av[i/64]>>(i%64)&1)|| (own[i]&~u))return false;push(av,u,d,i);sels[j]=i;}
 cap=limit;kcost=0;uk=false;bool ok=rec(av,u,d,nf);ssnodes+=kcost;ssuk+=uk;if(!ok)return false;
 if(!prune)return true;for(int i=0;i<n;i++)if(!support[i]&&(av[i/64]>>(i%64)&1)){
 kcost=0;uk=false;auto next=av;auto u0=u,d0=d;push(next,u0,d0,i);sels[nf]=i;ok=rec(next,u0,d0,nf+1);ssnodes+=kcost;ssuk+=uk;
 if(!ok){if(st[ix[i]]==2)return false;st[ix[i]]=1;changed++;supportbad++;}}
 for(int i=0;i<n;i++)if(!(av[i/64]>>(i%64)&1)&&st[ix[i]]==0){st[ix[i]]=1;changed++;supportbad++;}
 return true;}
};


using PF=array<unsigned char,30>;
struct Profile{int id;vector<unsigned>mask,forced;PF glob;vector<PF>banks[27];};std::map<int,vector<Profile>>allmeta;Profile*META;bool usemeta=false;int kinds[2401],WT[40000];bool legit[40000],compel[40000];int WM[1<<16];long long mpfail=0,mpstar=0;
void loadmeta(const char*path){
 FILE*f=fopen(path,"r");assert(f);int n0;assert(fscanf(f,"%d",&n0)==1&&n0==30);for(int j=0;j<30;j++){int cd=0;for(int k=0;k<4;k++){int v;assert(fscanf(f,"%d",&v)==1);cd=cd*7+v;}kinds[cd]=j;}
 int f1,ix,n,nf;while(fscanf(f,"%d",&f1)==1&&f1>=0){Profile m;m.id=0;assert(fscanf(f,"%d%d%d",&ix,&n,&nf)==3);m.id=ix;
 for(int i=0;i<n;i++){unsigned u;assert(fscanf(f,"%u",&u)==1);m.mask.push_back(u);}for(int i=0;i<nf;i++){unsigned u;assert(fscanf(f,"%u",&u)==1);m.forced.push_back(u);}
 for(int k=0;k<30;k++){int v;assert(fscanf(f,"%d",&v)==1);m.glob[k]=v;}
 for(int c=0;c<27;c++){int z;assert(fscanf(f,"%d",&z)==1);for(int i=0;i<z;i++){PF q{};for(int j=0;j<10;j++){int t;assert(fscanf(f,"%d",&t)==1);q[t]++;}m.banks[c].push_back(q);}}
 allmeta[f1].push_back(m);}fclose(f);
}
void setmeta(int f1,Profile&m){META=&m;std::set<unsigned>S(m.mask.begin(),m.mask.end()),T(m.forced.begin(),m.forced.end());
 for(int i=0;i<(int)ws.size();i++){auto&w=ws[i];legit[i]=S.count(w.bits);compel[i]=T.count(w.bits);if(!legit[i])continue;array<int,4> a{};int cd=0;
 for(int v=0;v<4;v++){int k=w.w[v];for(int z=0;z<4;z++)a[v]=(a[v]+coeff[f1][z]*V[z][k])%7;}sort(a.begin(),a.end());for(int z:a)cd=7*cd+z;WT[i]=kinds[cd];}
}
bool pureprop(const vector<int>&vars,vector<signed char>&st){
 if(!usemeta)return true;int n=vars.size();vector<int> all[30],by[36][30],req[240];std::map<int,int>rid;
 for(int k=0;k<n;k++){auto y=src[vars[k]];auto&w=ws[y.w];auto e=es[y.e];int t=WT[y.w];all[t].push_back(k);for(int u:w.w)by[u][t].push_back(k);by[e.u+24][t].push_back(k);by[e.v+24][t].push_back(k);
 if(compel[y.w]){if(!rid.count(y.w)){int z=rid.size();rid[y.w]=z;}req[rid[y.w]].push_back(k);}}
 if(rid.size()!=META->forced.size())return false;
 bool change=true;while(change){change=false;
 auto test=[&](const vector<int>&a,int lo,int hi){int yes=0,fre=0;for(int j:a){yes+=st[j]==2;fre+=st[j]==0;}if(yes>hi||yes+fre<lo)return false;if(fre&&(yes==hi||yes+fre==lo)){int s=yes==hi?1:2;for(int j:a)if(!st[j]){st[j]=s;change=true;}}return true;};
 for(int t=0;t<30;t++)if(!test(all[t],META->glob[t],META->glob[t]))return false;for(int t=0;t<(int)rid.size();t++)if(!test(req[t],1,1))return false;
 for(int u=0;u<36;u++){int lo[30]{},hi[30]{},mn[30],mx[30]{};fill(mn,mn+30,99);
 for(int t=0;t<30;t++)for(int j:by[u][t]){hi[t]+=st[j]!=1;lo[t]+=st[j]==2;}int ix=u<24?u:24+(u-24)/4;int have=0;for(auto&p:META->banks[ix]){bool ok=true;for(int t=0;t<30;t++)if(p[t]<lo[t]||p[t]>hi[t]){ok=false;break;}if(!ok)continue;have++;for(int t=0;t<30;t++){mn[t]=min<int>(mn[t],p[t]);mx[t]=max<int>(mx[t],p[t]);}}
 if(!have)return false;for(int t=0;t<30;t++)if(!test(by[u][t],mn[t],mx[t]))return false;}
 }return true;
}
struct PBit{
 int stsite,ix[550]{},type[550]{},nn=0,nw=0,nf=0,force[11],walk[10],l[550][6],lim=0,nodes=0;uint64_t masks[550]{};VEC buck[66]{},con[550]{},all{};bool support[550]{},cut=false;
 void make(int u,const vector<int>&vars,const vector<uint64_t>&im,const vector<signed char>&state){stsite=u;
 for(int j=0;j<(int)im.size();j++)if(state[j]!=1&&(im[j]>>u&1)){if(nn>=545){nn=549;return;}int i=nn++;ix[i]=j;type[i]=WT[src[vars[j]].w];masks[i]=im[j]^(1ULL<<u);
 if(state[j]==2){if(nf>=10){nf=11;return;}force[nf++]=i;}
 uint64_t a=masks[i];int z=0;while(a){int k=__builtin_ctzll(a);a&=a-1;l[i][z++]=k;}assert(z==5);l[i][5]=36+type[i];for(int t:l[i])buck[t][i>>6]|=1ULL<<(i%64);all[i>>6]|=1ULL<<(i%64);}
 nw=(nn+63)/64;for(int i=0;i<nn;i++)for(int j=0;j<nn;j++)if(__builtin_popcountll(masks[i]&masks[j])>=2)con[i][j>>6]|=1ULL<<(j%64);
 }
 using Need=array<unsigned char,66>;
 void push(VEC&v,Need&need,int i){for(int a=0;a<nw;a++)v[a]&=~con[i][a];for(int t:l[i]){assert(need[t]);if(!--need[t])for(int a=0;a<nw;a++)v[a]&=~buck[t][a];}}
 bool rec(VEC v,Need need,int k){if(++nodes>lim){cut=true;return true;}if(k==10){for(int i=0;i<k;i++)support[walk[i]]=true;return true;}
 int b=-1,bc=999;for(int j=0;j<66;j++)if(need[j]){int m=0;for(int z=0;z<nw;z++)m+=__builtin_popcountll(v[z]&buck[j][z]);if(m<need[j])return false;int a=m-need[j];if(a<bc){b=j;bc=a;}}
 assert(b>=0);for(int z=0;z<nw;z++){auto op=v[z]&buck[b][z];while(op){auto one=op&-op;op^=one;int i=64*z+__builtin_ctzll(one);VEC vv=v;Need nn=need;push(vv,nn,i);walk[k]=i;if(rec(vv,nn,k+1))return true;v[z]^=one;}}return false;}
 bool run(vector<signed char>&st,bool prune,int budget,int&changed){
 if(nn==549){ssuk++;return true;}if(nf>10||nn<10)return false;int u=stsite,ii=u<24?u:24+(u-24)/4;int freq[30]{},yes[30]{};for(int i=0;i<nn;i++){freq[type[i]]++;yes[type[i]]+=st[ix[i]]==2;}
 bool any=false;for(auto &pf:META->banks[ii]){
 bool ok=true;for(int t=0;t<30;t++)if(yes[t]>pf[t]||freq[t]<pf[t])ok=false;if(!ok)continue;
 Need need{};VEC a=all;for(int j=0;j<36;j++)need[j]=oldQ[u][j];for(int t=0;t<30;t++){need[36+t]=pf[t];if(!pf[t])for(int j=0;j<nw;j++)a[j]&=~buck[36+t][j];}
 for(int j=0;j<nf;j++){int i=force[j];if(!(a[i>>6]>>(i%64)&1)){ok=false;break;}push(a,need,i);walk[j]=i;}if(!ok)continue;
 nodes=0;cut=false;lim=budget;bool r=rec(a,need,nf);ssnodes+=nodes;if(cut){ssuk++;for(int j=0;j<nf;j++)support[force[j]]=true;}if(!r)continue;any=true;if(!prune)return true;
 for(int i=0;i<nn;i++)if(!support[i]&&(a[i>>6]>>(i%64)&1)){VEC b=a;auto n2=need;push(b,n2,i);walk[nf]=i;nodes=0;cut=false;r=rec(b,n2,nf+1);ssnodes+=nodes;if(cut){ssuk++;support[i]=true;}}
 }
 if(!any)return false;if(prune)for(int i=0;i<nn;i++)if(!support[i]){if(st[ix[i]]==2)return false;st[ix[i]]=1;supportbad++;changed++;}
 return true;
 }
};

void filter2(int f1,const vector<int>&fgroup){
 for(int q=0;q<nq;q++)lists[q].clear();src.clear();
 for(int w=0;w<(int)ws.size();w++){const W&x=ws[w];if(usemeta&&!legit[w])continue;int r=7-forms[x.vec][f1];if(r==7)r=0;
 for(int e=0;e<(int)es.size();e++){const E&y=es[e];if(y.col!=x.col||y.x!=r)continue;
  int n=src.size();src.push_back({w,e,7-y.y==7?0:7-y.y});for(int p:x.p)lists[p].push_back(n);
  lists[i2[y.u][y.v]].push_back(n);for(int s:x.w){lists[siteq[s][y.u]].push_back(n);lists[siteq[s][y.v]].push_back(n);}
 }}
 for(int q=0;q<nq;q++)if((int)lists[q].size()<nums[q])return;filter1++;
 order.resize(nq);iota(order.begin(),order.end(),0);sort(order.begin(),order.end(),[&](int a,int b){return lists[a].size()-nums[a]<lists[b].size()-nums[b];});
 array<U,38> alive{};for(int s:fgroup)alive[s/64]|=1ULL<<(s%64);
 for(int q:order){const auto&L=lists[q];bool any=false;for(int l=0;l<38;l++)if(alive[l]){
  U a=0,b=0,cur=alive[l];if(nums[q]==1){for(int i:L){auto s=src[i];a|=mask[ws[s.w].vec][s.l][l];if((a&cur)==cur)break;}alive[l]&=a;}
  else{for(int i:L){auto s=src[i];U k=mask[ws[s.w].vec][s.l][l];b|=a&k;a|=k;if((b&cur)==cur)break;}alive[l]&=b;}
  any|=bool(alive[l]);}if(!any)return;}
 vector<int> ff;for(int s:fgroup)if(alive[s/64]>>(s%64)&1)ff.push_back(s);filtered2+=ff.size();
 long long priorX=ssfail,priorY=sspass;
 // Actual simultaneous site-pair coverage using distinct big words counted via incidence variables. Other assignments of same word excluded once a choice is fixed.
 for(int f:ff){
 vector<int> variables;for(int i=0;i<(int)src.size();i++)if(forms[ws[src[i].w].vec][f]==src[i].l)variables.push_back(i);
 szsum+=variables.size();int n=variables.size();vector<vector<int>> gp(nq), conflicts(n);vector<signed char> st(n);vector<uint64_t> im(n);
 for(int k=0;k<n;k++){auto &y=src[variables[k]];auto &x=ws[y.w];auto &e=es[y.e];for(int p:x.p)gp[p].push_back(k);gp[i2[e.u][e.v]].push_back(k);
 for(int v:x.w){gp[siteq[v][e.u]].push_back(k);gp[siteq[v][e.v]].push_back(k);}im[k]=uint64_t(x.bits)|(1ULL<<(24+e.u))|(1ULL<<(24+e.v));}
 auto test=[&](){for(int j=0;j<n;j++)if(st[j]==2)for(int l=0;l<n;l++)if(l!=j&&st[l]!=1&&__builtin_popcountll(im[j]&im[l])>=3){if(st[l]==2)return false;st[l]=1;}bool change=true;while(change){change=false;vector<int>force;
  for(int k:order){int pos=0,free=0;for(int j:gp[k]){pos+=(st[j]==2);free+=(st[j]==0);}
  if(pos>nums[k]||pos+free<nums[k])return false;
  if(free&&(pos==nums[k]||pos+free==nums[k])){int val=(pos==nums[k]?1:2);for(int j:gp[k])if(!st[j]){st[j]=val;if(val==2)force.push_back(j);change=true;}}}
  for(int j:force)for(int k=0;k<n;k++)if(k!=j&&st[k]!=1&&__builtin_popcountll(im[j]&im[k])>=3){if(st[k]==2)return false;st[k]=1;change=true;}
 }return true;};
 if(!test())continue;if(usemeta&&(!pureprop(variables,st)||!test())){mpfail++;continue;}prhits++;bool ok=true;int iz[36],sz[36]{};iota(iz,iz+36,0);for(int k=0;k<n;k++)if(st[k]!=1){auto v=im[k];while(v){int q=__builtin_ctzll(v);v&=v-1;sz[q]++;}}
 sort(iz,iz+36,[&](int a,int b){return sz[a]<sz[b];});
 for(int pass=0;pass<5&&ok;pass++){int changed=0;for(int z:iz){if(usemeta){PBit ss;ss.make(z,variables,im,st);if(!ss.run(st,pass>0,pass==0?1200:capnode,changed)){ok=false;break;}}else {Bit ss;ss.make(z,im,st);if(!ss.check(st,pass>0,pass==0?8000:capnode,changed)){ok=false;break;}}}
 if(!ok)break;if(pass==0&&allsupport)continue;if(!changed)break;if((usemeta&&!pureprop(variables,st))||!test()){ok=false;wipe++;break;}}
 if(!ok){ssfail++;continue;}sspass++;if(sspass<=20)printf("OPENM %d %d %d %lu\n",f1,f,n,count(st.begin(),st.end(),2));
 }
printf("FSTEP %d %lu %lu %lu %lld %lld\n",f1,src.size(),fgroup.size(),ff.size(),ssfail-priorX,sspass-priorY);fflush(stdout);
}
unsigned scale(unsigned f,int a){int s=0,m=1;for(int j=0;j<4;j++){s+=m*(a*coeff[f][j]%7);m*=7;}return s;}
int main(int argc,char**argv){assert(argc>=4);int lo=atoi(argv[1]),hi=atoi(argv[2]),sg=atoi(argv[3]);prep();for(int i=0;i<36;i++)for(int j=0;j<36;j++)if(i!=j){if(i<24&&j<24)oldQ[i][j]=Q[i][j];else if(i>=24&&j>=24)oldQ[i][j]=R[i-24][j-24];else {int a=min(i,j),b=max(i,j)-24;oldQ[i][j]=2-(a/8==b/4);}}if(argc>4)mode=atoi(argv[4]); // mode=2: projection to the whole small 2-space; mode=1: one small relation plus a pure big line
 if(argc>5)capnode=atoi(argv[5]);if(argc>6)allsupport=atoi(argv[6]);vector<int> normf;int fs=0;if(scanf("%d",&fs)==1){for(int t=0;t<fs;t++){int x;assert(scanf("%d",&x)==1);normf.push_back(x);}}if(argc>7){usemeta=true;loadmeta(argv[7]);assert(mode==1);}int a=sg%7,b=sg/7;for(int i=0;i<12;i++){g1[i]=mode==1?0:H[0][i];g2[i]=mode==1?(a*H[0][i]+b*H[1][i])%7:H[1][i];}
 for(E&e:es){e.x=(g1[e.u]+g1[e.v])%7;e.y=(g2[e.u]+g2[e.v])%7;}
 for(int f1=lo;f1<hi;f1++){if(!f1||(!normf.empty()&&find(normf.begin(),normf.end(),f1)==normf.end()))continue;if(mode==1){int z=0;while(!coeff[f1][z])z++;if(coeff[f1][z]!=1)continue;}
 vector<int> ff;int piv=0;while(!coeff[f1][piv])piv++;
 for(int i=1;i<2401;i++){bool same=false;for(int a=0;a<7;a++)same|=(scale(f1,a)==i);if(same)continue;if(mode==1&&coeff[i][piv])continue;ff.push_back(i);}
 if(usemeta){for(auto&m:allmeta[f1]){setmeta(f1,m);printf("META %d %d\n",f1,m.id);scount+=ff.size();filter2(f1,ff);}}else{scount+=ff.size();filter2(f1,ff);}
 }
 printf("PROFILEFAIL %lld\n",mpfail);printf("ACSTARS %lld %lld %lld %lld %lld %lld\n",ssfail,sspass,ssuk,ssnodes,supportbad,wipe);printf("SUMMARYJOIN %d %d %d %d %lld %lld %lld %lld %lld\n",mode,lo,hi,sg,scount,filter1,filtered2,prhits,szsum);
}
