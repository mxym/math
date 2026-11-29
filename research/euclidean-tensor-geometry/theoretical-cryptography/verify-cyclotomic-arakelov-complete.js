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
const st=[[1,1118],[10,1202],[12,1253],[14,1292],[16,1323],[20,1369],[24,1403],[28,1429],[32,1449],[40,1480],[48,1501],[56,1518],[64,1530],[80,1549],[96,1563],[128,1580],[192,1599],[256,1610],[384,1621],[512,1627],[768,1633],[1024,1636],[1536,1640],[2048,1640]];
const Q=1n<<64n;
function lgSmall(a,b){const g=a-b,h=a+b;ok(g>=0n&&3n*g<=h,'range reduction');let L=0n,G=g,H=h;for(let j=0;j<32;j++){L+=(2n*G*Q)/(BigInt(2*j+1)*H);G*=g*g;H*=h*h;}return[L,L+33n];}
ok(18n*Q<520n*3n**65n,'artanh remainder');
const l2=lgSmall(2n,1n);
function lg(a,b=1){a=BigInt(a);b=BigInt(b);let e=0n;while(a>=2n*b){b*=2n;e++;}while(a<b){a*=2n;e--;}const [x,y]=lgSmall(a,b);return e>=0n?[x+e*l2[0],y+e*l2[1]]:[x+e*l2[1],y+e*l2[0]];}
const tab=[null];for(let j=1;j<=2048;j++)tab.push(lg(j));
for(const [N,z] of st.slice(1)){let m=BigInt(N*(N-1)),U=m*(lg(z,1000)[1]-tab[N-1][0]);for(let j=1;j<=N;j++)U+=2n*tab[j][1];for(let j=1;j<N;j++)U+=BigInt(j)*tab[j][1]+BigInt(j-1)*tab[j+1][1];ok(U<0n,'Schur threshold '+N);}
const p=R(559,500),Z=R(1003,1000),b0=R(41,25);
ok(lt(pw(mu(R(2),p),2),R(5)),'pair threshold');
const zetaLog=sum([[3,1],[4,1],[5,2],[7,2]].map(([u,g])=>R(g,u**6-1)).concat([R(5,2*8**4)]));
ok(lt(iv(su(I,zetaLog)),Z),'uniform zeta6');
for(const [B,S,L] of [[b0,R(641,500),R(51,40)],[R(3),R(26,15),R(3,2)],[R(5,3),R(13,10),R(129,100)],[R(6),R(49,20),R(9,5)]])
  ok(lt(B,pw(S,2))&&lt(ad(I,mu(R(2),S)),expLo(L)),'packing logs');
function stair(t,z){return sum(st.slice(0,-1).map(([N,e],i)=>mu(R(st[i+1][0]-N),en(mu(t,su(mx(z,R(e,1000)),I))))));}
const gl=[[8,[R(5,6),R(11,100),R(31,500),R(29,500)],R(3,20),R(6,7),R(97,100)],
 [10,[R(8,25),R(19,1000),R(2,125)],R(3,40),R(12,13),R(99,100)],
 [12,[R(29,200),R(13,2000),R(61,10000)],R(1,20),R(19,20),R(99,100)]];
