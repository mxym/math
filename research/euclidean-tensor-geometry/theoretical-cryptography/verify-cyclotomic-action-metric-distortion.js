#!/usr/bin/env node
"use strict";
function insist(ok,label){if(!ok)throw Error(label);}
let P=[1],Q=[1],corr=0,sym=0,ft=0,fftPlancherel=0;
for(let l=1;l<=512;l*=2){
  const ac=(v,j)=>v.slice(0,v.length-j).reduce((s,x,k)=>s+x*v[k+j],0);
  for(let j=0;j<l;j++){
    insist(ac(P,j)+ac(Q,j)===(j===0?2*l:0),"exact autocorrelation");corr++;
  }
  const A=[...P,...P.map(x=>-x)],W=[...A,...A.slice().reverse()],r=W.length;
  insist(W.every((x,i)=>x*x===1&&x===W[r-1-i])&&W.reduce((a,b)=>a+b,0)===0,"balanced real signs");sym++;
  let A2=0;
  for(let k=0;k<r;k++){
    let re=0,im=0;
    for(let j=0;j<r;j++){
      const u=Math.PI*k*(2*j+1)/r;
      re+=W[j]*Math.cos(u)/r;im+=W[j]*Math.sin(u)/r;
    }
    insist(Math.abs(im)<1e-10,"real correlation"); 
    const z=re*re+im*im;
    insist(z<=8/r+1e-10,"orbit correlation");
    A2+=z;ft++;
  }
  insist(Math.abs(A2-1)<1e-8,"Parseval");fftPlancherel++;
  const diag=Array.from({length:r},(_,j)=>BigInt(1+(j*j+37*j)%101));
  const form=u=>u.reduce((a,b,j)=>a+BigInt(b*b)*diag[j],0n);
  insist(form(W)===form(Array(r).fill(1)),"flat-pair equality for diagonal form");
  [P,Q]=[[...P,...Q],[...P,...Q.map(x=>-x)]];
}
let diag=0,pal=0,sum=0;
for(let r=2;r<=128;r*=2){
  const range=Array.from({length:r},(_,j)=>j), a=range.map(j=>j), b=range.map(j=>Math.min(j,r-j));
  for(const [g,val,both] of [[a,r-1,false],[b,r/2,true]]){
    const changes=range.map(j=>g[(j+1)%r]-g[j]); 
    insist(Math.max(...changes)===1,"forward norm attains generator bound");
    if(both)insist(Math.min(...changes)===-1,"inverse bound");
    else insist(Math.min(...changes)===-(r-1),"one-way sharp wrap");
    insist(Math.max(...g)-Math.min(...g)===val,"quadratic-form distortion");diag++;
  }
  for(const j of range){insist(b[(j+r/2)%r]+b[j]===r/2,"tent reflection");pal++;}
  for(const m of [2n,3n,4n,7n]){
    for (const [g,d] of [[a,r-1],[b,r/2]]){
      const f=g.reduce((s,j)=>s+m**BigInt(2*j),0n), t=g.reduce((s,j)=>s+m**BigInt(2*(d-j)),0n);
      insist(f===t,"averaging endpoint exact");sum++;
    }
  }
}
let constants=0,float=0;
for(let r=4;r<=16384;r*=2)for(const m of [1,1.25,2,4,8,16,32,64,128,1024,4096]){
  const H=Math.min(m*m,m*Math.sqrt(r)),S=H/64;
  const m2=m*m, bound=(1+(r-1)*m2)/(1+(r-1)/m2);
  insist(bound<=Math.min(m2*m2,r*m2)*(1+1e-12),"averaging interpolation");
  if(S>1){
    const crude=3*Math.sqrt(S)+2*Math.sqrt(2)*S/Math.sqrt(r);
    insist(crude*Math.sqrt(5/3)<m,"rounding margin");
    insist(Math.sqrt(3/5)*S>=H/100,"integral constant");
    constants++;
  }
  const s=(m-2*Math.sqrt(2)*m2/Math.sqrt(r)-6);
  if(s>=1){insist(s+2*Math.sqrt(2)*s*s/Math.sqrt(r)+6<=m+1e-12,"near-quadratic construction");float++;}
}
console.log("PASS autocorrelations, balanced signs, DFT comparisons and Parseval:",corr,sym,ft,fftPlancherel);
console.log("PASS extremal diagonal weights, reflection and arithmetic averaging:",diag,pal,sum);
console.log("PASS coarse interpolation and near-quadratic margins:",constants,float);
