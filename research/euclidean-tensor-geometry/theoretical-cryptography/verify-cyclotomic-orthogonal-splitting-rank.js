#!/usr/bin/env node
"use strict";

// Exact finite checks for the orbit formula and a quotient-metric fixture.
const ck=(p,s)=>{if(!p)throw Error(s);};
function gcd(a,b){for(;b;)[a,b]=[b,a%b];return a;}
const divisors=n=>Array.from({length:n},(_,i)=>i+1).filter(k=>n%k===0);
const radical=n=>divisors(n).filter(k=>k>1&&divisors(k).length===2).reduce((x,y)=>x*y,1);
const phi=n=>Array.from({length:n},(_,i)=>i).filter(k=>gcd(k,n)===1).length;
function divMonic(a,b) {
  const r=a.slice(), q=Array(a.length-b.length+1).fill(0n);
  ck(b[b.length-1]===1n,"monic divisor");
  for(let i=q.length-1;i>=0;i--){
    q[i]=r[i+b.length-1];
    for(let j=0;j<b.length;j++) r[i+j]-=q[i]*b[j];
  }
  ck(r.every(x=>x===0n),"exact polynomial division");
  return q;
}
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const substitute=(a,m)=>{const r=Array((a.length-1)*m+1).fill(0n); for(let i=0;i<a.length;i++)r[i*m]=a[i];return r;};
const identity=d=>Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>i===j?1:0));
const transpose=a=>a[0].map((_,i)=>a.map(r=>r[i]));
const mul=(a,b)=>a.map(r=>b[0].map((_,j)=>r.reduce((v,x,i)=>v+x*b[i][j],0)));
const scale=(a,c)=>a.map(r=>r.map(x=>c*x));
const flatEq=(a,b)=>same(a.flat(),b.flat());
function main(){
  const out={primitiveRootTuples:0,substitutions:0,dyadicPackings:0,d4:0,schurFixtures:0};
  const powers=new Map();
  for(let c=1;c<=240;c++){
    let cp=Array(c+1).fill(0n);cp[0]=-1n;cp[c]=1n;
    for(const h of divisors(c)) if(h<c) cp=divMonic(cp,powers.get(h));
    ck(cp.length===phi(c)+1,"cyclotomic degree");
    powers.set(c,cp);
    for(const m of divisors(c)){
      const h=c/m, good=radical(h)===radical(c);
      ck(same(substitute(powers.get(h),m),cp)===good,"primitive orbit polynomial");
      out.substitutions++;
      for(let a=0;a<h;a++)if(gcd(a,h)===1){
        const all=Array.from({length:m},(_,j)=>a+j*h);
        ck(all.every(k=>gcd(k,c)===1)===good,"primitive lift criterion");
        ck(new Set(all).size===m,"full lift set");
        out.primitiveRootTuples++;
      }
    }
  }
  for(let N=1;N<=128;N*=2)for(const m0 of divisors(N)){
    const coins=divisors(N).filter(m=>m%m0===0), z=Array(4*N+4).fill(false);z[0]=true;
    for(let j=1;j<z.length;j++)z[j]=coins.some(m=>m<=j&&z[j-m]);
    for(let a=1;a<=3*N;a++){
      const p=z.findIndex((v,j)=>j>=a&&v);
      ck(p===m0*Math.ceil(a/m0),"dyadic minimum cover");
      out.dyadicPackings++;
    }
  }
  // The signed 4-cycle on the even-sum root lattice has primitive order 8.
  const basis=[[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]];
  const tj=x=>[-x[3],x[0],x[1],x[2]];
  function coordinates(x){
    const s=x.reduce((a,b)=>a+b,0),d=s/2;
    ck(s%2===0,"even-sum preservation");
    return [x[0],x[0]+x[1],d-x[3],d];
  }
  const B=transpose(basis),T=transpose(basis.map(x=>coordinates(tj(x)))),Q=mul(transpose(B),B);
  ck(flatEq(mul(B,T),transpose(basis.map(tj))),"D4 action in its integral basis");
  ck(flatEq(mul(transpose(T),mul(Q,T)),Q),"D4 invariant Gram");
  ck(flatEq(mul(mul(T,T),mul(T,T)),scale(identity(4),-1)),"D4 primitive eighth root");
  out.d4=3;

  // A rank-one source, a collapsing axis and a bounded axis.  The Schur
  // quotient of [[1,a*s,b],[a*s,s^2,0],[b,0,1]] on the small axis is
  // [[1-a^2,b],[b,1]].  Use a=p/D,b=q/D, epsilon=(p+q)/D.
  const D=128n;
  for(let p=0n;p<=24n;p++)for(let q=0n;q<=24n;q++)for(let r=1n;r<=14n;r++){
    const s=1n<<r;  // collapsing scale 1/s
    const x=D*D*s*s, b=p*D*s, c=D*D; // Schur diagonal numerator x*c-b^2
    ck(x*c-b*b===D*D*s*s*(D*D-p*p),"exact collapsed-axis diagonal");
    const e=p+q, diagMinus=e*D-p*p,diagPlus=e*D+p*p,off=q*D;
    ck(diagMinus>=0n && diagMinus*(e*D)>=off*off,"lower near-product sandwich");
    ck(diagPlus>=0n && diagPlus*(e*D)>=off*off,"upper near-product sandwich");
    out.schurFixtures++;
  }
  console.log("PASS cyclotomic orthogonal-splitting fixtures:",JSON.stringify(out));
  return out;
}
main();
