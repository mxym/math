#!/usr/bin/env node
"use strict";
const Z=BigInt;
function insist(x,s){if(!x)throw Error(s);}
const bin=(n,k)=>{if(k<0||k>n)return 0n;let r=1n;for(let j=1;j<=k;j++)r=r*Z(n-j+1)/Z(j);return r;};
function joint(n,K,s,k,l,a=1n,b=1n) {
  let T=0n;
  for(let c=Math.max(0,k-s,l-s);c<=Math.min(k,l,n-s);c++){
    const g=Z(K-1),j=k+l-c;
    T+=bin(n-s,c)*bin(s,k-c)*bin(s,l-c)*g**Z(j)*a**Z(k+l)*b**Z(2*n-k-l);
  }
  return T;
}
function tilted(n,K,s,k,l,a,b){
  const cK=Z(K-1)*a*a,c0=b*b,rK=Z(K-1)*a,r0=b;
  let T=0n;
  for(let c=Math.max(0,k-s,l-s);c<=Math.min(k,l,n-s);c++){
    T+=bin(n-s,c)*cK**Z(c)*c0**Z(n-s-c)*
        bin(s,k-c)*rK**Z(k-c)*r0**Z(s-k+c)*bin(s,l-c)*rK**Z(l-c)*r0**Z(s-l+c);
  }
  return T;
}
function heat(n,K,s,k,l){
  let A=0n;
  for(let u=0;u<=s;u++){
    const j=l-k+u;if(j<0||j>s)continue;
    A+=bin(k,u)*bin(n-k,s-u)*bin(s,j)*Z(K-1)**Z(j);
  }
  return A;
}
let tilt=0,stat=0,slopes=0;
for(let K=2;K<=5;K++)for(let n=1;n<=10;n++)for(let s=0;s<=n;s++){
  for(let k=0;k<=n;k++)for(let l=0;l<=n;l++){
    const j=joint(n,K,s,k,l);
    insist(j*bin(n,s)===bin(n,k)*Z(K-1)**Z(k)*heat(n,K,s,k,l),"stationary joint law");stat++;
    for(const [a,b] of [[1n,2n],[2n,3n],[3n,5n]]){
      insist(tilted(n,K,s,k,l,a,b)===joint(n,K,s,k,l,a,b),"exact tilt factor");tilt++;
    }
  }
}
const mul=([a,b],[c,d])=>[a*c,b*d], add=([a,b],[c,d])=>[a*d+b*c,b*d];
const lt=([a,b],[c,d])=>a*d<b*c;
for(let K=2n;K<=6n;K++)for(let u=1n;u<16n;u++)for(let s=1n;s<=17n;s++){
  const r=16n,m=17n,K0=K-1n;
  const g1=[K0*u,r+K0*u],g2=[K0*u*u,r*r+K0*u*u];
  const x=add(mul([s,m],g1),mul([m-s,m],g2)),z=[x[0],K0*(x[1]-x[0])];
  insist(lt([u*u,r*r],z)&&!lt([u,r],z),"strict boundary slope");
  slopes++;
}
const samples=[];
for(const n of [32,64,128,256]){
  const K=2,p=0.5,s=n/2,q=n/4,x=q/n;
  const N=n,ss=s;
  const bc=Array.from({length:N-ss+1},(_,k)=>Number(bin(N-ss,k)));
  const br=Array.from({length:ss+1},(_,k)=>Number(bin(ss,k)));
  const pi=Array.from({length:q+1},(_,k)=>Number(bin(N,k)));
  const J=(k,l)=>{
    let z=0;
    for(let r=Math.max(0,k-ss,l-ss);r<=Math.min(k,l,N-ss);r++)z+=bc[r]*br[k-r]*br[l-r];
    return z;
  };
  const j0=J(q,q);
  const M=Array.from({length:q+1},(_,k)=>Array.from({length:q+1},(_,l)=>J(k,l)/j0*pi[q]/Math.sqrt(pi[k]*pi[l])));
  let v=Array(q+1).fill(1/Math.sqrt(q+1)),last=0;
  for(let j=0;j<120;j++){
    const y=M.map(r=>r.reduce((a,z,k)=>a+z*v[k],0));
    last=Math.hypot(...y);v=y.map(z=>z/last);
  }
  let lo=0,hi=1;
  const g=a=>p*a/(1-p+p*a);
  for(let k=0;k<60;k++){
    const u=(lo+hi)/2;
    if(((N-ss)*g(u*u)+ss*g(u))/N<x)lo=u;else hi=u;
  }
  const u=(lo+hi)/2,z=x*(1-p)/(p*(1-x)),c=1/(1-u*u/z);
  samples.push([n,last,c]);
}
insist(samples.every((row,i)=>row[1]<row[2]&&(!i||row[1]>samples[i-1][1])),"finite rank-one convergence illustration");
console.log("PASS exact stationary/tilted counts and rational slope comparisons:",stat,tilt,slopes);
console.log("Observed λ/D_q and limiting factor on synthetic examples: "+JSON.stringify(samples));
