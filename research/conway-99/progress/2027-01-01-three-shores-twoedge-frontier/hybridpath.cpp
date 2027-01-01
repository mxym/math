#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}U bit(int i){return U(1)<<i;}
const U BM=2047ULL<<28,DM=127ULL<<21,nearM=30|(30ULL<<7)|(30ULL<<14),cm=1|(1ULL<<7)|(1ULL<<14);
int n,ext,sz,lz,Z[60],M[60][60],freq[128],id,par;U g[60],bad[60],dn[60];
int bal(int t,int k){if(k<0)return 99999;if(!k)return t?99999:0;if(t<0)return bal(-t,k);int a=t/k,b=t%k;return a*a*(k-b)+(a+1)*(a+1)*b;}
// Necessary integer Schur inequalities. A double inverse approximation only selects an integer matrix B.
struct Bord{
 long long D,N[60][60],r[60],sum,base;int j,l;
 void prep(bool h){
  int A[60][60],perm[60];double Q[60][60]={},C[60][60]={};j=h?-2:1;l=h?11:-9;int diag=h?44:27;
  for(int i=0;i<n;i++){perm[i]=i;for(int k=0;k<n;k++)Q[i][k]=A[i][k]=diag*(i==k)+j+l*int(g[i]>>k&1);}
  int b=0;for(;b<n;b++){int p=b;for(int i=b+1;i<n;i++)if(Q[i][i]>Q[p][p])p=i;if(Q[p][p]<1e-7)break;if(p!=b){swap(perm[b],perm[p]);for(int i=0;i<n;i++)swap(Q[i][b],Q[i][p]);for(int i=0;i<n;i++)swap(Q[b][i],Q[p][i]);}
  double iv=1/Q[b][b];for(int i=b+1;i<n;i++){double d=iv*Q[b][i];for(int k=i;k<n;k++)Q[k][i]=Q[i][k]-=d*Q[b][k];}
  }
  double mx=.00000001;
  for(int z=0;z<b;z++){double t[60]={};t[z]=1;
  for(int i=0;i<b;i++)for(int k=i+1;k<b;k++)t[k]-=t[i]*Q[i][k]/Q[i][i];
  for(int i=b-1;i>=0;i--){for(int k=i+1;k<b;k++)t[i]-=Q[i][k]*t[k];t[i]/=Q[i][i];}
  for(int i=0;i<b;i++){C[perm[i]][perm[z]]=t[i];mx=max(mx,abs(t[i]));}}
  D=max(1,min(8192,int(min(8192.,1999./mx))));long long B[60][60],H[60][60]={};
  for(int i=0;i<n;i++)for(int k=0;k<n;k++)B[i][k]=llround(max(-2000.,min(2000.,C[i][k]*D)));
  for(int i=0;i<n;i++)for(int k=0;k<n;k++){long long a=A[i][k];for(int v=0;v<n;v++)H[i][v]+=a*B[k][v];}
  sum=0;for(int i=0;i<n;i++){r[i]=0;for(int k=0;k<n;k++){long long v=(B[i][k]+B[k][i])*D;for(int u=0;u<n;u++)v-=B[u][i]*H[u][k];N[i][k]=v;r[i]+=v;}sum+=r[i];}
  base=(diag+j)*D*D-j*j*sum;
 }
 bool good(U v) const{
  long long t=base;for(U o=v;o;o&=o-1){int i=at(o);t-=2*j*l*r[i];t-=l*l*N[i][i];for(U s=o&(o-1);s;s&=s-1)t-=2*l*l*N[i][at(s)];}
  return t>=0;
 }
};Bord borq[2];

