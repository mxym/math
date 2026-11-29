#!/usr/bin/env node
"use strict";
const Z=BigInt;
function insist(ok,s){if(!ok)throw Error(s);}
function bin(n,k){
  if(k<0||k>n||n<0)return 0n;
  let v=1n;for(let i=1;i<=k;i++)v=v*Z(n+1-i)/Z(i);return v;
}
function fall(n,k){let v=1n;for(let j=0;j<k;j++)v*=Z(n-j);return v;}
function raw(N,K,s,k,l) {
  let x=0n;
  for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++){
    const a=l-k+i,h=i+j+a;
    if(a<0||a>N-k||h>s)continue;
    x+=bin(k,i)*bin(k-i,j)*Z(K-2)**Z(j)*bin(N-k,a)*Z(K-1)**Z(a)*bin(N-h,s-h);
  }
  return x;
}
const sphere=(n,K,k)=>bin(n,k)*Z(K-1)**Z(k);
const word=(z,n,K)=>Array.from({length:n},()=>{const a=z%K;z=Math.floor(z/K);return a;});
let rows=0,pairs=0,diagonals=0,tridiagonals=0;
for(let K=2;K<=5;K++)for(let N=1;N<=(K<=3?6:4);N++){
  const all=Array.from({length:K**N},(_,z)=>word(z,N,K));
  for(let k=0;k<=N;k++){
    const x=Array.from({length:N},(_,i)=>+(i<k));
    const count=Array.from({length:N+1},()=>Array(N+1).fill(0n));
    for(const y of all){
      const l=y.filter(x=>x!==0).length,h=y.filter((u,i)=>u!==x[i]).length;
      count[l][h]++;pairs++;
    }
    for(let s=0;s<=N;s++)for(let l=0;l<=N;l++){
      const direct=count[l].reduce((v,c,h)=>v+c*bin(N-h,s-h),0n);
      const f=raw(N,K,s,k,l);
      insist(f===direct,"radial row enumeration");rows++;
      insist(sphere(N,K,k)*f===sphere(N,K,l)*raw(N,K,s,l,k),"weighted symmetry");
      if(k===l){
        let d=0n;
        for(let m=0;m<=s;m++)d+=bin(k,m)*bin(N-k,s-m)*bin(s,m)*Z(K-1)**Z(m);
        insist(f===d,"diagonal identity");diagonals++;
      }
      if(s===1){
        const val=k===l?N+k*(K-2):l===k+1?(N-k)*(K-1):l===k-1?k:0;
        insist(f===Z(val),"one-address tri-diagonal row");tridiagonals++;
      }
    }
  }
}
function group(moduli) {
  const n=moduli.reduce((s,k)=>s*k,1),I=Array.from({length:n},(_,i)=>i);
  const V=I.map(x=>moduli.map(m=>{const z=x%m;x=Math.floor(x/m);return z;}));
  const add=I.map(i=>I.map(j=>{
    let d=1,v=0;for(let k=0;k<moduli.length;k++){
      v+=d*((V[i][k]+V[j][k])%moduli[k]);d*=moduli[k];
    }return v;
  }));
  return {n,I,V,add};
}
const pow=(x,k,p)=>{let r=1;while(k){if(k%2)r=r*x%p;x=x*x%p;k=Math.floor(k/2);}return r;};
let subgroups=0,blockTerms=0;
for(const dims of [[2,2],[4],[2,3],[3,3],[2,2,2],[4,3],[8]]){
  const {n,I,V,add}=group(dims),p=241;
  const roots=dims.map(m=>{
    for(let x=2;x<p;x++){
      const r=pow(x,(p-1)/m,p);
      if(Array.from({length:m-1},(_,j)=>j+1).every(j=>pow(r,j,p)!==1))return r;
    }throw Error("character root");
  });
  const chi=V.map(a=>V.map(b=>a.reduce((v,d,j)=>v*pow(roots[j],d*b[j],p)%p,1)));
  const support=I.filter(i=>i%3!==2),amp=support.map(i=>1+(i*i+11*i)%23);
  for(let mask=1;mask<(1<<n);mask+=2){
    const H=I.filter(i=>mask&(1<<i));
    if(!H.every(x=>H.every(y=>mask&(1<<add[x][y]))))continue;
    let time=0,frequency=0;
    for(const h of H){
      let a=0,b=0;
      for(let j=0;j<support.length;j++){
        const x=chi[support[j]][h];a=(a+amp[j]*x)%p;b=(b+amp[j]*pow(x,p-2,p))%p;
      }
      time=(time+a*b)%p;
    }
    for(let i=0;i<support.length;i++)for(let j=0;j<support.length;j++){
      const x=support[i],y=support[j];
      if(H.every(h=>chi[x][h]===chi[y][h]))
        frequency=(frequency+H.length*amp[i]*amp[j])%p;
      blockTerms++;
    }
    insist(time===frequency,"quotient-block Fourier identity");subgroups++;
  }
}
let limits=0,maxErr=0;
function asym(rho,q,s,k,l){
  let v=0;
  for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++){
    const a=l-k+i,h=i+j+a;
    if(a<0||h>s)continue;
    v+=Number(bin(k,i)*bin(k-i,j)*fall(s,h))/Number(fall(a,a))*rho**(j+(i+a)/2);
  }
  return rho**(-s)*Math.sqrt(Number(fall(l,l))/Number(fall(k,k)))*v;
}
for(const rho of [0.5,1,2,3])for(let s=0;s<=4;s++)for(let k=0;k<=4;k++)for(let l=0;l<=4;l++){
  const N=4096,K=rho*N,e=asym(rho,4,s,k,l);
  const y=Math.sqrt(Number(sphere(N,K,k))/Number(sphere(N,K,l)))*Number(raw(N,K,s,k,l))/Number(bin(N,s))/rho**s;
  insist(Math.abs(e-y)<=0.015*Math.max(1,e),"fixed-count scaled spectrum");
  maxErr=Math.max(maxErr,Math.abs(e-y)/Math.max(1,e));limits++;
}
console.log("PASS brute words/radial entries/diagonals/one-address:",pairs,rows,diagonals,tridiagonals);
console.log("PASS quotient Fourier identities:",subgroups,blockTerms);
console.log("PASS scaled constant cases/max relative discrepancy:",limits,maxErr);
