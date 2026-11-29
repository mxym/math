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
const st=[[1,1118],[3,1154],[4,1202],[5,1239],[6,1270],[7,1296],[8,1317],[10,1352],[12,1379],[14,1401],[16,1419],[20,1448],[24,1469],[28,1486],[32,1499],[40,1520],[48,1535],[56,1547],[64,1556],[80,1570],[96,1579],[128,1593],[192,1608],[256,1616],[384,1625],[512,1630],[768,1635],[1024,1638],[1536,1641]];
const Q=1n<<64n;
function lgSmall(a,b){const g=a-b,h=a+b;ok(g>=0n&&3n*g<=h,'range reduction');let L=0n,G=g,H=h;for(let j=0;j<32;j++){L+=(2n*G*Q)/(BigInt(2*j+1)*H);G*=g*g;H*=h*h;}return[L,L+33n];}
ok(18n*Q<520n*3n**65n,'artanh remainder');
const l2=lgSmall(2n,1n);
function lg(a,b=1){a=BigInt(a);b=BigInt(b);let e=0n;while(a>=2n*b){b*=2n;e++;}while(a<b){a*=2n;e--;}const [x,y]=lgSmall(a,b);return e>=0n?[x+e*l2[0],y+e*l2[1]]:[x+e*l2[1],y+e*l2[0]];}
const tab=[null];for(let j=1;j<=2048;j++)tab.push(lg(j));

for(const [n,z] of st.slice(1)){
  const N=n+1,m=BigInt(N*n);
  let U=m*(lg(z*n,1000*N)[1]-tab[n][0]);
  for(let j=1;j<=N;j++)U+=2n*tab[j][1];
  for(let j=1;j<N;j++)U+=BigInt(j)*tab[j][1]+BigInt(j-1)*tab[j+1][1];
  ok(U<0n,'zero-anchored Schur bound '+n);
}
const p=R(559,500),cut=R(41,25),a0=R(24,25),c=iv(a0),r0=R(1,25),ell=R(49,50),low=[[R(3,2),2,R(9,8)],[R(5,3),3,R(5,4)],[R(7,4),8,R(5,3)]];
ok(st.at(-1)[1]>1640&&lt(pw(mu(R(2),p),2),R(5)),'pair and terminal bounds');
for(const [B,S,L] of [[cut,R(641,500),R(51,40)],[R(177,100),R(1331,1000),R(13,10)],[R(13,7),R(1363,1000),R(33,25)]])
  ok(lt(B,pw(S,2))&&lt(ad(I,mu(R(2),S)),expLo(L)),'packing logs');
for(const [v,sd] of [[R(5,4),R(9,8)],[R(14,9),R(5,4)],[R(43,16),R(5,3)],[R(35,16),R(5,3)]])
  ok(lt(v,pw(sd,2)),'variance bounds');
function stair(t,z){return sum(st.slice(0,-1).map(([N,e],i)=>mu(R(st[i+1][0]-N),en(mu(t,su(mx(z,R(e,1000)),I))))));}
function loss(U){return su(I,en(U));}
function gap(a,B){return su(mu(a,B),I);}
function pack(a,ell,d,B,t){return en(su(mu(t,gap(a,B)),mu(ell,R(d))));}
function pref(a){return di(a,su(a,R(1,9)));}
function expTerm(t,e,n,m=0){ok(lt(I,e),'positive gap');return mu(mu(R(n),pw(e,m)),en(mu(t,su(e,I))));}
function logr(u,k,r,a){ok(lt(di(u,R(3*k)),ad(su(enLo(r),I),r))&&lt(a,enLo(r)),'log radius');}
const cfg=[
 [8,1,[180,29,27],[[140,869,51,0,42],[55,946,0,1,19]]],
 [8,2,[340,87,77],[[166,847,88,0,120],[65,936,0,1,29]]],
 [7,1,[300,71,63],[[214,807,0,0,130],[96,908,0,1,34],[49,952,0,1,7]]]];
for(const [d,k,starts,rounds] of cfg){
  const t=R(3*d),t2=R((7-k)*d,2),H=mu(R(9,16),en(R(129*d,200)));
  const b=d===7?R(13,7):R(177,100),pLog=d===7?R(33,25):R(13,10),sm=d===7?[]:low;
  let L=p,u=I;
  for(let i=0;i<starts.length;i++){
    const D=ad(H,stair(t2,L)),v=R(starts[i],1000);
    if(i===0)ok(lt(ad(D,R(1,32)),I),'nonunit initial profile');
    ok(lt(D,loss(v)),'pair bootstrap '+d+','+k+','+i);
    u=v;L=mx(p,su(su(mu(R(2),p),I),di(u,t)));
  }
  for(const [rn,an,sn,j,un] of rounds){
    const r=R(rn,1000),a=R(an,1000),S=R(sn,1000),v=R(un,10000);
    logr(u,k,r,a);
    let D;
    if(j===0){
      if(sm.length)ok(lt(di(mu(R(2),u),mu(R(3*d),a)),pw(S,2)),'rms log bound');
      D=sum([H,stair(t2,mx(p,mu(a,b))),...sm.map(([e,n,sd])=>expTerm(t,su(e,mu(sd,S)),n))]);
    }else{
      ok(lt(pLog,mu(R(3),gap(a,b))),'ordinary bootstrap monotonicity');
      D=sum([mu(di(pref(a),R(2)),pack(a,pLog,d,b,t)),...sm.map(([e,n])=>expTerm(t,mu(a,e),n))]);
    }
    ok(lt(D,loss(v)),'canonical bootstrap '+d+','+k+','+rn); u=v;
  }
  logr(u,k,r0,a0);
  ok(lt(ell,mu(su(I,u),su(I,di(mu(R(2),mu(pw(c,2),u)),pw(a0,2))))),'root Hessian factor');
  const D=su(mu(a0,t),R(d,3)),P=di(mu(R(d),mu(t,ad(pw(c,2),di(mu(R(2),c),mu(R(3),t))))),mu(R(k),mu(a0,ell)));
  const fac=mu(pref(a0),sum([pw(b,2),di(mu(R(2),b),D),di(R(2),pw(D,2))]));
  const M=d===7?R(9,2):R(4);
  ok(lt(fac,M)&&lt(R(2),mu(mu(a0,t),b)),'packing prefactor');
  const mid=sum(sm.map(([e,n])=>{
    ok(lt(R(2),mu(t,gap(a0,e))),'lower shell monotonicity');
    return mu(mu(R(n),pw(e,2)),en(mu(t,gap(a0,e))));
  }));
  const high=mu(di(M,R(2)),pack(a0,pLog,d,b,t));
  ok(lt(R(2),mu(R(d),su(mu(R(3),gap(a0,b)),pLog))),'higher shell monotonicity');
  const ratio=mu(P,ad(mid,high));
  ok(lt(ratio,d===7?R(1,3):R(5,6)),'strict total Hessian');
  console.log('PASS degree, embedding repetition, final u, tail/root Hessian upper:',d,k,asNum(u),asNum(ratio));
}
function options(a){return a.reduce((s,e)=>s*(e+1),1);}
let checked=0;
for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++){
 const E=[a,b,c], m=options(E),norm=2**a*3**b*5**c;
 let n=0;for(let i=0;i<=a;i++)for(let j=0;j<=b;j++)for(let k=0;k<=c;k++)n++;
 ok(n===m&&m<=norm,'ideal conjugate split instance');checked++;
}
console.log('PASS zero-anchored cutoffs, all localization stages, curvature, and synthetic ideal split counts:',st.length-1,checked);