void init(const vector<int>&p){
 memset(freq,0,sizeof freq);int nv=60;for(int m:p){freq[m]++;nv--;}for(int i=0;i<7;i++){int d=6-2*pc(g[i+21]&DM);for(int m:p)d-=(m>>i)&1;freq[1<<i]=d;nv-=d;}freq[0]=nv;for(int i=39;i<n;i++){int m=(g[i]>>21)&127;assert(freq[m]>0);--freq[m];}
 sz=-11;lz=37;for(int i=0;i<n;i++){
  Z[i]=i<21?(i%7>=5?-1:0):i<28?3+pc(g[i]&DM)-pc(g[i]&nearM):i<39?pc(g[i]&DM)-2:2+pc(g[i]&DM)-pc(g[i]&nearM)-2*pc(g[i]&cm);sz-=Z[i];lz-=Z[i]*Z[i];bad[i]=0;dn[i]=0;
  for(int j=0;j<n;j++){M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);if(M[i][j]<0){dn[i]=~0ULL;continue;}if(i!=j&&!M[i][j])bad[i]|=bit(j);}
 }
}
bool setup(){if(lz<bal(sz,ext))return false;for(int i=0;i<n;i++){if(dn[i])return false;int b=M[i][i],d=-4*Z[i]-2;for(U o=g[i];o;o&=o-1)d-=Z[at(o)];if(bal(d,b)+bal(sz-d,ext-b)>lz)return false;}return true;}
bool local(U v){for(U w=v;w;w&=w-1)if(bad[at(w)]&v)return false;int twice=0;for(int i=0;i<n;i++){int d=pc(g[i]&v);if(v>>i&1){if(d>1)return false;twice+=d;}else if(d>2)return false;}return 2*pc(v)-twice<=14;}
bool vbound(U v,int z){int sum=0;for(U w=v;w;w&=w-1)sum+=Z[at(w)];int d=-4*z-2-sum,b=14-pc(v);return z*z+bal(d,b)+bal(sz-z-d,ext-1-b)<=lz;}

// Mandatory singleton rows whose known D signature has at least two elements.
struct Rare{U v;int z,m;long long r[2];};
long long qbil(Bord &B,U u,U w){
 long long v=B.sum*B.j*B.j;for(U s=u;s;s&=s-1)v+=B.j*B.l*B.r[at(s)];for(U s=w;s;s&=s-1)v+=B.j*B.l*B.r[at(s)];for(U s=u;s;s&=s-1)for(U t=w;t;t&=t-1)v+=B.l*B.l*B.N[at(s)][at(t)];return v;
}
bool rrpair(const Rare &u,const Rare &v){
 if(u.v==v.v)return false;
 int sh=pc(u.v&v.v);if(sh>2)return false;
 // M must pay the outer products of two distinct remaining vertices.
 for(U s=u.v&v.v;s;s&=s-1)for(U w=s;w;w&=w-1)if(M[at(s)][at(w)]<2)return false;
 for(int adj=0;adj<=1;adj++){if(sh+adj>2)continue;bool ok=true;if(adj){
  for(U s=u.v;s;s&=s-1){int k=at(s);if(pc(v.v&g[k])+int(v.v>>k&1)>1){ok=false;break;}}
  for(U s=v.v;s;s&=s-1){int k=at(s);if(pc(u.v&g[k])+int(u.v>>k&1)>1){ok=false;break;}}}
 if(!ok)continue;for(int h=0;h<2;h++){auto&B=borq[h];long long xy=B.D*B.D*(B.j+B.l*adj)-qbil(B,u.v,v.v);if((__int128)xy*xy>(__int128)u.r[h]*v.r[h]){ok=false;break;}}if(ok)return true;
 }return false;
}
// Candidate t of degree two in D, from one matched x and one isolated y.
bool path236(U v,int m){
 if(pc(m)!=2||pc(m&15)!=1)return true;
 int x=21+at(m&15),mate=21+((x-21)^1);
 U J=(U(m)<<21)|bit(mate)|bit(n),gg[60];int P[60],pos=0,sg=0,db=0;
 for(int i=0;i<n;i++)gg[i]=g[i]|(v>>i&1)*bit(n);gg[n]=v;
 for(int i=0;i<=n;i++){int Y=i<21?-(i%7!=0):i<28?1:i<39?-1:0;
  int h=P[i]=3*int(J>>i&1)-pc(gg[i]&J)-Y;if(h>1||h< -2)return false;
  pos+=h==1;sg+=h==-1;db+=h==-2;}
 int d=7-pos-db,b=29-3*(7-pos)-sg,L=98-n;if(d<0||7-pos>1||b<0||d+b>L)return false;
 int r=0;for(U t=J;t;t&=t-1){int i=at(t);for(U w=t&(t-1);w;w&=w-1){int j=at(w);int q=2-int(gg[i]>>j&1)-pc(gg[i]&gg[j]);if(q<0)return false;r+=q;}}if(r!=d)return false;
 int used=0;for(int t=1;t<128;t++){int k=pc(U(t)&(J>>21)&127);if(k>=2)used+=(freq[t]-int(t==m))*(k-1);}if(used>d)return false;
 for(int i=0;i<=n;i++){
  int h=-4*P[i]-4,k=14-pc(gg[i]);if(k<0)return false;for(U w=gg[i];w;w&=w-1)h-=P[at(w)];
  bool ok=false;for(int j=0;j<=min(k,d);j++){int a=-h-2*j;if(a>=0&&a<=b&&a<=k-j&&k-j-a<=L-b-d)ok=true;}if(!ok)return false;
 }return true;
}
vector<Rare> raregen(int m){
 U rm=bit(n)-1;for(int i=0;i<7;i++)if(m>>i&1){U ok=0;for(int k=0;k<n;k++)if(M[21+i][k]>0)ok|=bit(k);rm&=ok;}
 vector<U> bs[12];int av=(rm>>28)&2047;for(int q=av;;q=(q-1)&av){bs[pc(q)].push_back(U(q)<<28);if(!q)break;}
 vector<Rare> out;U al=rm&~(bit(39)-1)&(bit(n)-1);
 for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){U w=bit(a)|bit(b)|bit(c);int ce=pc(w&cm);if(ce>1||(w&~rm))continue;U q=w|(U(m)<<21);if(q&~rm)continue;int zz=2+pc(m)-pc(w&nearM)-2*ce;
 for(U b0:bs[1+pc(m)+ce])for(U o=al;;o=(o-1)&al){U v=q|b0|o;if(local(v)&&vbound(v,zz)&&borq[0].good(v)&&borq[1].good(v)&&path236(v,m)){Rare t{v,zz,m,{0,0}};for(int h=0;h<2;h++){auto &B=borq[h];t.r[h]=(h?42:28)*B.D*B.D-qbil(B,v,v);assert(t.r[h]>=0);}out.push_back(t);}if(!o)break;}
 }return out;
}
bool rarecheck(){vector<vector<Rare>> rs;for(int m=1;m<128;m++)if(pc(m)>=2&&freq[m]){auto z=raregen(m);if((int)z.size()<freq[m])return false;for(int i=0;i<freq[m];i++)rs.push_back(z);}
 if(rs.size()<=1)return true;sort(rs.begin(),rs.end(),[](auto&a,auto&b){return a.size()<b.size();});int budget=300;for(auto &u:rs[0])for(auto &v:rs[1]){if(--budget<0)return true;if(!rrpair(u,v))continue;if(rs.size()==2)return true;for(auto &w:rs[2]){if(--budget<0)return true;if(rrpair(w,u)&&rrpair(w,v))return true;}}return false;
}


