#include <cstdint>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <cstring>
#include <numeric>
using namespace std; using U=uint64_t;int pc(U q){return __builtin_popcountll(q);}int tz(U q){return __builtin_ctzll(q);}bool bit(U q,int i){return q>>i&1;}U bb(int k){return U(1)<<k;}
int nn[16];vector<int> word;
struct Deck{int l[4],s[16];};struct Bank{int val[4];vector<Deck>d;};vector<Bank> banks;
struct T{int j,ix,a,b,k,e,n[16],z[16];vector<pair<int,int>> hs;};
long long attempts[10];bool deep=true;
struct Join{
 const T& t; const Deck& a; const Deck& b; int match[16],inv[16],nr[16],width[16],ord[16],no; int v[2][16],N;
 Join(const T& t,const Deck&a,const Deck&b):t(t),a(a),b(b){memset(match,-1,sizeof(match));memset(inv,-1,sizeof(inv));memset(nr,0,sizeof(nr));no=0;
  for(int p=0;p<4;p++)if(a.l[p]>=0&&b.l[p]>=0){match[a.l[p]]=b.l[p];inv[b.l[p]]=a.l[p];}
  for(int i=0;i<16;i++){if(find(a.l,a.l+4,i)!=a.l+4)continue;int S=a.s[i],q=pc(S&3); width[i]=0;
   for(int l=0;l<16;l++){if(find(b.l,b.l+4,l)!=b.l+4||b.s[l]!=S)continue;
    if((q==0&&(i<8)!=(l<8))||(q==2&&i>=8&&l>=8&&t.z[S]))width[i]|=1<<l;}
   if(width[i]||(i>=8&&q==0))ord[no++]=i;}
  sort(ord,ord+no,[&](int u,int v){return pc(width[u])<pc(width[v]);});}
 bool rec(int q){
  if(q==no){for(int j=8;j<16;j++)if(find(b.l,b.l+4,j)==b.l+4&&!(b.s[j]&3)&&inv[j]<0)return false;
   for(int s=0;s<16;s++)if((s&3)==3&&nr[s]!=t.z[s])return false; attempts[1]++;return test();}
  int i=ord[q];int S=a.s[i],k=pc(S&3);
  if(!(k==0&&i>=8)&&rec(q+1))return true;
  if(k==2&&nr[S]>=t.z[S])return false;
  unsigned poss=width[i];while(poss){int j=__builtin_ctz(poss);poss&=poss-1;if(inv[j]>=0)continue;bool ok=true;
   for(int l=0;l<16;l++)if(match[l]>=0&&bit(nn[i],l)!=bit(nn[j],match[l])){ok=false;break;}if(!ok)continue;
   match[i]=j;inv[j]=i;nr[S]+=(k==2);if(rec(q+1))return true;nr[S]-=(k==2);match[i]=inv[j]=-1;}
  return false;}
 bool test(){
  memset(v,-1,sizeof(v));N=4;for(int p=0;p<4;p++){if(a.l[p]>=0)v[0][a.l[p]]=p;if(b.l[p]>=0)v[1][b.l[p]]=p;}
  for(int i=0;i<16;i++)if(v[0][i]<0)v[0][i]=N++;for(int i=0;i<16;i++)if(v[1][i]<0)v[1][i]=inv[i]>=0?v[0][inv[i]]:N++;
  U g[36]={},k[36]={},native[2]={},neg=0;int w[36]={};
  auto put=[&](int a,int b,bool y){if(bit(k[a],b))return bit(g[a],b)==y;k[a]|=bb(b);k[b]|=bb(a);if(y){g[a]|=bb(b);g[b]|=bb(a);}return true;};
  int c=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(!put(i,j,bit(t.e,c++)))return false;
  for(int s=0;s<2;s++){const Deck& d=s?b:a;for(int i=0;i<16;i++){
    int u=v[s][i];native[s]|=bb(u);w[u]-=i<8?1:-1;
    for(int p=0;p<4;p++)if(!put(p,u,bit(d.s[i],p)))return false;
    for(int j=0;j<16;j++)if(!put(u,v[s][j],bit(nn[i],j)))return false;}}
  for(int i=0;i<N;i++)if(!put(i,i,false))return false;
  int countN[16]={},countZ[16]={};U zeros=0;for(int i=0;i<N;i++){int s=g[i]&15;
   w[i]+=3*(i<2)-pc(s&3);if(i<4){if(w[i]!=1)return false;}else if(w[i]==-1){neg|=bb(i);countN[s]++;}else if(w[i]==0){zeros|=bb(i);countZ[s]++;}else return false;}
  for(int s=0;s<16;s++)if(countN[s]>t.n[s]||countZ[s]>t.z[s])return false;
  attempts[2]++; U all=bb(N)-1;bool changed=true;int iter=0;
  while(changed){iter++;changed=false;
   for(int i=0;i<N;i++){
    int d=pc(g[i]),dn=pc(g[i]&neg),rp=pc(g[i]&15),wn=4*w[i]+4+rp;
    if(d>14||dn>wn)return false;if(d==14) {if(k[i]!=all){U t=all&~k[i];while(t){int h=tz(t);t&=t-1;put(i,h,false);}changed=true;}}
    if(dn==wn){U t=neg&~k[i];while(t){int h=tz(t);t&=t-1;put(i,h,false);changed=true;}}
   }
   for(int i=0;i<N;i++)for(int j=0;j<i;j++){
    int n=pc(g[i]&g[j]);int lim=2-bit(g[i],j);
    if(n>lim)return false;
    if(n==2&&!bit(k[i],j)){put(i,j,false);changed=true;}
    if(n==lim){
     U vv=g[i]&~k[j];while(vv){int h=tz(vv);vv&=vv-1;put(j,h,false);changed=true;}
     vv=g[j]&~k[i];while(vv){int h=tz(vv);vv&=vv-1;put(i,h,false);changed=true;}
    }
   }
   for(int s=0;s<2;s++)for(int u=0;u<N;u++)if(!bit(native[s],u)){
    unsigned A=0,K=0;for(int i=0;i<16;i++){A|=int(bit(g[u],v[s][i]))<<i;K|=int(bit(k[u],v[s][i]))<<i;}
    int AND=65535,OR=0,ct=0;for(int mask:word)if((mask&K)==(int)A){AND&=mask;OR|=mask;ct++;}
    if(!ct)return false;for(int i=0;i<16;i++)if(!bit(K,i)&&(bit(AND,i)||!bit(OR,i))){put(u,v[s][i],bit(AND,i));changed=true;}
   }
  }
  attempts[3]++;return true;
 }
};
int main(int argc,char**argv){ios::sync_with_stdio(false);int q;cin>>q;assert(q==16);for(int&i:nn)cin>>i;cin>>q;word.resize(q);for(int&i:word)cin>>i;cin>>q;banks.resize(q);
 for(auto& B:banks){for(int&x:B.val)cin>>x;cin>>q;B.d.resize(q);for(auto&d:B.d){for(int&x:d.l)cin>>x;for(int&x:d.s)cin>>x;}}
 cin>>q;int st=argc>1?atoi(argv[1]):0,en=argc>2?atoi(argv[2]):q;for(int it=0;it<q;it++){T t;int nh;cin>>t.j>>t.ix>>t.a>>t.b>>t.k>>t.e;for(int&x:t.n)cin>>x;for(int&x:t.z)cin>>x;cin>>nh;t.hs.resize(nh);for(auto& [x,y]:t.hs)cin>>x>>y;if(it<st||it>=en)continue;
  bool pass=false;long long before=attempts[0];for(auto [x,y]:t.hs){for(auto&a:banks[x].d){for(auto&b:banks[y].d){attempts[0]++;Join z(t,a,b);if(z.rec(0)){pass=true;break;}}if(pass)break;}if(pass)break;}
  cout<<it<<" "<<t.j<<" "<<t.ix<<" "<<t.a<<" "<<t.b<<" "<<t.k<<" "<<pass<<" "<<attempts[0]-before<<"\n";if(it%50==0)cerr<<it<<" : "<<attempts[0]<<"\n";}
 for(int i=0;i<4;i++)cerr<<attempts[i]<<" ";cerr<<"\n";}

