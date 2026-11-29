#!/usr/bin/env node
'use strict';
const ok=(x,s)=>{if(!x)throw Error(s)};
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function R(a,b=1){a=BigInt(a);b=BigInt(b);if(b<0){a=-a;b=-b}ok(b!==0n,'rational denominator');const g=gcd(a,b);return[a/g,b/g];}
const O=R(0),I=R(1),ad=(x,y)=>R(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),ng=x=>[-x[0],x[1]],su=(x,y)=>ad(x,ng(y)),mu=(x,y)=>R(x[0]*y[0],x[1]*y[1]),di=(x,y)=>R(x[0]*y[1],x[1]*y[0]),iv=x=>di(I,x),pw=(x,k)=>R(x[0]**BigInt(k),x[1]**BigInt(k)),lt=(x,y)=>x[0]*y[1]<y[0]*x[1],mx=(x,y)=>lt(x,y)?y:x;
const sum=x=>x.reduce(ad,O), FIX=1n<<160n;
const ceil=(a,b)=>(a+b-1n)/b, upRat=x=>R(ceil(FIX*x[0],x[1]),FIX), downRat=x=>R((FIX*x[0])/x[1],FIX);
function expLo(x,n=48){ok(!lt(x,O),'nonnegative exp');let s=FIX,y=FIX;for(let j=1n;j<=BigInt(n);j++){y=(y*x[0])/(x[1]*j);s+=y;}return R(s,FIX);}
function expHi(x,n=32){ok(!lt(x,O)&&lt(x,R(n+2)),'exp tail');let s=FIX,y=FIX;for(let j=1n;j<=BigInt(n);j++){y=ceil(y*x[0],x[1]*j);s+=y;}const h=ceil(y*x[0],x[1]*BigInt(n+1));return R(s+ceil(h*BigInt(n+2)*x[1],BigInt(n+2)*x[1]-x[0]),FIX);}
const en=x=>lt(x,O)?expHi(ng(x)):upRat(iv(expLo(x)));
const enLo=x=>downRat(iv(expHi(x))), fl=x=>x[0]>=0n?x[0]/x[1]:-((-x[0]+x[1]-1n)/x[1]);
const asNum=x=>Number(ceil(x[0]*1000000n,x[1]))/1000000;
const Q=1n<<64n;
function lgSmall(a,b){const g=a-b,h=a+b;ok(g>=0n&&3n*g<=h,'range reduction');let L=0n,G=g,H=h;for(let j=0;j<32;j++){L+=(2n*G*Q)/(BigInt(2*j+1)*H);G*=g*g;H*=h*h;}return[L,L+33n];}
ok(18n*Q<520n*3n**65n,'artanh remainder');
const l2=lgSmall(2n,1n);
function lg(a,b=1){a=BigInt(a);b=BigInt(b);let e=0n;while(a>=2n*b){b*=2n;e++;}while(a<b){a*=2n;e--;}const [x,y]=lgSmall(a,b);return e>=0n?[x+e*l2[0],y+e*l2[1]]:[x+e*l2[1],y+e*l2[0]];}

const EL=x=>lt(x,O)?iv(expHi(ng(x),72)):expLo(x,72);
const EH=x=>lt(x,O)?iv(expLo(ng(x),72)):expHi(x,72);
const LOG=x=>lg(x[0],x[1]).map(y=>R(y,Q));
const p=R(559,500), B0=R(79,50), P0=R(1257,1000), ell=R(49,50), N=97;
const dec=s=>{const [a,b='']=String(s).split('.');return R(BigInt(a+b),10n**BigInt(b.length))};
const Lg=[null];for(let j=1;j<=N+1;j++)Lg.push(LOG(R(j)));
const S=[[O,O]];
for(let n=1;n<=N;n++){
  const c=R(n*(n+1));let L=ng(mu(c,Lg[n][1])),U=ng(mu(c,Lg[n][0]));
  for(let i=1;i<=n+1;i++){L=ad(L,mu(R(2),Lg[i][0]));U=ad(U,mu(R(2),Lg[i][1]));}
  for(let i=1;i<=n;i++){
    L=ad(L,ad(mu(R(i),Lg[i][0]),mu(R(i-1),Lg[i+1][0])));
    U=ad(U,ad(mu(R(i),Lg[i][1]),mu(R(i-1),Lg[i+1][1])));
  }
  S.push([EL(su(Lg[n+1][0],di(U,c))),EH(su(Lg[n+1][1],di(L,c)))]);
}
S[1]=[I,I]; // two points, one fixed at zero
for(let n=2;n<=N;n++)
  ok(lt(mu(R(2),S[n-1][1]),ad(S[n-2][0],S[n][0])),'strict prefix convexity '+n);