vector<U> stars[7],trial; struct Star{vector<U> v;vector<int> mt;};
vector<Star> found;int cap[60],fq[128],nbins,nfixed,limit,mode=0;long long calls=0;
void leaf(){
 int m=nbins-nfixed;assert(m==0||m==2||m==4);vector<int> o;for(int i=nfixed;i<nbins;i++)o.push_back(i);
 do{bool ord=true;for(int i=0;i<m;i+=2)if(o[i]>=o[i+1]||(i&&o[i]<o[i-2]))ord=false;if(!ord)continue;
 vector<int> mt(nbins,-1);bool good=true;for(int a=0;a<m;a+=2){int i=o[a],j=o[a+1];U v=trial[i],w=trial[j];if(pc(v&w)>1){good=false;break;}
 for(U p=w;p;p&=p-1){int k=at(p);if(pc(v&g[k])+int(v>>k&1)>1){good=false;break;}}
 for(U p=v;p;p&=p-1){int k=at(p);if(pc(w&g[k])+int(w>>k&1)>1){good=false;break;}}
 if(!good)break;mt[i]=j;mt[j]=i;}
 if(good){found.push_back({trial,mt});if((int)found.size()>=limit)return;}
 }while(next_permutation(o.begin(),o.end()));
}
bool solve(int j,int from){calls++;int left=nbins-j;U mandatory=0,allowed=0;for(int a=0;a<n;a++){if(cap[a]<0||cap[a]>left)return false;if(cap[a])allowed|=bit(a);if(left&&cap[a]==left)mandatory|=bit(a);}if(!left){leaf();return (int)found.size()>=limit;}
 int b=min(j,nfixed);int kmax=stars[b].size();for(int k= j>nfixed?from:0;k<kmax;k++){U v=stars[b][k];if((v&mandatory)!=mandatory||(v&~allowed))continue;int z=(v>>21)&127;if(!fq[z])continue;bool ok=true;for(U w:trial)if(pc(w&v)>2){ok=false;break;}if(!ok)continue;for(U w=v;w;w&=w-1)cap[at(w)]--;fq[z]--;trial.push_back(v);ok=solve(j+1,k+1);for(U w=v;w;w&=w-1)cap[at(w)]++;fq[z]++;trial.pop_back();if(ok)return true;}return false;}
