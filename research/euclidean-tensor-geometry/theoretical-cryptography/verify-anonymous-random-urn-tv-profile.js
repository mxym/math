#!/usr/bin/env node
'use strict';
// Synthetic random-urn checks only. Exact rational identities are separate
// from the floating proportional-size and growing-sample limit checks.
const ok=(t,msg)=>{if(!t)throw Error(msg)};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
function R(a,b=1){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const d=gcd(a,b);return[a/d,b/d]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const sub=(a,b)=>R(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
const abs=a=>[a[0]<0n?-a[0]:a[0],a[1]];
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const less=(a,b)=>a[0]*b[1]<b[0]*a[1];
const num=a=>Number(a[0])/Number(a[1]);
const fact=[1n];for(let j=1;j<=16;j++)fact.push(fact.at(-1)*BigInt(j));
const bin=(a,b)=>{if(b<0||b>a)return 0n;let x=1n;for(let j=0;j<b;j++)x=x*BigInt(a-j)/BigInt(j+1);return x};
const ps=[R(1,4),R(1,4),R(1,2)], v=[1,-1,0];
const G=ps.map((p,i)=>ps.map((q,j)=>R(v[i]*v[j])));
const S=ps.map((p,i)=>ps.map((q,j)=>sub(i===j?p:R(0),mul(p,q))));
const L=G.map((r,i)=>r.map((g,j)=>sub(g,S[i][j])));
const orderedScore=h=>L.reduce((s,r,i)=>r.reduce((t,l,j)=>
  add(t,mul(R(h[i]*(h[j]-(i===j?1:0))),div(l,mul(ps[i],ps[j])))),s),R(0));
let types=0,m2rows=0;
for(const w of [8,32,128,512]){
  const n=w*w, N=[n/4,n/4,n/2], a=N.map((x,j)=>x+w*v[j]),b=N.map((x,j)=>x-w*v[j]);
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){
    const c=i===j?1:0, prob=R(BigInt(a[i]*(a[j]-c)+b[i]*(b[j]-c)),2n*BigInt(n)*BigInt(n-1));
    ok(eq(sub(prob,mul(ps[i],ps[j])),div(L[i][j],R(n-1))),"exact 2-draw correction");m2rows++;
  }
  for(let m=1;m<=9;m++){
    const C=2n*bin(n,m);let err=R(0),tv=R(0),leading=R(0),total=R(0);
    for(let i=0;i<=m;i++)for(let j=0;j+i<=m;j++){
      const h=[i,j,m-i-j], multin=fact[m]/(fact[i]*fact[j]*fact[h[2]]);
      const p=R(multin*(2n**BigInt(h[2])),4n**BigInt(m));
      const q=R(a.reduce((s,x,l)=>s*bin(x,h[l]),1n)+b.reduce((s,x,l)=>s*bin(x,h[l]),1n),C);
      const t=div(mul(p,orderedScore(h)),R(2*n));
      err=add(err,abs(sub(sub(q,p),t)));tv=add(tv,abs(sub(q,p)));leading=add(leading,abs(t));
      total=add(total,q);types++;
    }
    ok(eq(total,R(1)),"exact urn distribution normalization");
    if(w===512)ok(less(mul(err,R(n)),R(1,200)),"fixed-sample expansion error");
    ok(!less(err,abs(sub(tv,leading))),"absolute comparison");
  }
}
function floatingTV(n,m,Ns,p=.5){
  const F=new Float64Array(n+1);for(let j=1;j<=n;j++)F[j]=F[j-1]+Math.log(j);
  const bo=(a,b)=>b<0||b>a?-Infinity:F[a]-F[b]-F[a-b];
  const z=bo(n,m),q=Math.log(p),r=Math.log(1-p);
  let TV=0,S=0;
  for(let j=0;j<=m;j++){
    const hg=Ns.reduce((s,N)=>s+Math.exp(bo(N,j)+bo(n-N,m-j)-z),0)/Ns.length;
    const ref=Math.exp(bo(m,j)+q*j+r*(m-j));
    TV+=Math.abs(hg-ref);S+=hg;
  }
  ok(Math.abs(S-1)<5e-8,"floating urn normalization");
  return TV/2;
}
const phi=(x,v=1)=>Math.exp(-x*x/(2*v))/Math.sqrt(2*Math.PI*v);
let macro=0;
const dt=.0002;
for(let i=-24000;i<=24000;i++){
  const z=i*dt,m=Math.sqrt(.5);
  macro+=.5*dt*Math.abs((phi(z-m,.125)+phi(z+m,.125))/2-phi(z,.25));
}
const macroResults=[256,4096,65536].map(n=>floatingTV(n,n/2,[n/2-Math.sqrt(n),n/2+Math.sqrt(n)]));
ok(Math.abs(macroResults[2]-macro)<.001&&Math.abs(macroResults[2]-macro)<Math.abs(macroResults[0]-macro),
  "proportional nonnormal convolution");
const subResults=[4096,65536,262144].map(n=>{
  const m=Math.floor(n**.75);return (n/m)*floatingTV(n,m,[n/2]);
});
ok(Math.abs(subResults[2]-phi(1))<.02&&Math.abs(subResults[2]-phi(1))<Math.abs(subResults[0]-phi(1)),
  "sublinear quadratic normal constant");
// Verify the anonymous urn reduction on a fixed-size sparse finite-group
// arithmetic example by comparing unordered color-count frequencies.
function subs(n,k){
  const a=[];for(let i=0;i<1<<n;i++){
    const v=Array.from({length:n},(_,j)=>j).filter(j=>i>>j&1);
    if(v.length===k)a.push(v)
  }return a;
}
let cases=0;const n0=7, m0=3;
const counts=[0n,0n,0n,0n],oracle=[0n,0n,0n,0n];
for(const A of subs(n0,2))for(const B of subs(n0,3)){
  const C=Array(n0).fill(0);
  for(const a of A)for(const b of B)C[(a+b)%n0]++;
  const bit=C.map(c=>c%2);
  const q=bit.reduce((s,b)=>s+b,0);
  for(let j=0;j<=m0;j++)oracle[j]+=bin(q,j)*bin(n0-q,m0-j);
  for(const W of subs(n0,m0))counts[W.reduce((s,x)=>s+bit[x],0)]++;
  cases++;
}
ok(counts.every((x,i)=>x===oracle[i]),"finite-group anonymous urn reduction");
console.log('PASS exact synthetic urn types / two-draw rows / finite-group populations:',types,m2rows,cases);
console.log('PASS floating anonymous macro limit:',macro.toFixed(9),macroResults[2].toFixed(9));
console.log('PASS floating sublinear coefficient:',phi(1).toFixed(9),subResults[2].toFixed(9));
