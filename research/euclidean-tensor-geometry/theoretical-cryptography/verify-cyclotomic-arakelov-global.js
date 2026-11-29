#!/usr/bin/env node
'use strict';
// Exact rational constants and synthetic cyclotomic residue-degree fixtures.
const ok=(x,s)=>{if(!x)throw Error(s)};
const gcd=(a,b)=>{while(b!==0n)[a,b]=[b,a%b];return a<0n?-a:a};
function R(a,b=1){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]}
const add=(x,y)=>R(x[0]*y[1]+x[1]*y[0],x[1]*y[1]);
const sub=(x,y)=>add(x,[-y[0],y[1]]);
const mul=(x,y)=>R(x[0]*y[0],x[1]*y[1]);
const div=(x,y)=>R(x[0]*y[1],x[1]*y[0]);
const pow=(x,n)=>R(x[0]**BigInt(n),x[1]**BigInt(n));
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const ONE=R(1);
function expBounds(x,n=64){
  let v=ONE,s=ONE;
  for(let j=1;j<=n;j++){v=div(mul(v,x),R(j));s=add(s,v)}
  ok(lt(x,R(n+2)),'Taylor tail has a geometric bound');
  return [s,add(s,div(div(mul(v,x),R(n+1)),sub(ONE,div(x,R(n+2)))))];
}
const exLo=(x,n)=>expBounds(x,n)[0],exHi=(x,n)=>expBounds(x,n)[1];

const zeta6=div(ONE,sub(ONE,R(21,8192)));
ok(lt(div(R(729),R(728)),div(ONE,sub(ONE,R(1,512)))),'small norm-three Euler factor');
ok(lt(zeta6,R(1003,1000)),'uniform zeta_6');
const am=mul(R(63),div(R(1003,1000),exLo(R(96,5))));
const ah=div(R(9,8*64),exLo(R(64,5)));
ok(lt(add(add(R(3,1000),am),ah),R(1,250)),'global shell budget');
ok(lt(R(1,747),R(47,24576)),'local log radius');
ok(lt(R(7,2),exLo(R(13,10)))&&lt(R(891,250),exLo(R(51,40))),'packing exponents');
ok(lt(R(41),pow(R(641,100),2))&&lt(R(3,2),pow(R(5,4),2)),'square-root bounds');
ok(lt(pow(R(47,5),2),R(89))&&lt(R(89),pow(R(19,2),2)),'trace minimizers');
ok(lt(exHi(R(21,16)),R(4))&&lt(R(14,5),exLo(R(21,20))),'canonical trace gap');
const a=R(15,16),b=R(41,25),d=R(64),t=R(192),D=sub(mul(a,t),div(d,R(3)));
const hiCoef=mul(div(mul(a,t),D),add(add(pow(b,2),div(mul(R(2),b),D)),div(R(2),pow(D,2))));
ok(lt(hiCoef,R(4)),'high-tail prefactor');
const mediumRatio=mul(div(R(6),a),mul(mul(d,t),mul(R(2047),
    mul(pow(b,2),div(exHi(R(32,13)),exLo(div(t,R(8))))))));
const highRatio=mul(div(R(24),a),div(t,exLo(mul(d,R(27,80)))));
ok(lt(mediumRatio,R(1,4))&&lt(highRatio,R(1,4)),'tail-to-shell endpoint comparisons');

function phi(m){
  let a=m,b=m;
  for(let p=2;p*p<=a;p++)if(a%p===0){
    while(a%p===0)a/=p;b=b/p*(p-1);
  }
  if(a>1)b=b/a*(a-1);
  return b
}
function fOrder(p,k){
  if(k===1)return 1;
  let a=p%k,f=1;while(a!==1){a=(a*p)%k;f++;ok(f<=k,'finite order fixture')}
  return f
}
function isPrime(p){for(let a=2;a*a<=p;a++)if(p%a===0)return false;return p>=2}
const primes=Array.from({length:36},(_,i)=>i+2).filter(isPrime);
let groups=0,factors=0,small=0;
for(let M=3;M<=2048;M++){
  const d=phi(M);if(d<64||(M&(M-1))===0)continue;
  let anomalies=0;groups++;
  for(const p of primes){
    let k=M;while(k%p===0)k/=p;
    const f=fOrder(p,k),g=phi(k)/f;
    const U=BigInt(p)**BigInt(f);
    ok(Number.isInteger(g)&&g>0&&BigInt(g)<=U&&BigInt(k)<=U,'cyclotomic residue degree fixture');
    ok(U!==2n,'no norm-two factors outside dyadic conductor');
    if(U<8n){anomalies++;if(U===3n)ok(g===1,'norm-three factor is single');small++}
    factors++;
  }
  ok(anomalies<=1,'at most one small rational prime');
}
console.log('PASS exact zeta bounds, global budget, canonical shell gap, strict local ratios.');
console.log('PASS synthetic conductor / prime factor / small-factor cases:',groups,factors,small);