void gen(int t,const vector<int>&anchors){
 int x=21+t;U nm=0;for(U o=g[x];o;o&=o-1){int i=at(o);if(!pc(g[i]&g[x]))nm|=bit(i);}
 nbins=M[x][x];assert(nbins<=4);nfixed=pc(nm);if(nfixed>nbins||(nbins-nfixed)%2)return;
 int ord[60]={};int k=0;for(U z=nm;z;z&=z-1)ord[at(z)]=k++;for(auto &v:stars)v.clear();
 U rm=0;for(int j=0;j<n;j++)if(M[x][j]>0)rm|=bit(j);
 vector<U> bb[12];int av=(rm>>28)&2047;for(int z=av;;z=(z-1)&av){bb[pc(z)].push_back(U(z)<<28);if(!z)break;}
 U al=rm&~(bit(39)-1)&(bit(n)-1);vector<U> sub;for(U o=al;;o=(o-1)&al){sub.push_back(o);if(!o)break;}
 vector<int> marks;for(int m=1;m<128;m++)if(freq[m]&&(m>>t&1))marks.push_back(m);for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){U w=bit(a)|bit(b)|bit(c);int ce=pc(cm&w);if(ce>1||(w&~rm))continue;int nh=pc(w&nearM);
 for(int m:marks){U u=w|(U(m)<<21);if(u&~rm)continue;int dz=pc(m),z=2+dz-nh-2*ce;
 for(U B:bb[1+ce+dz]){U s=u|B;bool ok=true;for(U o=s;o;o&=o-1)if(bad[at(o)]&s){ok=false;break;}if(!ok)continue;for(U o:sub){U v=s|o;U se=v&g[x];if(pc(se)>1||(se&~nm)||(!se&&nbins==nfixed))continue;ok=true;for(int xa:anchors)if(pc(v&g[21+xa])!=2){ok=false;break;}if(!ok||!local(v)||!vbound(v,z)||!borq[0].good(v)||!borq[1].good(v))continue;stars[se?ord[at(se)]:nfixed].push_back(v);}
 }}}
 sort(stars,stars+nfixed,[](const auto&a,const auto&b){return a.size()<b.size();});for(int j=0;j<nfixed;j++)if(stars[j].empty())return;if(nfixed<nbins&&stars[nfixed].size()<(size_t)(nbins-nfixed))return;copy(M[x],M[x]+n,cap);copy(freq,freq+128,fq);solve(0,0);
}
using I=long long;int ord[60];int check(int h){
 double T[60][60]={},y[60]={};int q[60]={};for(int i=0;i<n;i++){ord[i]=i;for(int j=0;j<n;j++){int b=(g[i]>>j)&1;T[i][j]=h?(44*(i==j)+11*b-2):(27*(i==j)-9*b+1);}}
 for(int r=0;r<n;r++){int p=r;double mx=T[r][r];int z=-1;for(int i=r;i<n;i++){if(T[i][i]<-.0001){z=i;break;}if(T[i][i]>mx){p=i;mx=T[i][i];}}
 if(z>=0)y[z]=1;
 else if(mx<.0000001){for(int i=r;i<n&&z<0;i++)for(int j=r;j<i;j++)if(T[i][i]+T[j][j]<2*abs(T[i][j])-.001){z=i;y[i]=1;y[j]=T[i][j]>0?-1:1;break;}if(z<0)return false;}
 if(z>=0){
 for(int j=r-1;j>=0;j--){double v=0;for(int k=j+1;k<n;k++)v+=y[k]*T[j][k];y[j]=-v/T[j][j];}double v=0;for(int i=0;i<n;i++)v=max(v,abs(y[i]));for(int s=50;s<=100000;s*=10){I sum=0,nm=0,ed=0;for(int i=0;i<n;i++)q[ord[i]]=llround(y[i]*s/v);for(int i=0;i<n;i++){sum+=q[i];nm+=I(q[i])*q[i];for(U u=g[i]&((1ULL<<i)-1);u;u&=u-1)ed+=I(q[i])*q[__builtin_ctzll(u)];}I ex=h?44*nm+22*ed-2*sum*sum:27*nm-18*ed+sum*sum;if(ex<0)return true;}return false;}
 if(r!=p){swap(ord[r],ord[p]);for(int j=0;j<n;j++)swap(T[r][j],T[p][j]);for(int i=0;i<n;i++)swap(T[i][r],T[i][p]);}
 double iv=1./T[r][r];for(int i=r+1;i<n;i++){double c=iv*T[r][i];for(int j=i;j<n;j++)T[j][i]=T[i][j]-=c*T[r][j];}
 }return false;
}

