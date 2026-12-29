#include <bits/stdc++.h>
using namespace std; using M=__uint128_t;
M bit(int i){return M(1)<<i;}int pop(M x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}int first(M x){return (unsigned long long)x? __builtin_ctzll((unsigned long long)x):64+__builtin_ctzll((unsigned long long)(x>>64));}

struct W{M po=0,ne=0;int f[99]={},cost=0,q=0;M roots=0;};
struct board{M lo[99],hi[99];};M uni=bit(99)-1;int n,core;vector<W> F;M Cpos=7;
int prop(board &b){
 M Cmin=7,Cmax=uni;for(auto&f:F)if(f.cost==-1){Cmax&=~((f.po|f.ne)&~Cmin);}
 for(int it=0;it<110;it++){int ch=0;M*L=b.lo,*H=b.hi;
  auto force=[&](int i,M yy,M nn){yy&=~L[i];nn&=H[i];if((yy&~H[i])||(nn&L[i])||(nn&yy))return false;
   ch+=pop(yy)+pop(nn);L[i]|=yy;H[i]&=~nn;while(yy){int j=first(yy);yy&=yy-1;L[j]|=bit(i);}while(nn){int j=first(nn);nn&=nn-1;H[j]&=~bit(i);}return true;};
  auto quota=[&](int i,M X,int m,int k){int a=pop(L[i]&X),c=pop(H[i]&X);if(a>k||c<m)return false;return force(i,c==m?H[i]&X:0,a==k?X&~L[i]:0);};
  auto cf=[&](M yy,M nn){if((yy&~Cmax)||(nn&Cmin)||(nn&yy))return false;ch+=pop(yy&~Cmin)+pop(nn&Cmax);Cmin|=yy;Cmax&=~nn;return true;};
  if(pop(Cmin)>22||pop(Cmax)<22)return -1;if(!cf(pop(Cmax)==22?Cmax:0,pop(Cmin)==22?(~Cmin)&uni:0))return -1;
  for(int i=0;i<99;i++){M a=L[i]&Cmin,h=H[i]&Cmax;int l=pop(a),u=pop(h);if(l>4||!cf(u<4?bit(i):0,l?bit(i):0))return -1;
   if(Cmin&bit(i)){if(!cf(0,L[i])||!force(i,0,Cmin))return -1;}else if(!(Cmax&bit(i))){if(l==4&&(!cf(0,L[i]&~Cmin)||!force(i,0,Cmin&~L[i])))return -1;if(u==4&&(!cf(h,0)||!force(i,h,0)))return -1;}
   if(!quota(i,uni,14,14))return -2;}
  for(auto& w:F){int k=w.cost<0?21:w.cost;bool low=k==14||k==18||k==21;M root=w.roots;if(k==21&&!root){for(M z=w.po;z;z&=z-1){int x=first(z);if(L[x]&w.po)root|=bit(x)|(L[x]&w.po);}if(pop(root)>2)return -3;}
   int count3=0;for(int i=0;i<99;i++){int u=w.f[i];if(abs(u)>1)continue;int lim=2*w.q+4*u;
    int m=max(pop(L[i]&w.po),pop(L[i]&w.ne)-lim),j=min(pop(H[i]&w.po),pop(H[i]&w.ne)-lim);
    if(k==14||k==18){if(u==1){m=max(m,0);j=min(j,0);}else if(u==-1){m=max(m,4);j=min(j,4);}else{j=min(j,k==14?1:3);if(k==18&&m==3)count3++;}}
    if(k==21){if(u==1){int a=!!(root&bit(i));m=max(m,a);j=min(j,root?a:1);}else if(u==-1){m=max(m,2);j=min(j,2);}else{j=min(j,2);if(L[i]&root)j=min(j,1);}}
    
#ifndef OLD_PROP
if(k==27 && w.q==1 && u==1)j=min(j,1);
#endif
if(m>j||!quota(i,w.po,m,j)||!quota(i,w.ne,m+lim,j+lim))return -3;
   }if(count3>1)return -3;
  }
  for(int i=1;i<99;i++)for(int j=0;j<i;j++){M a=L[i]&L[j],d=H[i]&H[j],bj=bit(j);int al=pop(a),dh=pop(d);if(al>2||dh<1)return -4;if(al==2&&!force(i,0,bj))return -4;if(dh==1&&!force(i,bj,0))return -4;
   int mi=2-!!(H[i]&bj),ma=2-!!(L[i]&bj);if(al>ma||dh<mi)return -4;if(al==ma&&(!force(i,0,L[j]&~a)||!force(j,0,L[i]&~a)))return -4;if(dh==mi&&(!force(i,d,0)||!force(j,d,0)))return -4;
  }if(ch==0)return 0;
 }return 0;
}
void pr(M v){cout<<hex<<(uint64_t)(v>>64)<<":"<<(uint64_t)v<<dec;}
