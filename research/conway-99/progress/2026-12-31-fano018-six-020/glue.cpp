#include <bits/stdc++.h>
using namespace std; using u=uint32_t; using l=unsigned long long;
typedef array<u,26> G;
int pc(u z){return __builtin_popcount(z);}int bit(u z,int j){return z>>j&1;}int dot(int x,int y){return pc((x+1)&(y+1))%2;}
void ed(G&g,int i,int j){g[i]|=1u<<j;g[j]|=1u<<i;}
bool valid(const G&g){for(int i=0;i<26;i++)for(int j=0;j<i;j++)if(pc(g[i]&g[j])>2-bit(g[i],j))return false;return true;}
vector<int> ids(u m){vector<int> s;for(int i=0;i<26;i++)if(bit(m,i))s.push_back(i);return s;}
array<l,11> cnt{};using six=array<int,6>;
vector<six> fill(const vector<int>&dirs,const array<int,7>&ct,int blank){
 vector<int> w;array<int,7>t=ct;vector<six> o;
 for(int i:dirs){if(t[i]<0)return {};for(int j=0;j<t[i];j++)w.push_back(i);}
 if(blank!=-1)w.push_back(7);
 if(w.size()!=6)return {};sort(w.begin(),w.end());
 do{if(blank!=-1&&w[blank]!=7)continue;six v;copy(w.begin(),w.end(),v.begin());o.push_back(v);}while(next_permutation(w.begin(),w.end()));return o;
}
void build(int cid,const array<int,9>&cf,int pa,int na,int tp,const array<int,3>&fm,const array<int,3>&fn,ostream* save){
 auto P=ids(pa),N=ids(na),ip=ids(511^pa),in=ids(511^na);
 G g{};for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(dot(i,j))ed(g,i,j+7);
 array<int,18>b{};for(int j=0;j<3;j++)b[P[j]]=fm[j],b[9+N[j]]=7+fn[j];for(int j=0;j<6;j++)b[ip[j]]=14+j,b[9+in[j]]=20+j;
 for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(bit(cf[i],j))ed(g,b[i],b[9+j]);
 if(!valid(g))return;cnt[1]++;
 int mp=0,mn=0;for(int i:fm)mp|=1<<i;for(int j:fn)mn|=1<<j;
 auto fp=ids(127^mp),ng=ids(127^mn);int zp=-1,zn=-1;
 for(int i=0;i<6;i++){if(!(g[14+i]&(mn<<7)))zp=i;if(!(g[20+i]&mp))zn=i;}
 for(int extra=0;extra<=(tp==7);extra++){
  auto xp=extra?ng:vector<int>{-1};auto xn=extra?fp:vector<int>{-1};
  for(int vp:xp)for(int vn:xn){G base=g;
   if(extra){ed(base,zp+14,vp+7);ed(base,zn+20,vn);if(!valid(base))continue;}
   array<int,7>cp{},cn{};for(int i:fp)cp[i]=pc(g[i]&(mn<<7))+(vn==i);
   for(int j:ng)cn[j]=pc(g[j+7]&mp)+(vp==j);
   auto p=fill(fp,cp,extra?-1:zp),n=fill(ng,cn,extra?-1:zn);
   vector<six> a,bn;for(auto &s:p){G gg=base;for(int i=0;i<6;i++)if(s[i]<7)ed(gg,14+i,s[i]);if(valid(gg))a.push_back(s);}
   for(auto &s:n){G gg=base;for(int i=0;i<6;i++)if(s[i]<7)ed(gg,20+i,7+s[i]);if(valid(gg))bn.push_back(s);}
   cnt[2]+=p.size()*n.size();cnt[3]+=a.size()*bn.size();
   for(auto&s:a){G gg=base;for(int i=0;i<6;i++)if(s[i]<7)ed(gg,14+i,s[i]);for(auto&t:bn){G f=gg;for(int j=0;j<6;j++)if(t[j]<7)ed(f,20+j,7+t[j]);if(!valid(f))continue;cnt[4]++;if(save){u tag=mp|(mn<<7);save->write((char*)&tag,sizeof(u));save->write((char*)f.data(),26*sizeof(u));}}}
  }
 }
}
int main(int ac,char**av){
 int lo=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):26;ofstream os;if(ac>3)os.open(av[3],ios::binary);
 for(int k=0;k<26;k++){array<int,9> cf{};for(int&i:cf)cin>>i;if(k<lo||k>=hi)continue;
 for(int pa=0;pa<512;pa++)if(pc(pa)==3)for(int na=0;na<512;na++)if(pc(na)==3){
   auto p=ids(pa),n=ids(na);int e=0;bool ok=true;
   for(int i=0;i<9;i++){int t=pc(cf[i]&na);if(bit(pa,i))e+=t;else if(t>1)ok=false;
    if(!bit(na,i)){t=0;for(int j:p)t+=bit(cf[j],i);if(t>1)ok=false;}}
   if(!ok||e<6||e>7)continue;cnt[0]++;
   for(int typ:{2,3}){array<int,3> fm{0,1,typ};for(int a=0;a<7;a++)for(int b=0;b<7;b++)if(a!=b)for(int c=0;c<7;c++)if(c!=a&&c!=b){array<int,3> fn{a,b,c};ok=true;for(int i=0;i<3;i++)for(int j=0;j<3;j++)if(dot(fm[i],fn[j])!=bit(cf[p[i]],n[j]))ok=false;if(ok)build(k,cf,pa,na,e,fm,fn,ac>3?&os:nullptr);}}
 }
 cerr<<"core "<<k<<":";for(int j=0;j<5;j++)cerr<<" "<<cnt[j];cerr<<"\n";
 }}
