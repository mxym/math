#include <bits/stdc++.h>
using namespace std;using W=uint64_t;
int n,f[36],g[36],y[36];W st[6],all; using rows=array<W,36>;
int pc(W w){return __builtin_popcountll(w);}
vector<W> opts(int i,rows const&a,rows const&K){
 vector<W> r;W m=all&~K[i];assert(pc(m)<=20);
 for(W u=m;;u=(u-1)&m){
  W w=a[i]|u;
  bool ok=pc(w)<=14 && pc(w&st[0])-pc(w&st[1])==-4*f[i] && pc(w&st[2])-pc(w&st[3])==-4*g[i] &&pc(w&31)-pc(w&((1u<<21)-32))==-2-4*y[i];
  for(int j=0;j<n&&ok;j++)if(j!=i&&pc(w&a[j])>2-(w>>j&1))ok=false;
  if(ok)r.push_back(w);
  if(!u)break;
 }
 return r;
}
long long count0=0,count1=0;
void rec(rows&a,rows&K){
 int k=-1,m=100000;vector<W> list;
 for(int i=0;i<n;i++)if(K[i]!=all){auto o=opts(i,a,K);if(o.empty())return;if((int)o.size()<m){m=o.size();list=o;k=i;if(m==1)break;}}
 if(k<0){
  for(int i=0;i<n;i++)if(opts(i,a,K).empty())return;
  ++count1;for(int i=0;i<n;i++)cout<<(f[i]+1)*3+g[i]+1;for(int i=0;i<n;i++)cout<<" "<<a[i];cout<<"\n";return;
 }
 W u=all&~K[k];for(W w:list){
  rows B=a,L=K;L[k]=all;B[k]=w;
  for(W q=u;q;q&=q-1){int j=__builtin_ctzll(q);L[j]|=1ull<<k;if(w>>j&1)B[j]|=1ull<<k;}
  rec(B,L);
 }
}
int main(){string s;while(cin>>s){n=s.size();all=(1ull<<n)-1;rows a={},K={};memset(st,0,sizeof st);
for(int i=0;i<n;i++){char c;cin>>a[i]>>c>>K[i];assert(c==':');f[i]=(s[i]-'0')/3-1;g[i]=(s[i]-'0')%3-1;y[i]=i<5?1:i<21?-1:0;st[0]|=W(f[i]>0)<<i;st[1]|=W(f[i]<0)<<i;st[2]|=W(g[i]>0)<<i;st[3]|=W(g[i]<0)<<i;}
count0++;rec(a,K);
}cerr<<"complete "<<count0<<" "<<count1<<"\n";}
