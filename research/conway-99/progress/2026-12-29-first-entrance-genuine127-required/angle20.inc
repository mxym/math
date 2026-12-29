// Marked raw 127 -> unique negative double at a tip of the marked edge; reflection must
// have negative double at the opposite end of the same matching strip.
struct Money {int partner=-1;B targetU=0;};
bool marked(const B*or0,const B*or1,const B *adj,int i,const int*qi,B qr,B wn,B vn,Money &pay){
 const B p=one(98),z=one(13),r=one(qi[i]),s=one(i);B wp=p|r,vp=z|s;
 B P[2]={or0[0],or1[0]},N[2]={or0[1],or1[1]};int a[2]{};
 for(int j=0;j<2;j++)a[j]=pc(wp&P[j])+pc(wn&N[j])-pc(wp&N[j])-pc(wn&P[j]);
 if(a[0]+a[1]>22||(a[0]==2&&a[1]==2))return false;
 for(int j=0;j<2;j++)if(a[j]<=5){
 // opposite-root 121 at e with y(q)=0. By e strip, y(i)=-1.
 B R=p|z, rn=one(12); // field for the other reflection obtained by D_e-Y
 B rest=~(p|z|one(12)),wing=(adj[98]^adj[13])&rest;
 B oppP=R|(N[j]&~(wing|p|z|one(12)));
 B oppN=rn|(wing&~N[j])|(P[j]&~R);assert(pc(oppP)==5&&pc(oppN)==16);
 B pos2=wp&oppN,neg2=wn&oppP,cn=(wn&~(oppP|oppN))|(oppP&~(wp|wn)),cp=(wp&~(oppP|oppN))|(oppN&~(wp|wn));
 if(a[j]<5){if(pos2||neg2)return false;}
 else{
  if(pos2||pc(neg2)!=1)return false;
  B ends=s|r,near1=qr^adj[i],anti=~(ends|qr|adj[i]);
  if((neg2&near1)!=neg2)return false; // unique new negative double must see exactly one root
  // D_(q,i)-C has single negative double at a different opposite tip. At tips D=-1.
  B t2=cp&near1&~ends;
  // At cap D=-2, C must not be +1/0; else the reflected raw 127 has -3 or -2 at cap.
  B cap=qr&adj[i];if(cap&~cn)return false;
  if(pc(t2)!=1||!(bool(qr&neg2)^bool(qr&t2)))return false;
  // The two new doubles must be adjacent. Use any available known forbidden edge:
  if(neg2==p||neg2==z||t2==p||t2==z)return false;
 }
 }
 if(a[0]+a[1]<20)return true;
 B nearp=adj[98],nearz=adj[13],wing=(nearp^nearz)&~(p|z),dark=(P[0]|P[1]|N[0]|N[1])&~(wing|p|z|one(12));
 B Qp=(wing&~(N[0]|N[1]))|(dark&(P[0]|P[1])),Qn=(wing&N[0]&N[1])|(dark&(N[0]|N[1]));assert(pc(Qp)==12&&pc(Qn)==12&&!(Qp&Qn));
 B bP=p|(qr&~wn),bN=wn&~qr, cP=z|(adj[i]&~vn),cN=vn&~adj[i];
 // B=W-d_q has old -2 at q; Q(q)=-1. B*=W*-d_i has -2 at i; Q(i)=1.
 B plus2=bP&Qn,minus2=bN&Qp,plus2r=cP&Qp,minus2r=cN&Qn;
 if(plus2||plus2r)return false;
 if(a[0]+a[1]>20)return !minus2&&!minus2r; // marked raw 123/125 is genuine
 if(pc(minus2)!=1||pc(minus2r)!=1)return false;
 int j0=-1;for(int j=0;j<12;j++)if((minus2|minus2r)==(one(j)|one(qi[j])))j0=j;
 if(j0<0||j0==i)return false;
 // Which Wilson field has positive endpoint z is fixed: its restored positive other endpoint must be U_j.
 B negalt=(bN&~(Qp|Qn))|(Qp&~(bP|bN|r))|r;
 B negralt=(cN&~(Qp|Qn))|(Qn&~(cP|cN|s))|s;
 B npneg=(minus2&one(j0))?negalt:negralt;
 B nppos=(minus2&one(j0))?((bP&~(Qp|Qn))|(Qn&~(bP|bN|r))):((cP&~(Qp|Qn))|(Qp&~(cP|cN|s)));
 B nbd=adj[j0];if(npneg&nbd)return false; // raw-1 adjacent to t gives a nonunit 226
 pay.targetU=npneg|(nbd&~nppos);pay.partner=j0;assert(pc(pay.targetU)==24);return true;
}
