#include <bits/stdc++.h>
using namespace std; using M=__uint128_t;
M bit(int i){return M(1)<<i;}int pop(M x){return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64));}int first(M x){return (unsigned long long)x? __builtin_ctzll((unsigned long long)x):64+__builtin_ctzll((unsigned long long)(x>>64));}
struct W{M po,ne; int f[99],q;};struct board{M lo[99],hi[99];};
M readm(){string s;cin>>s;M x=0;for(char c:s)x=(x<<4)+(c<='9'?c-'0':10+c-'a');return x;}
int no=0;M uni=(bit(99)-1);
int prop(board &b, W F[4],bool without_unused=false){
 int changes; M Cmin=bit(0)|bit(15)|bit(59); M Cmax=uni; Cmax&=~(bit(15)-2);for(int fr=0;fr<2;fr++)Cmax&=~((F[fr].po|F[fr].ne)&~Cmin);
 for(int step=0;step<100;step++){
  changes=0;M *L=b.lo,*H=b.hi;
  auto force=[&](int i,M yy,M nn){
   yy&=~L[i]; nn&=H[i];
   if((yy&~H[i])||(nn&L[i])||(nn&yy))return false;
   changes+=pop(yy)+pop(nn);L[i]|=yy;H[i]&=~nn;
   while(yy){int j=first(yy);yy&=yy-1;L[j]|=bit(i);}while(nn){int j=first(nn);nn&=nn-1;H[j]&=~bit(i);}
   return true;};
  auto quota=[&](int i,M S,int k){int a=pop(L[i]&S),c=pop(H[i]&S);if(a>k||c<k)return false;return force(i,c==k?(H[i]&S):M(0),a==k?(S&~L[i]):M(0));};
  // Membership of a particular physical C containing p and the two specified isolates.
  auto cf=[&](M yy,M nn){if((yy&~Cmax)||(nn&Cmin)||(nn&yy))return false;changes+=pop(yy&~Cmin)+pop(nn&Cmax);Cmin|=yy;Cmax&=~nn;return true;};
  if(pop(Cmin)>22||pop(Cmax)<22)return -10;
  if(!cf(pop(Cmax)==22?Cmax:0,pop(Cmin)==22?(~Cmin)&uni:0))return -11;
  for(int i=0;i<99;i++){
   M a=L[i]&Cmin,h=H[i]&Cmax;int l=pop(a),u=pop(h);
   if(l>4)return -12;
   if(!cf(u<4?bit(i):0,l?bit(i):0))return -13;
   if(Cmin&bit(i)){if(!cf(0,L[i])||!force(i,0,Cmin))return -14;}
   else if(!(Cmax&bit(i))){if(l==4&&(!cf(0,L[i]&~Cmin)||!force(i,0,Cmin&~L[i])))return -15;if(u==4&&(!cf(h,0)||!force(i,h,0)))return -16;}
  }
  for(int fr=0;fr<4;fr++){
   W &w=F[fr];M iso=w.po&~(bit(0)|bit(w.q)),wing=w.ne&L[w.q]&~(bit(15)-1),dark=w.ne&~L[w.q]&~(bit(15)-1);
   if(pop(iso)!=3||pop(wing)!=6||pop(dark)!=3)abort();
   for(M a=iso;a;a&=a-1){int x=first(a);if(!quota(x,wing,2)||!quota(x,dark,2))return -17;}
  }
  for(int i=0;i<99;i++){
   if(!quota(i,uni,14))return -1;
   for(int fr=0;fr<4;fr++){
    W &w=F[fr];if(w.f[i]){int n=w.f[i]==-1?2:(i==0||i==w.q?1:0);if(!quota(i,w.po,n)||!quota(i,w.ne,n+2+4*w.f[i]))return -2;}
    else {int lp=pop(L[i]&w.po),hp=pop(H[i]&w.po),ln=pop(L[i]&w.ne),hn=pop(H[i]&w.ne);int a=max(lp,ln-2),c=min({hp,hn-2,2});
      if(L[i]&(bit(0)|bit(w.q)))c=min(c,1);if(a>c)return -3;
      if(a==c&&(!quota(i,w.po,a)||!quota(i,w.ne,a+2)))return -4;}
   }
  }
  for(int i=1;i<99;i++)for(int j=0;j<i;j++){
   M a=L[i]&L[j],c=H[i]&H[j];int al=pop(a),ch=pop(c);M bj=bit(j);
   if(al>2||ch==0)return -5;
   if(al==2&&!force(i,0,bj))return -6;if(ch==1&&!force(i,bj,0))return -6;
   int minv=2-!!(H[i]&bj),maxv=2-!!(L[i]&bj);
   if(al>maxv||ch<minv)return -7;
   if(al==maxv&&(!force(i,0,L[j]&~a)||!force(j,0,L[i]&~a)))return -8;
   if(ch==minv&&(!force(i,c,0)||!force(j,c,0)))return -9;
  }
  if(changes==0)return 0;
 }
 return 0;
}
void pr(M a){cout<<hex<<(uint64_t)(a>>64)<<":"<<(uint64_t)a<<dec;}
int main(){
 int orbit,np;while(cin>>orbit>>np){W F[4];for(auto &w:F){cin>>w.q;w.po=w.ne=0;for(int k=0;k<99;k++){cin>>w.f[k];if(w.f[k]==1)w.po|=bit(k);if(w.f[k]==-1)w.ne|=bit(k);}}board base;
 for(int i=0;i<99;++i){base.lo[i]=readm();base.hi[i]=readm();}
 map<int,int> hist;vector<int>open;
 for(int m=0;m<np;m++){board B=base;for(int val=0;val<2;val++){int n;cin>>n;for(int j=0;j<n;j++){int u,v;cin>>u>>v;if(val){B.lo[u]|=bit(v);B.lo[v]|=bit(u);}else{B.hi[u]&=~bit(v);B.hi[v]&=~bit(u);}}}int r=prop(B,F);if(!r){cout<<"b "<<orbit<<" "<<m;for(int t=0;t<99;t++){cout<<" ";pr(B.lo[t]);cout<<" ";pr(B.hi[t]);}cout<<endl;}}
 
 }}