for(const [d,us,r,a,ell] of gl){const t=R(3*d),H=mu(R(9,16*d),en(R(129*d,200))),other=ad(H,mu(su(Z,I),ad(I,stair(t,p))));let L=p;
  for(const u of us){const error=ad(other,stair(t,L));ok(lt(error,su(I,en(u))),'global bootstrap '+d+' '+u);L=mx(p,su(su(mu(R(2),p),I),di(u,t)));}
  const u=us.at(-1);ok(lt(di(u,R(6)),ad(su(enLo(r),I),r)),'log radius '+d);
  ok(lt(a,enLo(r))&&lt(ell,su(I,di(u,R(2)))),'local constants '+d);
}
function facts(n){let a=[];for(let p=2;p*p<=n;p++){let e=0;while(n%p===0){e++;n/=p;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);return a;}
const phi=n=>facts(n).reduce((s,[p])=>s/p*(p-1),n);
const mob=n=>{const a=facts(n);return a.some(([,e])=>e>1)?0:a.length%2?-1:1;};
const w=M=>M%2?2*M:M;
function shells(M,B){const d=phi(M);
  const G=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>{
    const k=M/Number(gcd(BigInt(M),BigInt(Math.abs(i-j))));return R(mob(k)*d,phi(k));
  }));
  const P=G.map(y=>y.slice()),D=[],x=Array(d).fill(0n),H=new Map();let visits=0;
  for(let i=0;i<d;i++){D.push(P[i][i]);ok(lt(O,D[i]),'positive Schur pivot');
    for(let j=i+1;j<d;j++)for(let k=j;k<d;k++){P[j][k]=su(P[j][k],di(mu(P[i][j],P[i][k]),D[i]));P[k][j]=P[j][k];}}
  B=mu(R(d),B);
  function go(i,s){visits++;if(i<0){let direct=O;for(let j=0;j<d;j++)for(let k=0;k<d;k++)direct=ad(direct,mu(G[j][k],R(x[j]*x[k])));
    ok(direct[1]===1n&&direct[0]===s[0]&&s[1]===1n,'integer trace leaf');
    H.set(Number(s[0]),(H.get(Number(s[0]))??0)+1);return;}
    let y=O;for(let j=i+1;j<d;j++)y=ad(y,mu(P[i][j],R(x[j])));y=di(y,D[i]);
    const q=fl(ng(y));for(const [start,dir] of [[q,-1n],[q+1n,1n]])for(let j=start;;j+=dir){
      const s2=ad(s,mu(D[i],pw(ad(R(j),y),2)));if(lt(B,s2))break;x[i]=j;go(i-1,s2);}
  }
  go(d-1,O);ok(H.get(d)===w(M)&&Number(H.get(0))===1,'root shell');
  return {d,w:w(M),visits,H:[...H].sort((a,b)=>a[0]-b[0])};
}
const cases=new Map();for(let M=1;M<=200;M++)if(M%4!==2){const d=phi(M);if(d<=10){if(!cases.has(d))cases.set(d,[]);cases.get(d).push(M);}}
ok(JSON.stringify([...cases.entries()].sort((a,b)=>a[0]-b[0]))===JSON.stringify([[1,[1]],[2,[3,4]],[4,[5,8,12]],[6,[7,9]],[8,[15,16,20,24]],[10,[11]]]),'small conductor completeness');
function integralFactor(a,t,d,B,K){const D=su(mu(a,t),R(d,3));
  const left=mu(di(mu(a,t),D),sum([pw(B,2),di(mu(R(2),B),D),di(R(2),pw(D,2))]));
  ok(lt(left,R(K))&&lt(R(2),mu(mu(a,t),B)),'polynomial tail factor');
}
const mC=(a,t)=>ad(di(pw(iv(a),2),R(2)),di(iv(a),mu(R(3),t)));
const tterm=(a,E)=>su(mu(a,E),I),tail=(c,L,d,a,t,B)=>mu(R(c),en(su(mu(t,tterm(a,B)),mu(L,R(d)))));
for(const [M,i] of [[15,0],[20,0],[24,0],[11,1]]){
  const {d,w,visits,H}=shells(M,R(3)),t=R(3*d),[,us,r,a,ell]=gl[i];
  integralFactor(a,t,d,R(3),12);
  const low=sum(H.filter(([q])=>q>d).map(([q,n])=>{
    const E=R(q,d);ok(lt(I,mu(t,tterm(a,E))),'finite t monotonicity');
    return mu(mu(R(n),pw(E,2)),en(mu(t,tterm(a,E))));
  }));
  ok(lt(I,mu(t,tterm(a,R(3)))),'tail t monotonicity');
  const high=tail(12,R(3,2),d,a,t,R(3));
  const ratio=mu(di(mu(R(d),mu(t,mC(a,t))),mu(R(w),mu(a,ell))),ad(low,high));
  ok(lt(ratio,R(4,5)),'low field strict local ratio '+M);
  console.log('PASS local field, exact trace histogram, Schur nodes, ratio upper:',M,JSON.stringify(H),visits,asNum(ratio));
}
{
  const d=12,t=R(36),[,us,r,a,ell]=gl[2],B=R(5,3),L=R(129,100);
  integralFactor(a,t,d,B,4);
  const lo=di(mu(mu(R(d),mu(t,mC(a,t))),mu(R(9,2),en(mu(t,tterm(a,R(3,2)))))),mu(a,ell));
  const hi=di(mu(mu(t,mC(a,t)),tail(2,L,d,a,t,B)),mu(a,ell));
  ok(lt(R(2),mu(t,tterm(a,R(3,2))))&&lt(I,mu(R(d),su(mu(R(3),tterm(a,B)),L))),'large cutoff monotonicity');
  ok(lt(ad(lo,hi),R(1,4)),'uniform local ratio d>=12');console.log('PASS uniform local bound d>=12:',asNum(ad(lo,hi)));
}
{
  const M=5,{d,w,visits,H}=shells(M,R(6)),t=R(12),B=R(6),L=R(9,5),low=H.filter(([q])=>q>6);
  ok(JSON.stringify(H)===JSON.stringify([[0,1],[4,10],[6,20],[10,20],[14,60],[16,50],[20,30],[24,60]]),'quartic shells');
  ok(lt(R(125),R(144))&&lt(R(5),pw(R(9,4),2))&&lt(R(13,8),expLo(R(1,2))),'Minkowski, sqrt5, fundamental interval');
  ok(lt(R(3,5),enLo(R(1,2)))&&lt(di(R(3,5),su(R(3,5),R(1,9))),R(2)),'quartic outer packing');
  const sinhHi=x=>{const y=expHi(x);return di(su(y,iv(y)),R(2));};
  const coshHi=x=>{const y=expHi(x);return di(ad(y,iv(y)),R(2));};
  const coshLo=x=>sum([I,di(pw(x,2),R(2)),di(pw(x,4),R(24))]);
  let m=O;
  for(let i=2;i<10;i++){
    const l=R(i,20),h=R(i+1,20),a=enLo(h);
    const f=su(mu(R(3,2),coshLo(h)),mu(R(9,8),sinhHi(h)));
    ok(lt(I,f)&&lt(I,mu(a,R(5,2))),'positive outer gaps');
    const rr=en(mu(t,di(pw(l,2),R(2))));
    const first=ad(en(mu(t,su(f,I))),en(R(6)));
    const lo=sum(low.map(([q,n])=>mu(R(n,w),en(mu(t,tterm(a,R(q,d)))))));
    const hi=di(tail(2,L,d,a,t,B),R(w)),total=sum([rr,first,lo,hi]);
    ok(lt(total,I),'quartic outer interval '+i);m=mx(m,total);
  }
  const h=R(1,10),a=R(9,10),c=iv(a),ell=R(24,25),C=coshHi(h),S=sinhHi(h);
  ok(lt(a,enLo(h))&&lt(ell,su(I,mu(R(6),su(C,I)))),'quartic near origin constants');
  const E0=su(R(3,2),mu(R(9,8),S)),A=ad(mu(R(9,8),C),mu(R(3,2),S)),B2=ad(mu(R(3,2),C),mu(R(9,8),S));
  ok(lt(R(2),mu(t,su(E0,I)))&&lt(R(2),mu(t,tterm(a,R(5,2)))),'quartic t monotonicity');
  const first=mu(mu(R(2),ad(mu(t,pw(A,2)),B2)),en(mu(t,su(E0,I))));
  const lo=sum(low.map(([q,n])=>{const e=R(q,d);return mu(mu(R(n,w),ad(mu(t,pw(mu(c,e),2)),mu(c,e))),en(mu(t,tterm(a,e))));}));
  integralFactor(a,t,d,B,50);
  const hi=mu(di(tail(50,L,d,a,t,B),R(w)),ad(mu(t,pw(c,2)),di(c,B)));
  const ratio=di(sum([first,lo,hi]),ell);ok(lt(ratio,R(1,2)),'quartic strict local ratio');
  console.log('PASS zeta_5 outer intervals/upper and inner ratio:',8,asNum(m),asNum(ratio),'trace shells/nodes',JSON.stringify(H),visits);
}
console.log('PASS 23 Schur cutoffs, zeta bound, three global bootstraps, local bounds and five exact trace spectra.');
// Independent integer boxes in the prime tensor basis, not a second Schur run.
function cube(dim,r,fn){const a=Array(dim).fill(0);function go(i){if(i===dim){fn(a);return;}for(let z=-r;z<=r;z++){a[i]=z;go(i+1);}}go(0);}
function add1(m,q,n=1){m.set(q,(m.get(q)??0)+n);}
function primeBox(p,B,r){
  const G=new Map(),L=(p-1)*B;ok((r+1)**2*p>2*L,'complete prime box');
  cube(p-1,r,x=>{let s=0,t=0;for(const z of x){s+=z;t+=z*z;}const q=p*t-s*s;if(q<=L)add1(G,q);});
  return G;
}
function blocks(p,nb,B,r){
  const G=primeBox(p,B,r),L=(p-1)*B;let H=new Map([[0,1]]);
  for(let i=0;i<nb;i++){let J=new Map();for(const [v,n] of H)for(const [u,m] of G)if(v+u<=L)add1(J,v+u,n*m);H=J;}
  return new Map([...H].map(([q,n])=>[q*nb,n]));
}
function tensorBox15(){
  const H=new Map();ok(3**2*15>24*4,'complete tensor box');
  cube(8,2,x=>{let q=0,s=0,u=0,v=0;for(let i=0;i<4;i++){const a=x[i],b=x[i+4];u+=a;v+=b;s+=a*a+b*b;q+=(a+b)**2;}
    const e=15*s-5*q-3*(u*u+v*v)+(u+v)**2;if(e<=24)add1(H,e);});
  return H;
}
for(const [M,B,A] of [[5,6,primeBox(5,6,3)],[11,3,primeBox(11,3,2)],[15,3,tensorBox15()],
  [20,3,blocks(5,2,3,2)],[24,3,blocks(3,4,3,2)]]){
  const exact=JSON.stringify([...A].sort((a,b)=>a[0]-b[0]));
  ok(exact===JSON.stringify(shells(M,R(B)).H),'independent tensor shell agreement at '+M);
}
console.log('PASS independently enumerated all five shell spectra in prime tensor coordinates.');