ok(lt(mu(R(N),B0),S[N][0]),'terminal cutoff');
ok(lt(pw(mu(R(2),p),2),R(5)),'pair threshold');
ok(lt(R(157,50),su(mu(R(16),su(R(1,5),R(1,375))),R(4,239))),'lower pi via Machin');

function packcheck(B,P){
  ok(lt(B,pw(di(su(EL(P),I),R(2)),2)),'packing log '+B.toString());
}
packcheck(B0,P0);
const loss=x=>su(I,EH(ng(x)));
const term=(t,e)=>EH(ng(mu(t,su(e,I))));
function pack(d,t,B,P){
  return mu(R(9,16),EH(su(mu(R(d),P),mu(t,su(B,I)))));
}
function prefix(d,t,L,U){
  function a(n,i){
    let x=mx(mu(R(n),L),S[n][i]);
    if(U!==null)x=mx(x,su(S[n+1][i],U));
    return x;
  }
  let v=pack(d,t,B0,P0);
  for(let n=1;n<N;n++){
    const e=mx(L,su(a(n,0),a(n-1,1)));
    v=ad(v,term(t,e));
  }
  return v;
}
function geomCheck(d,t,u,r,a,b,Sr,G){
  ok(lt(mu(R(d),di(u,t)),su(ad(EL(ng(r)),mu(R(d-1),EL(di(r,R(d-1))))),R(d))),'radius from Jensen');
  ok(lt(a,b)&&lt(b,EL(ng(r))),'uniform weight lower and affine tangent');
  ok(lt(di(mu(R(2),u),mu(t,b)),pw(Sr,2)),'RMS log enclosure');
  const x=su(I,a), base=su(I,mu(a,EH(r)));
  ok(lt(O,base),'inside logarithm');
  const num=su(su(LOG(x)[1],di(mu(a,r),x)),LOG(base)[0]);
  const den=ad(su(EL(ng(r)),I),r);
  ok(lt(O,den)&&lt(O,num),'positive scalar curvature ratio');
  ok(lt(G,mu(x,EL(ng(di(mu(di(num,den),u),t))))),'affine intercept');
}
function smallE(u,t,a,G,Sr,sm){
  const L=su(su(mu(R(2),p),I),di(u,t));
  return sm.map(([E,n,sd])=>[E,n,mx(L,mx(ad(mu(a,E),G),su(E,mu(sd,Sr))))]);
}
function smallSum(d,t,pairs){
  if(d===4){
    ok(pairs.length===1&&pairs[0][1]===2&&lt(pairs[0][2],R(3,2)),'quartic pair gate');
    const e=pairs[0][2];return ad(term(t,e),term(t,su(R(3),e)));
  }
  return sum(pairs.map(([e,n,v])=>mu(R(n),term(t,v))));
}
const low=[[R(3,2),2,R(9,8)],[R(5,3),3,R(5,4)]];
ok(lt(R(5,4),pw(low[0][2],2))&&lt(R(14,9),pw(low[1][2],2)),'small variances');
ok(lt(mu(R(27648),pw(R(7,12),6)),R(1125)),'quartic Schur cutoff');
function phi(n){let k=0;for(let i=1;i<=n;i++)if(gcd(BigInt(n),BigInt(i))===1n)k++;return k;}
for(let n=1;n<15;n++)ok(phi(n)%8!==0,'no even quartic conductor '+n);
function fund(n){for(let j=2;j*j<=n;j++)if(n%(j*j)===0)return 0;return n%4===1?n:4*n;}
const ds=[];for(let r=2;r<=21;r++){const m=fund(r);if(m&&m<21)ds.push(m);}
ok(ds.sort((a,b)=>a-b).join()==='5,8,12,13,17','first positive quadratic discriminants');
ok(8*12*13>1125&&5*17*21>1125,'biquadratic large lower cases');
ok(5*8*fund(10)>1125&&5*12*fund(15)>1125&&5*13*fund(65)>1125,'biquadratic small lower cases');
const cfg=[
  {d:4,B:R(2),P:dec('1.343'),st:['1.056','.426','.325','.315','.314'],small:low.slice(0,1),
   rows:[
    ['.4039','.66771','.27365','.612','.28340','0','.2313'],
    ['.3447','.70843','.22802','.661','.24390','1.254','.124'],
    ['.2501','.77872','.15924','.743','.18245','1.277','.0399'],
    ['.1403','.86909','.08551','.849','.10454','1.305','.0114'],
    ['.0746','.92811','.04423','.917','.05723','1.322','.0062'],
    ['.0549','.94657','.03230','.938','.04306','1.328','.0054'],
    ['.0512','.95008','.03009','.942','.04035','0','0']]},
  {d:5,B:R(9,5),P:dec('1.304'),st:['.500','.129','.114'],small:[],
   rows:[
    ['.2485','.77996','.13646','.744','.19878','0','.0467'],
    ['.1574','.85436','.08345','.831','.12967','1.267','.0175'],
    ['.0957','.90873','.04953','.894','.08100','1.281','.0069'],
    ['.0599','.94185','.03055','.932','.05230','1.290','.0039'],
    ['.0450','.95599','.02280','.949','.03874','0','0']]},
  {d:6,B:R(11,6),P:dec('1.311'),st:['.294','.055','.051'],small:low,
   rows:[
    ['.1683','.84510','.08004','.824','.13909','1.273','.0068'],
    ['.0607','.94110','.02770','.933','.05264','1.297','.0012'],
    ['.0255','.97482','.01144','.971','.02311','0','0']]}
];
for(const {d,B,P,st,small,rows} of cfg){
  const t=R(157*d,50);
  let u=null;
  for(const v0 of st){
    const v=dec(v0),U=u===null?null:ad(I,di(u,t));
    const L=U===null?p:mx(p,su(mu(R(2),p),U));
    const f=prefix(d,t,L,U);
    if(u===null)ok(lt(ad(f,R(1,64)),I),'excludes missing or nonunit short profile');
    ok(lt(f,loss(v)),'pair step '+d+' '+v0);u=v;
  }
  for(const row of rows){
    const [r,b,Sr,a,G,PP,v]=row.map(dec);
    geomCheck(d,t,u,r,a,b,Sr,G);
    const L=ad(mu(a,B),G), data=smallE(u,t,a,G,Sr,small);
    if(lt(O,v)){
      const big=lt(O,PP)?(packcheck(L,PP),pack(d,t,L,PP)):
                prefix(d,t,L,ad(I,di(u,t)));
      ok(lt(ad(big,smallSum(d,t,data)),loss(v)),'canonical step '+d+' '+row);
      u=v;
      continue;
    }
    packcheck(B,P);
    const c=iv(b);
    ok(lt(ell,mu(su(I,u),su(I,di(mu(R(2),mu(pw(c,2),u)),pw(b,2))))),'root curvature factor');
    const D=su(mu(a,t),R(d,3)), beta=su(L,I);
    ok(lt(O,D)&&lt(R(2),mu(mu(a,t),B))&&lt(I,mu(t,beta)),'high Hessian monotonicity');
    const big=mu(di(mu(a,t),R(2)),mu(sum([di(pw(B,2),D),di(mu(R(2),B),pw(D,2)),di(R(2),pw(D,3))]),
               EH(su(mu(R(d),P),mu(t,beta)))));
    const sm=sum(data.map(([E,n,e])=>{
      ok(lt(I,mu(t,su(e,I))),'small Hessian monotonicity');
      return mu(mu(R(n),pw(E,2)),term(t,e));
    }));
    const ratio=mu(di(mu(R(d-1),mu(t,pw(c,2))),mu(b,ell)),ad(big,sm));
    ok(lt(ratio,R(17,20)),'strict curvature '+d);
    console.log('PASS degree, final u, radius, curvature ratio upper:',d,asNum(u),asNum(r),asNum(ratio));
  }
}
console.log('PASS 96 convex prefixes, terminal, quadratic and quartic discriminant cutoffs, all rows');
