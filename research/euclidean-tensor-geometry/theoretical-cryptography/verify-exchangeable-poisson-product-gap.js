#!/usr/bin/env node
"use strict";

// Finite exact sanity checks for the proof, not numerical certification of a limit.
const ck = (p, label) => { if (!p) throw Error(label); };
const abs = n => n < 0n ? -n : n;
function gcd(a, b) {
  for (a = abs(a), b = abs(b); b; ) [a, b] = [b, a % b];
  return a;
}
function Q(a, b = 1n) {
  const c = gcd(a, b) * (b < 0n ? -1n : 1n);
  return [a / c, b / c];
}
const add = (a,b) => Q(a[0]*b[1]+a[1]*b[0], a[1]*b[1]);
const mul = (a,b) => Q(a[0]*b[0], a[1]*b[1]);
const neg = a => [-a[0],a[1]];
const pow = (a,k) => Q(a[0]**BigInt(k), a[1]**BigInt(k));
const eq = (a,b) => a[0]*b[1] === b[0]*a[1];
function* counts(n, q, h=[]) {
  if(q === 1) { yield [...h,n]; return; }
  for(let k=0;k<=n;k++) yield* counts(n-k,q-1,[...h,k]);
}
const cc = [1,0,-1,0], ss = [0,1,0,-1];
function fourierNumerator(hist,k) {
  let re=0,im=0;
  for(let x=0;x<4;x++) { re+=hist[x]*cc[(x*k)%4]; im+=hist[x]*ss[(x*k)%4]; }
  return [re,im];
}
function pair(h,k) {
  let r = 0, s = 0;
  for(let x=0;x<4;x++) for(let y=0;y<4;y++) {
    const w=h[x]*(h[y]- +(x===y)), j=(k*(x-y)+12)%4;
    r+=w*cc[j]; s+=w*ss[j];
  }
  ck(s===0,"pair is real");
  return r;
}
function checkVariance(n,u) {
  const k=BigInt(u.length),d=(n*(n-1n))**k,e=(n*n)**k;
  const a=u.reduce((v,w)=>v*(w-n),1n),b=u.reduce((v,w)=>v*w,1n);
  const num=d*e+(n-1n)*a*e-n*d*b,den=n*d*e;
  ck(num>=0n && (n-1n)*num<=den,"uniform variance bound");
  return [num,den];
}
function* vectors(h,v=[]) {
  if(h.every(x=>x===0)) { yield v; return; }
  for(let x=0;x<h.length;x++) if(h[x]) {
    const hh=h.slice(); hh[x]--;
    yield* vectors(hh,[...v,x]);
  }
}
function histogramSum(xs,ys) {
  const h=[0,0,0,0];
  for(let i=0;i<xs.length;i++)h[(xs[i]+ys[i])%4]++;
  return h;
}
function main() {
  const out={oneMark:0,variance:0,enumeratedOutputs:0,alias:0,scalar:0};
  for(let n=2;n<=14;n++) {
    const all=new Set();
    for(const h of counts(n,4)) for(let k=1;k<4;k++) {
      const [r,s]=fourierNumerator(h,k),u=r*r+s*s;
      ck(pair(h,k)===u-n,"ordered-pair identity");
      all.add(BigInt(u));out.oneMark++;
    }
    for(const i of all)for(const j of all)for(const k of all) {
      checkVariance(BigInt(n),[i,j,k]);out.variance++;
    }
    checkVariance(BigInt(n),[]);
  }
  const endpoint=checkVariance(2n,[0n,0n]);
  ck(endpoint[0]===endpoint[1],"negative pair-product extremizer");
  for(let n=2;n<=4;n++) {
    const hs=[...counts(n,4)];
    for(const h of hs)for(const j of hs) {
      const x=[...vectors(h)],y=[...vectors(j)],nxy=x.length*y.length;
      for(let k=1;k<4;k++) {
        let a=0,b=0,c=0;
        for(const u of x)for(const v of y) {
          const [r,s]=fourierNumerator(histogramSum(u,v),k);
          a+=r;b+=s;c+=r*r+s*s; out.enumeratedOutputs++;
        }
        const [r,s]=fourierNumerator(h,k),[t,w]=fourierNumerator(j,k);
        ck(n*a===nxy*(r*t-s*w)&&n*b===nxy*(r*w+s*t),"mean independent check");
        ck(n*(n-1)*(c-n*nxy)===nxy*pair(h,k)*pair(j,k),"second moment independent check");
      }
    }
  }
  for(let q=5;q<=35;q+=2)for(let den=2;den<=13;den++)for(let num=1;num<den;num++) {
    const x=Q(BigInt(num),BigInt(den)), xq=pow(x,q), base=add(neg(pow(x,2)),pow(x,q-2));
    ck(base[0]<0n,"odd alias has negative sign");
    let sum=Q(0n);
    for(let m=0;m<5;m++) {
      const a=add(neg(pow(x,2+m*q)),pow(x,q-2+m*q));
      sum=add(sum,m%2?neg(a):a);
    }
    ck(eq(mul(sum,add(Q(1n),xq)),mul(base,add(Q(1n),pow(xq,5)))),"odd alias geometric identity");
    out.alias++;
  }
  for(let q=4;q<=32;q+=2)for(let m=-101;m<=101;m++) if((m-2)%q===0) {
    ck(m!==0 && Math.abs(m)%2===0,"even alias sign");out.alias++;
  }
  // Positive Fourier with a negative generator; generating support with a Fourier
  // zero; subgroup Haar whose spectral set is its entire annihilator.
  const f=(h,k) => fourierNumerator(h,k);
  const one=f([70,15,0,15],1),two=f([70,15,0,15],2);
  ck(one[0]===70&&one[1]===0&&two[0]===40&&two[1]===0&&100*two[0]<one[0]**2,"negative log coefficient fixture");
  ck(f([3,2,1,2],1)[0]===2&&f([3,2,1,2],2)[0]===0,"generating Fourier support with a zero");
  ck(f([1,0,1,0],1)[0]===0&&f([1,0,1,0],2)[0]===2,"Haar subgroup support"); out.scalar=3;
  console.log("PASS exchangeable-Poisson histogram and alias identities:",JSON.stringify(out));
  return out;
}
main();
