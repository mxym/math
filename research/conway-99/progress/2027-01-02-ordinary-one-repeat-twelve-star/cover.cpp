#include<bits/stdc++.h>
using namespace std;using U=unsigned;using L=unsigned __int128;int pc(U v){return __builtin_popcount(v);}int ct(U v){return __builtin_ctz(v);}
int e[14][14],r[14],rr[14],ix,kx,sp;vector<int>blocks;long long nodes,sol;struct B{U v;L edge;};vector<B>all;L sx;
L mask(U s){L o=0;for(U t=s;t;t&=t-1){int i=ct(t);for(U z=t&(t-1);z;z&=z-1)o|=L(1)<<e[i][ct(z)];}return o;}
long long visits;
void go(vector<B>const&v,L need,U pend,int miss){
 nodes++;if(blocks.size()==12){assert(!need&&!pend&&!miss);sol++;cout<<ix<<" "<<kx;for(int x:blocks)cout<<" "<<x;cout<<"\n";return;}
 int best=999,i0=-1,p0=-1,ec[84]{},dc[14]{},n=v.size();
 for(auto z:v)for(U t=z.v;t;t&=t-1){int i=ct(t);dc[i]++;for(U a=t&(t-1);a;a&=a-1)ec[e[i][ct(a)]]++;}
 if(miss){if(ec[sp]<miss)return;best=ec[sp];p0=sp;}
 for(int j=0;j<84;j++)if(need&(L(1)<<j)){if(!ec[j])return;if(ec[j]<best)best=ec[j],p0=j;}
 for(int i=0;i<14;i++)if(pend&(1u<<i)){if(dc[i]<r[i])return;if(dc[i]<best)best=dc[i],i0=i,p0=-1;}
 assert(p0>=0||i0>=0);
 vector<char>del(n);
 for(int k=0;k<n;k++){
  B z=v[k];if(p0>=0?!(z.edge&(L(1)<<p0)):!(z.v&(1u<<i0)))continue;
  int use=bool(z.edge&sx),left=miss-use;assert(left>=0);U pv=pend;for(U s=z.v;s;s&=s-1)if(!--r[ct(s)])pv^=1u<<ct(s);
  L occupied=z.edge&(left?~sx:~L(0));vector<B>w;for(int j=0;j<n;j++)if(!del[j]&&j!=k&&!(v[j].edge&occupied)&&!(v[j].v&~pv))w.push_back(v[j]);
  blocks.push_back(z.v);go(w,need&~z.edge,pv,left);blocks.pop_back();for(U s=z.v;s;s&=s-1)++r[ct(s)];del[k]=1;
 }
}

long long ksol,ns,nsolutions,nb;
int profile;
void terminal(){
int a=-1,b=-1;for(int i=0;i<14;i++){r[i]=rr[i]%10;if(rr[i]>9){if(a<0)a=i;else b=i;}}
 assert(a>=0&&b>=0);ksol=0;sp=e[a][b];sx=L(1)<<sp;L need=0,used=0;U pend=0;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if((i^1)!=j&&(rr[i]==4||rr[j]==4))need|=L(1)<<e[i][j];int miss=2;
 for(U v:blocks){used|=mask(v);miss-=bool(mask(v)&sx);for(U s=v;s;s&=s-1)--r[ct(s)];}if(miss)used&=~sx;need&=~used;for(int i=0;i<14;i++)if(r[i])pend|=1u<<i;
 vector<B>v;for(auto z:all)if(!(z.v&~pend)&&!(z.edge&used))v.push_back(z);nodes=sol=0;go(v,need,pend,miss);
 
 ns+=nodes;nsolutions+=sol;nb++;
}
void seed(U rem){
 if(!rem){kx=nb;terminal();return;}
 int i=ct(rem);U rr=rem^1u<<i;
 for(U jw=rr;jw;jw&=jw-1){int j=ct(jw);if((i^1)==j)continue;
 for(U kw=jw&(jw-1);kw;kw&=kw-1){int k=ct(kw);if((j^1)==k||(i^1)==k)continue;
 U group=1u<<i|1u<<j|1u<<k;blocks.push_back(group|1u);seed(rem^group);blocks.pop_back();}}
}
int main(){int ne=0;for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if((i^1)!=j)e[i][j]=e[j][i]=ne++;assert(ne==84);
 for(U v=0;v<16384;v++)if(pc(v)==4&&!(v&(v>>1)&0x1555))all.push_back({v,mask(v)});
 while(cin>>ix){for(auto&i:rr)cin>>i;ns=nsolutions=nb=0;blocks.clear();seed(16380);
 cerr<<ix<<" "<<nb<<" "<<ns<<" "<<nsolutions<<"\n";assert(nb==4960);}
}
