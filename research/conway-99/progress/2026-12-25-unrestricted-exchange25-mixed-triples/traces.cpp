#define MAIN_OVERRIDE
#include "core20.cpp"
#include <iomanip>
#include <set>
#include "canon.h"
set<Key> seen;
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
  bool ok=true;for(int p=0;p<2;p++){int red=p!=match&&match!=2;if(wt(h&B.C[p])!=red||wt(v&B.hh[p])!=red)ok=false;}
  if(!ok)continue;
  // every core station has a fixed number of stationary C_new neighbors and at most 10-|V| are missing.
  for(int k=0;k<20;k++){int actual=6+int(a>>k&1)+int(b>>k&1)-4*int(v>>k&1)-B.nU[k]/2;int lo=wt(B.a[k]&v);
   if(actual<lo||actual>lo+10-wt(v))ok=false;}
  if(!ok)continue;
  if(match>=0&&match!=2&&!agreement(B,v,h,a,b,match))continue; if(match==2&&(!agreement(B,v,h,a,b,0)||!agreement(B,v,h,a,b,1)))continue;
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

LL T[4][5]{};
void oncore(const Core&B){
 if(!seen.insert(canon(B)).second)return;
 auto l=roots(B);
 for(int j=-1;j<2;j++)for(auto&p:extpair(B,l,j)){
  T[j+1][0]++;U A[22]{};copy(B.a,B.a+20,A);A[20]=p.a;A[21]=p.b;
  for(int i=0;i<20;i++){A[i]|=((p.a>>i&1)<<20)|((p.b>>i&1)<<21);}
  U R[3]={B.pr[0],B.pr[1],3u<<20},C[3]={B.C[0],B.C[1],p.v};
  int c=10-wt(p.v),h=2-wt(p.h),size[4]={27-c,6-wt(p.a)-h,6-wt(p.b)-h,h};
  assert(*min_element(size,size+4)>=0 && size[1]+size[2]+size[3]==c);
  bool ok=true,joint=true;
  int HE[22],Z[22]{};
  for(int i=0;i<22;i++){
    int nu=12+8*(int(R[0]>>i&1)-int(C[0]>>i&1))+2*(wt(A[i]&R[0])-wt(A[i]&C[0]));
    int z=14-wt(A[i])-nu;
    for(int k=0;k<3;k++){
      int x=6+wt(A[i]&R[k])+4*(int(R[k]>>i&1)-int(C[k]>>i&1))-nu/2-wt(A[i]&C[k]);
      if(k<2)assert(x==0);else{if(x<max(0,z+c-27)||x>min(z,c))ok=false;HE[i]=x;Z[i]=z;}
    }
    if(i>=20)continue;
    int ca=2-int(A[20]>>i&1)-wt(A[20]&A[i]),cb=2-int(A[21]>>i&1)-wt(A[21]&A[i]);bool hit=false;
    for(int s=0;s<=size[3];s++)for(int a=0;a<=size[1];a++){
     int b=HE[i]-s-a;if(b<0||b>size[2]||s+a>ca||s+b>cb)continue;hit=true;
    }if(!hit)joint=false;
  }
  if(!ok)continue;T[j+1][1]++;if(!joint)continue;T[j+1][2]++;
  bool coreok=true;for(int k=0;k<2;k++){
    U plus=R[k]|(C[2]&~C[k]),minus=R[2]|(C[k]&~C[2]),F=C[k]&C[2];
    int green=(j==k||j==2);
    assert(wt(F)==(green?4:3));
    for(int i=0;i<22;i++){
     if((plus>>i&1)&&(A[i]&plus))coreok=false;
     if((minus>>i&1)&&(A[i]&minus))coreok=false;
     if((plus>>i&1)&&wt(A[i]&minus)!=4)coreok=false;
     if((minus>>i&1)&&(wt(A[i]&plus)>4||wt(A[i]&plus)+c<4))coreok=false;
     if(!((plus|minus)>>i&1)){
       // minus shore fully located, the opposite partial shore lacks c sites
       int m=wt(A[i]&minus),v=wt(A[i]&plus);
       if(m<v||m>v+c||m>(green?2:3))coreok=false;
     }
    }
  }
  if(!coreok)continue;T[j+1][3]++;
  if(j==-1){ // angle-10 true 018 pair; all five common positive and five common negative
    U p0=R[0]|(C[2]&~C[0]),p1=R[1]|(C[2]&~C[1]);
    U m0=R[2]|(C[0]&~C[2]),m1=R[2]|(C[1]&~C[2]);
    if(wt(p0&p1)+c!=5 || wt(m0&m1)!=5)continue;
  }
  T[j+1][4]++;

  cout<<seen.size()-1<<" "<<j<<" "<<p.a<<" "<<p.b;
  for(int i=0;i<20;i++)cout<<" "<<B.a[i];cout<<" "<<B.pr[0]<<" "<<B.pr[1]<<'\n';
 }
}
int main(){gen(-1,-1,-1);assert(orientations==40 && cnt[0]==16720&&cnt[1]==6968&&cnt[2]==48504&&seen.size()==2915);
 LL ex[3][5]={{12123,12123,3529,1153,98},{4311,4311,3619,1976,1976},{4311,4311,3619,1976,1976}};
 for(int k=0;k<3;k++)for(int h=0;h<5;h++)assert(T[k][h]==ex[k][h]);cerr<<"reps "<<seen.size()<<'\n';for(int s=0;s<4;s++){cerr<<s;for(auto a:T[s])cerr<<" "<<a;cerr<<'\n';}}
