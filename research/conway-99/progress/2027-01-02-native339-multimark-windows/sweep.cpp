#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <array>
#include <vector>
#include <set>
#include <iostream>
#include <fstream>
#include <cassert>
using namespace std;using LL=long long;using Z=__int128;using row=vector<Z>;
#include "coeff.inc"
LL fl(Z a,Z b){return a>=0?a/b:-((-a+b-1)/b);}LL ceil(Z a,Z b){return -fl(-a,b);}
LL ev(const row &r,initializer_list<LL> x,bool up){assert(x.size()+1==r.size());Z z=0;int i=1;for(LL a:x)z+=a*r[i++];return up?ceil(z,r[0]):fl(z,r[0]);}
LL ec(LL a){return min({a*(a-1)/2,(a*(a+1)-2*(a%3!=0))/3,3*a*a/8});}
LL C2(LL a){return a*(a-1)/2;}
LL p(LL j,LL f,LL n,LL U,LL D,LL I=48){return ev(pr[j],{1,2*f-2,U-323,n-702,D-42,I-48},true);}
bool run(LL f,LL n,bool all){
 LL y=2-2*f, budget=21700*n-14992136-25064*y, flags=0,nev=0,nn=0;bool any=false;
 for(LL D=0;4753*D<=budget;++D){
 LL h=ev(he,{1,y,n-702,D},true);
 for(LL U=ev(uu0,{1,691-n,y,D},true);U<=ev(uu1,{1,691-n,y,D},false);++U){
 LL dq=ev(q0,{1,692-n,y,U-323,D},false),ib=ev(i0,{1,692-n,y,U-323,D},true),p0=p(0,f,n,U,D),p1=p(1,f,n,U,D),p2=-p(2,f,n,U,D);
 for(LL d=0;d<=min({D,dq,(budget-4753*D)/588});++d){
  if(ib+2*d>D)continue;LL IL=max({0ll,ib+2*d,20+D+ev(i1,{1,y,n,d},true),p1});if(IL>D||3*IL>7*d)continue;
  LL qm=min(dq-d,(budget-4753*D-588*d)/4753);
  for(LL Q=0;Q<=qm&&4*Q+IL<=2*d;++Q)for(LL I=max({IL,h-Q,p0-Q});I<=min(2*d-4*Q,p2);++I){
   if(Q>-p(3,f,n,U,D,I))continue;
   auto bb=[&](int j){return ev(af[j],{1,f-1,U-323,n-702,D-44,I-48},true);};
   if(Q<bb(2)||Q>-bb(3))continue;LL kl=bb(0),kh=-bb(1);
   for(LL K=kl+((kl-I-d)%2+2)%2;K<=kh;K+=2){
    if(ev(af[4],{1,f-1,U-323,D-42,I-46,Q-2,K-233},true)>n||ev(af[5],{1,f-1,U-323,D-42,I-46,Q-2,K-235},true)>n)continue;
    nn++;LL ML=max(0ll,2*d-D), MH=min(d,D);
    for(const row&r:pf){
     Z z=r[0]+r[1]*n+r[2]*f+r[3]*U+r[4]*D+r[5]*d+r[6]*Q+r[7]*I+r[8]*K;
     if(!r[9]){if(z>0){MH=-1;break;}}
     else if(r[9]>0)MH=min(MH,fl(-z,r[9]));else ML=max(ML,ceil(z,-r[9]));
    }
    if(ML>MH)continue;nev++;
    for(LL q=0;q<=Q;q++)for(LL a=q+(I%2);2*a+2*(Q-q)<=d;a+=2){
     LL g=a-q;if(g>I)continue;for(LL k=0;k<=g;k++){
      LL c=2*a+k;if(I-g>2*(d-c-2*(Q-q)))break;
      LL til=min({k,MH-a-k,D+g-I-a-k});if(max(0ll,ML-a-k)>til)continue;
      LL b=max(0ll,I+a+k-d+2*Q-q);
      if(!Q&&b>ec(a))continue;
      if(Q==1){LL best=0;for(LL l=0;l<=k;++l){LL ce=q?min({ec(a),ec(g)+g-l,(a*(a+1)-2*(a%3!=0)-2*l)/3}):ec(g);best=max(best,2*ce+min(ec(k),l*(k-l)));}if(2*b>best)continue;}
      if(Q>=2&&b>ec(a)+ec(k)+C2(Q)*max(0ll,min((g+Q-2)/2,(I+Q-3)/6)))continue;
      // This is a relaxation even of one-side: allow any of the Q*(Q-1)/2 physical hub pairs. No need for graph- or quartet-dependent upper bounds.
      for(LL t=max(0ll,ML-a-k);t<=til;t++){
       LL spare=d-c-(I-g)/2;assert(spare>=0);LL trapped=max(0LL,t-spare),ae=a-trapped,ke=k-trapped;
       LL emax=ec(ae)+ec(ke),smax=C2(Q)*max(0ll,min((g+Q-2)/2,(I+Q-3)/6));
       if(b>emax+smax)continue;
       if(!Q&&b>ec(ae))continue;
       if(Q>=2&&g+Q>=4&&g+Q<=7&&b>ec(ke)+ec(g+Q))continue;
       if(Q==1){LL best=0;for(LL l=0;l<=ke;++l){LL ce=q?min({ec(ae),ec(g-trapped)+g-trapped-l,(ae*(ae+1)-2*(ae%3!=0)-2*l)/3}):ec(ae);best=max(best,2*ce+min(ec(ke),l*(ke-l)));}if(2*b>best)continue;}
       any=true;flags++;if(all||flags==1)cout<<"cell "<<f<<" "<<n<<" "<<U<<" "<<D<<" "<<d<<" "<<Q<<" "<<q<<" "<<g-k<<" "<<k-t<<" "<<t<<" "<<I<<" "<<K<<" "<<b<<" "<<a+k+t<<"\n";
       if(!all)return true;
      }
     }
    }
   }
  }
 }}}
 cerr<<"check "<<f<<" "<<n<<" original:"<<nn<<" after:"<<nev<<" retained:"<<flags<<endl;return any;
}
int main(int ac,char**av){assert(ac>=4);int f=atoi(av[1]);for(int n=atoi(av[2]);n<atoi(av[3]);++n)if(run(f,n,ac>4)&&ac<=4)break;}

