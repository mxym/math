#!/usr/bin/env node
"use strict";

const ck=(p,s)=>{if(!p)throw Error(s);};
const abs=x=>x<0n?-x:x;
function* perms(xs){
  if(!xs.length){yield [];return;}
  const seen=new Set();
  for(let i=0;i<xs.length;i++)if(!seen.has(xs[i])){
    seen.add(xs[i]);
    for(const r of perms(xs.filter((_,j)=>i!==j)))yield[xs[i],...r];
  }
}
function hist(xs,q){
  const h=Array(q).fill(0n);for(const x of xs)h[x]++;
  return h;
}
function conv(a,b){
  const q=a.length,c=Array(q).fill(0n);
  for(let i=0;i<q;i++)if(a[i])for(let j=0;j<q;j++)if(b[j])c[(i+j)%q]+=a[i]*b[j];
  return c;
}
function main(){
  const out={histogramPairs:0,assignmentRows:0,supportBounds:0,alias:0,taylor:0};
  let seed=76329;
  const rnd=n=>{seed=(1664525*seed+1013904223)>>>0;return (seed>>>8)%n;};
  for(const q of [2,3,4,5,7,17,41,101])for(let n=2;n<=4;n++)for(let trial=0;trial<20;trial++){
    const x=Array.from({length:n},()=>rnd(q)),y=Array.from({length:n},()=>rnd(q));
    const ref=conv(hist(x,q),hist(y,q)),X=[...perms(x)],Y=[...perms(y)];
    let sum=0n;const N=BigInt(n);
    for(const a of X)for(const b of Y){
      const z=hist(a.map((t,i)=>(t+b[i])%q),q);
      sum+=z.reduce((s,t,i)=>s+(t*N-ref[i])**2n,0n);
      out.assignmentRows++;
    }
    ck(sum*BigInt(n-1)<=BigInt(X.length*Y.length)*N**4n,"size-free empirical squared residual");
    out.histogramPairs++;
  }
  for(const q of [2,3,5,11,31,251])for(let trial=0;trial<150;trial++){
    const x=hist(Array.from({length:20},()=>rnd(q)),q),y=hist(Array.from({length:20},()=>rnd(q)),q);
    const A=Array.from({length:q},()=>rnd(4)<2);
    const diff=x.map((t,i)=>abs(t-y[i]));
    const all=diff.reduce((s,t)=>s+t,0n),inside=diff.reduce((s,t,i)=>s+(A[i]?t:0n),0n);
    const tail=y.reduce((s,t,i)=>s+(A[i]?0n:t),0n);
    ck(all<=2n*(inside+tail),"tightness converts squared-mass comparison to TV");
    out.supportBounds++;
  }
  for(let q=5;q<=89;q+=2)for(let d=2;d<=23;d++)for(let p=1;p<d;p++){
    // (x^2-x^(q-2))/(1+x^q) >= x^2(1-x)/2.
    const a=BigInt(p),b=BigInt(d),k=BigInt(q),left=2n*b**3n*(a**2n*b**(k-2n)-a**(k-2n)*b**2n);
    const right=a**2n*(b-a)*(b**k+a**k);
    ck(left>=right,"odd modulus coefficient lower magnitude");
    out.alias++;
  }
  for(let den=8;den<130;den++)for(let a=0;a*8<=den;a++){
    // |z|<=2a, 1/(1-2a)<=2. Multiplying out the log tail majorizer.
    const d=BigInt(den),p=BigInt(a);
    ck(4n*p*p*d<=8n*p*p*(d-2n*p),"small-mark log remainder");
    out.taylor++;
  }
  console.log("PASS alphabet-uniform compound-Poisson checks:",JSON.stringify(out));
  return out;
}
main();