vector<int> deck,anc;long long hist[26]={};int capnodes;long long totalnode=0,budget=0;
bool dfs(int h){
 assert(n>=39&&n<=58);
 ++totalnode;if(budget++>capnodes){hist[25]++;return true;}
 hist[n-39]++;if(check(0)||check(1))return false;
 ext=99-n;init(deck);if(!setup())return false;
 int np=0,nn=0;for(int i=0;i<n;i++){if(abs(Z[i])>3)return false;if(Z[i]>=2)np++;if(Z[i]<=-2)nn++;
  for(int j=0;j<i;j++)if((g[i]>>j&1)&&((Z[i]>=2&&Z[j]>=2)||(Z[i]<=-2&&Z[j]<=-2)))return false;}
 if(np>2||nn>2)return false;
 borq[0].prep(false);borq[1].prep(true);
 vector<U> rv;int bestn=999999;int rm=-1;for(int m=1;m<128;m++)if(pc(m)>=2&&freq[m]){
  auto x=raregen(m);vector<U> ys;for(auto &q:x){if(q.z>=2&&np==2)continue;if(q.z<=-2&&nn==2)continue;bool good=true;for(int i=0;i<n;i++)if((q.v>>i&1)&&((q.z>=2&&Z[i]>=2)||(q.z<=-2&&Z[i]<=-2)))good=false;if(!good)continue;
   for(int a:anc)if(pc(q.v&g[21+a])!=2)good=false;if(good)ys.push_back(q.v);}
  if((int)ys.size()<freq[m])return false;if((int)ys.size()<bestn){bestn=ys.size();rv=std::move(ys);rm=m;}
 }
 if(anc.size()==4&&rm<0){hist[24]++;return true;}
 vector<Star> bs;int root=-1;vector<pair<int,int>> order;
 for(int t=0;t<4;t++)if(!count(anc.begin(),anc.end(),t)){int k=21+t,u=0;for(U v=g[k];v;v&=v-1)u+=!(g[at(v)]&g[k]);order.push_back({-u,t});}
 stable_sort(order.begin(),order.end());
 if(!order.empty())for(int cutoff=1;true;cutoff=4*cutoff+1){assert(cutoff<=9999999);int possible=0;
  for(auto [w,t]:order){found.clear();limit=min(bestn,cutoff);gen(t,anc);if(found.empty())return false;if((int)found.size()<limit){bs=std::move(found);root=t;bestn=bs.size();}if((int)found.size()>=limit)possible++;}
  if(root>=0||rm>=0&&bestn<=cutoff)break;
 }
 int oldn=n;U old[60];copy(g,g+n,old);
 if(root<0){assert(rm>=0);for(auto v:rv){n=oldn+1;copy(old,old+oldn,g);for(U s=v;s;s&=s-1)g[at(s)]|=bit(oldn);g[oldn]=v;if(dfs(h+1)){n=oldn;copy(old,old+n,g);return true;}}}
 else {anc.push_back(root);for(auto &st:bs){int k=st.v.size();n=oldn+k;copy(old,old+oldn,g);for(int j=0;j<k;j++){U v=st.v[j];for(U r=v;r;r&=r-1)g[at(r)]|=bit(oldn+j);g[oldn+j]=v|(st.mt[j]<0?0:bit(oldn+st.mt[j]));}if(dfs(h+1)){n=oldn;copy(old,old+n,g);anc.pop_back();return true;}}anc.pop_back();}
 n=oldn;copy(old,old+n,g);return false;
}
int main(int argc,char**argv){capnodes=argc>1?atoi(argv[1]):99999999;long long p=0,v=0;string line;while(getline(cin,line)){istringstream f(line);string t;f>>t>>id>>par;assert(t=="K");n=39;for(int j=0;j<n;j++)f>>g[j];int k;f>>k;deck.resize(k);for(int &q:deck)f>>q;anc.clear();budget=0;p++;if(dfs(0)){cout<<line<<'\n';v++;}}cerr<<"END "<<p<<' '<<v<<' '<<totalnode;for(int i=0;i<26;i++)cerr<<' '<<hist[i];cerr<<'\n';}
