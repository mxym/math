#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}U bit(int i){return U(1)<<i;}
const U BM=2047ULL<<28,DM=127ULL<<21,nearM=30|(30ULL<<7)|(30ULL<<14),cm=1|(1ULL<<7)|(1ULL<<14);
int n,ext,sz,lz,Z[56],M[56][56],freq[128],id,par;U g[56],bad[56],dn[56];
int bal(int t,int k){if(k<0)return 99999;if(!k)return t?99999:0;if(t<0)return bal(-t,k);int a=t/k,b=t%k;return a*a*(k-b)+(a+1)*(a+1)*b;}
#include "quadborder.h"
void init(const vector<int>&p){
 memset(freq,0,sizeof freq);int nv=60;for(int m:p){freq[m]++;nv--;}for(int i=0;i<7;i++){int d=6-2*pc(g[i+21]&DM);for(int m:p)d-=(m>>i)&1;freq[1<<i]=d;nv-=d;}freq[0]=nv;for(int i=39;i<n;i++){int m=(g[i]>>21)&127;assert(freq[m]>0);--freq[m];}
 sz=-11;lz=37;for(int i=0;i<n;i++){
  Z[i]=i<21?(i%7>=5?-1:0):i<28?3+pc(g[i]&DM)-pc(g[i]&nearM):i<39?pc(g[i]&DM)-2:2+pc(g[i]&DM)-pc(g[i]&nearM)-2*pc(g[i]&cm);sz-=Z[i];lz-=Z[i]*Z[i];bad[i]=0;dn[i]=0;
  for(int j=0;j<n;j++){M[i][j]=(i==j?14:2-int(g[i]>>j&1))-pc(g[i]&g[j]);if(M[i][j]<0){dn[i]=~0ULL;continue;}if(i!=j&&!M[i][j])bad[i]|=bit(j);}
 }
}
bool setup(){if(lz<bal(sz,ext))return false;for(int i=0;i<n;i++){if(dn[i])return false;int b=M[i][i],d=-4*Z[i]-2;for(U o=g[i];o;o&=o-1)d-=Z[at(o)];if(bal(d,b)+bal(sz-d,ext-b)>lz)return false;}return true;}
bool local(U v){for(U w=v;w;w&=w-1)if(bad[at(w)]&v)return false;for(int i=0;i<n;i++)if(pc(g[i]&v)+int(v>>i&1)>2)return false;return true;}
bool vbound(U v,int z){int sum=0;for(U w=v;w;w&=w-1)sum+=Z[at(w)];int d=-4*z-2-sum,b=14-pc(v);return z*z+bal(d,b)+bal(sz-z-d,ext-1-b)<=lz;}

vector<U> stars[7],trial; struct Star{vector<U> v;vector<int> mt;};
vector<Star> found;int cap[56],fq[128],nbins,nfixed,limit,mode=0;long long calls=0;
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
 int ord[56]={};int k=0;for(U z=nm;z;z&=z-1)ord[at(z)]=k++;for(auto &v:stars)v.clear();
 U rm=0;for(int j=0;j<n;j++)if(M[x][j]>0)rm|=bit(j);
 vector<U> bb[12];int av=(rm>>28)&2047;for(int z=av;;z=(z-1)&av){bb[pc(z)].push_back(U(z)<<28);if(!z)break;}
 U al=rm&~(bit(39)-1)&(bit(n)-1);vector<U> sub;for(U o=al;;o=(o-1)&al){sub.push_back(o);if(!o)break;}
 for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){U w=bit(a)|bit(b)|bit(c);int ce=pc(cm&w);if(ce>1||(w&~rm))continue;int nh=pc(w&nearM);
 for(int m=1;m<128;m++)if(freq[m]&&(m>>t&1)){U u=w|(U(m)<<21);if(u&~rm)continue;int dz=pc(m),z=2+dz-nh-2*ce;
 for(U B:bb[1+ce+dz]){U s=u|B;bool ok=true;for(U o=s;o;o&=o-1)if(bad[at(o)]&s){ok=false;break;}if(!ok)continue;for(U o:sub){U v=s|o;U se=v&g[x];if(pc(se)>1||(se&~nm)||(!se&&nbins==nfixed))continue;ok=true;for(int xa:anchors)if(pc(v&g[21+xa])!=2){ok=false;break;}if(!ok||!local(v)||!vbound(v,z)||!borq[0].good(v)||!borq[1].good(v))continue;stars[se?ord[at(se)]:nfixed].push_back(v);}
 }}}
 sort(stars,stars+nfixed,[](const auto&a,const auto&b){return a.size()<b.size();});for(int j=0;j<nfixed;j++)if(stars[j].empty())return;if(nfixed<nbins&&stars[nfixed].size()<(size_t)(nbins-nfixed))return;copy(M[x],M[x]+n,cap);copy(freq,freq+128,fq);solve(0,0);
}
int main(int argc,char **argv){int na=argc>1?atoi(argv[1]):0;mode=argc>2;string tag;long long total=0,ok=0,kout=0,steps[9]={};while(cin>>tag>>id>>par){assert(tag=="K");vector<int>an(na);for(int &i:an)cin>>i;n=na==0?39:0;if(na>0)cin>>n;assert(n>=39&&n<=54);ext=99-n;for(int i=0;i<n;i++)cin>>g[i];int k;cin>>k;vector<int>p(k);for(int &j:p)cin>>j;total++;init(p);if(!setup()){steps[0]++;continue;}borq[0].prep(false);borq[1].prep(true);vector<Star> best;int mark=-1,step=0;vector<pair<int,int>> ord;for(int t=0;t<4;t++){int x=21+t,u=0;for(U v=g[x];v;v&=v-1)u+=!(g[at(v)]&g[x]);ord.push_back({-u,t});}stable_sort(ord.begin(),ord.end());for(auto [o,t]:ord){int h=0;for(int j=0;j<3;j++)h+=pc(g[21+t]&(30ULL<<(7*j)))==2;if(count(an.begin(),an.end(),t))continue;
  step++;found.clear();limit=!mode?1:mark<0?10000000:best.size();gen(t,an);if(mark<0||found.size()<best.size()){assert(found.size()<10000000);best=found;mark=t;}if(best.empty()){steps[step]++;break;}}
 assert(mark>=0);if(best.empty())continue;ok++;kout+=best.size();if(mode)for(auto &st:best){const auto &v=st.v;cout<<"K "<<id<<' '<<par;for(auto a:an)cout<<' '<<a;cout<<' '<<mark<<' '<<(n+v.size());for(int i=0;i<n;i++){U z=g[i];for(int j=0;j<(int)v.size();j++)if(v[j]&bit(i))z|=bit(n+j);cout<<' '<<z;}for(int k=0;k<(int)v.size();k++)cout<<' '<<(v[k]|(st.mt[k]<0?0:bit(n+st.mt[k])));cout<<' '<<p.size();for(int j:p)cout<<' '<<j;cout<<'\n';}
 }cerr<<"END "<<total<<' '<<ok<<' '<<kout;for(int i=0;i<5;i++)cerr<<' '<<steps[i];cerr<<' '<<calls<<'\n';}
