#define MAIN_OVERRIDE
#include "core20.cpp"
#include <iomanip>
LL hist[10];int shown=0;struct Pair{U a,b,v,h;};
bool caps(const Core&B,const U*l,int n){
 U all=0;for(int j=0;j<n;j++)all|=l[j];for(U z=all;z;z&=z-1){int i=lsb(z),d=0;U one=0,two=0;
  for(int j=0;j<n;j++)if(l[j]>>i&1){d++;if((two&l[j]&~(1u<<i))||(one&l[j]&B.cap[1][i])||(l[j]&B.cap[0][i]))return false;two|=one&l[j];one|=l[j];}
  if(d>B.cz[i])return false;
 }return true;
}
vector<U> roots(const Core&B){
 vector<U> R;U p=(255u&~B.R),m=((255u<<8)&~B.R);
 for(U f=0;f<16;f++){
  int k=2-wt(f);if(k<0)continue;
  for(U a=p;;a=(a-1)&p){if(wt(a)==k)for(U b=m;;b=(b-1)&m){
    if(wt(b)==k){U z=a|b|(f<<16);bool ok=true;for(int i=0;i<20;i++)if(wt(z&B.a[i])+int(z>>i&1)>2)ok=false;if(ok&&caps(B,&z,1))R.push_back(z);}
    if(!b)break;
   }if(!a)break;
  }
 }return R;
}
bool agreement(const Core&B,U v,U h,U a,U b,int p){
 U F=v&B.C[p];if(wt(F)!=4)return false;U exclusive=v^B.C[p];
 for(U z=exclusive;z;z&=z-1){int i=lsb(z);int d=wt(B.a[i]&B.pr[p])+int(a>>i&1)+int(b>>i&1);
  if(2+d-B.nU[i]/2!=wt(B.a[i]&F))return false;
 }
 for(U z=F;z;z&=z-1){int i=lsb(z);int ht=4-B.nU[i]/2-wt(B.a[i]&F);if(ht<1||ht>2)return false;}
 return true;
}
vector<Pair> extpair(const Core&B,const vector<U>&L,int match){
 vector<Pair> pp;for(size_t i=0;i<L.size();i++)for(size_t j=i;j<L.size();j++){
  U ls[2]={L[i],L[j]};U a=ls[0],b=ls[1],v=a|b,h=a&b;if(wt(h)>2||!caps(B,ls,2))continue;
  bool ok=true;for(int p=0;p<2;p++){int red=p!=match;if(wt(h&B.C[p])!=red||wt(v&B.hh[p])!=red)ok=false;}
  if(!ok)continue;
  // every core station has a fixed number of stationary C_new neighbors and at most 10-|V| are missing.
  for(int k=0;k<20;k++){int actual=6+int(a>>k&1)+int(b>>k&1)-4*int(v>>k&1)-B.nU[k]/2;int lo=wt(B.a[k]&v);
   if(actual<lo||actual>lo+10-wt(v))ok=false;}
  if(!ok)continue;
  if(match>=0&&!agreement(B,v,h,a,b,match))continue;
  pp.push_back({a,b,v,h});
 }
 return pp;
}
bool two(const Core&B,const Pair&x,const Pair&y,bool green){
 int goal=green?4:3;U F=x.v&y.v;int rem=goal-wt(F);if(rem<0)return false;
 if(wt(x.h&y.v)>(!green)||wt(y.h&x.v)>(!green))return false;U roots[4]={x.a,x.b,y.a,y.b};if(!caps(B,roots,4))return false;
 if(green){for(U zz=x.v^y.v;zz;zz&=zz-1){int i=lsb(zz);int d=0;for(U q:roots)d+=q>>i&1;d+=2-B.nU[i]/2;int b=wt(B.a[i]&F);if(d<b||d>b+rem)return false;}}
 return true;
}
LL controls=0,counts[4]{};
bool full(const Core&B,const U*l){
 U A[26]{},R[5]={B.pr[0],B.pr[1],3u<<20,3u<<22,3u<<24},C[5];
 for(int i=0;i<20;i++)A[i]=B.a[i];
 for(int i=20;i<26;i++){A[i]=l[i-20];for(U v=A[i];v;v&=v-1)A[lsb(v)]|=1u<<i;}
 for(int j=0;j<5;j++)C[j]=A[lsb(R[j])]|A[lsb(R[j]&(R[j]-1))];
 assert(C[0]==B.C[0]&&C[1]==B.C[1]);
 bool ok=true;
 for(int i=0;i<26;i++){
  int nu=12+8*(int(R[0]>>i&1)-int(C[0]>>i&1))+2*(wt(A[i]&R[0])-wt(A[i]&C[0]));
  int z=14-wt(A[i])-nu;assert(z>=0 && nu>=0 && nu%2==0);
  for(int j=0;j<5;j++){
   int c=10-wt(C[j]);
   int x=6+wt(A[i]&R[j])+4*(int(R[j]>>i&1)-int(C[j]>>i&1))-nu/2-wt(A[i]&C[j]);
   if(j<2){assert(c==0&&x==0); controls++;}
   if(x<max(0,z+c-23)||x>min(c,z)){ok=false;counts[(i>=20)*2+int(x<0)]++;}
  }
 }
 return ok;
}
void oncore(const Core&B){
 auto l=roots(B);auto X=extpair(B,l,0);if(X.empty())return;hist[0]++;auto Z=extpair(B,l,1);if(Z.empty())return;hist[1]++;auto Y=extpair(B,l,-1);if(Y.empty())return;hist[2]++;
 for(auto&x:X)for(auto&z:Z)if(two(B,x,z,false))for(auto&y:Y)if(two(B,x,y,true)&&two(B,z,y,true)){
  hist[3]++;U ls[6]={x.a,x.b,y.a,y.b,z.a,z.b};if(!caps(B,ls,6))continue;hist[4]++;
  if(full(B,ls))hist[5]++;
 }
}
int main(){gen(-1,-1,-1);
 assert(orientations==40 && cnt[0]==16720 && cnt[1]==6968 && cnt[2]==48504);
 LL expect[6]={16112,12544,11936,1159696,1159696,0};
 for(int i=0;i<6;i++)assert(hist[i]==expect[i]);
 assert(controls==60304192 && counts[0]==8873536 && counts[1]==0 && counts[2]==0 && counts[3]==0);
 cout<<"PASS unrestricted pentagon exclusion.\n";
 cout<<"oriented root choices: "<<orientations<<" core stages:";for(auto v:cnt)cout<<" "<<v;cout<<'\n';
 cout<<"external-root stages:";for(int i=0;i<6;i++)cout<<" "<<hist[i];cout<<'\n';
 cout<<"known stationary-set controls: "<<controls<<"; bad rows (old/exterior, nonneg/negative):";for(auto v:counts)cout<<" "<<v;cout<<'\n';
}
