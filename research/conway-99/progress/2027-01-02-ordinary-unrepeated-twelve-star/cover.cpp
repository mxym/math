#include<bits/stdc++.h>
using namespace std;using U=unsigned;using L=unsigned __int128;int pc(U u){return __builtin_popcount(u);} int ct(U u){return __builtin_ctz(u);}
int e[14][14],r[14],ix,kx;vector<int>blocks;long long nodes,sol; struct B{U v;L edge;};vector<B> all;L allpairs;
L em(U s){L o=0;for(U t=s;t;t&=t-1){int i=ct(t);for(U z=t&(t-1);z;z&=z-1)o|=L(1)<<e[i][ct(z)];}return o;}
void go(vector<B>const&v,L need,U pend){
 nodes++;if(blocks.size()==12){assert(!need&&!pend);sol++;cout<<ix<<" "<<kx;for(int x:blocks)cout<<" "<<x;cout<<"\n";return;}
 int best=999,i0=-1,p0=-1,ec[84]{},dc[14]{},n=v.size();
 for(auto z:v){for(U t=z.v;t;t&=t-1){int i=ct(t);dc[i]++;for(U a=t&(t-1);a;a&=a-1)ec[e[i][ct(a)]]++;}}
 for(int j=0;j<84;j++)if((need>>j)&1){if(ec[j]==0)return;if(ec[j]<best)best=ec[j],p0=j;}
 for(int i=0;i<14;i++)if(pend&(1u<<i)){if(dc[i]<r[i])return;if(dc[i]<best)best=dc[i],i0=i,p0=-1;}
 assert(p0>=0||i0>=0);
 vector<char>del(n);for(int k=0;k<n;k++){
  B z=v[k];if(p0>=0?!((z.edge>>p0)&1):!(z.v&(1u<<i0)))continue;
  U pv=pend;for(U s=z.v;s;s&=s-1)if(!--r[ct(s)])pv^=1u<<ct(s);
  vector<B>w;for(int j=0;j<n;j++)if(!del[j]&&j!=k&&!(v[j].edge&z.edge)&&!(v[j].v&~pv))w.push_back(v[j]);
  blocks.push_back(z.v);go(w,need&~z.edge,pv);blocks.pop_back();
  for(U s=z.v;s;s&=s-1)++r[ct(s)];del[k]=1;
 }
}
int main(int argc,char**argv){int last=argc>1?atoi(argv[1]):999;int ne=0;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if((i^1)!=j)e[i][j]=e[j][i]=ne++;assert(ne==84);
 for(U v=0;v<16384;v++){if(pc(v)!=4||((v&(v>>1))&0x1555))continue;all.push_back({v,em(v)});}
 int h=0,w;while(h<last&&cin>>ix>>kx){int orig[14];for(auto&i:orig)cin>>i;blocks.resize(4);for(int&i:blocks)cin>>i;cin>>w;
 L need=0,used=0;U pend=0;copy_n(orig,14,r);for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if((i^1)!=j&&(r[i]==4||r[j]==4))need|=L(1)<<e[i][j]; 
 for(U v:blocks){used|=em(v);for(U s=v;s;s&=s-1)--r[ct(s)];}need&=~used;
 for(int i=0;i<14;i++)if(r[i])pend|=1u<<i;
 vector<B>v;for(auto z:all)if(!(z.v&~pend)&&!(z.edge&used))v.push_back(z);
 nodes=sol=0;go(v,need,pend);cerr<<h++<<" "<<ix<<"/"<<kx<<" "<<nodes<<" "<<sol<<endl;
 }}
