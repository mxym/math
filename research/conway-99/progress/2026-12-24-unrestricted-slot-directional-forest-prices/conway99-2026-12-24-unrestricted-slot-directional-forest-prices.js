// Node >=16, exact integer minimization. No source data, solver, or float.
"use strict";
function cap(r,k){
 const W=58*(r-k), N=98*r+32*(r-k)**2;
 const odd=2*r-4*k;
 let out=-1;
 for(let b=0;b<=99-odd;b++){
  const ev=99-b-odd;
  const x=Array.from({length:99-b},(_,i)=>i<odd?1:2);
  let s=odd+2*ev;
  if(s>W || ((W-s)%2)) continue;
  while(s<W){ const i=x.indexOf(Math.min(...x)); x[i]+=2; s+=2; }
  if(x.reduce((c,z)=>c+z*z,0)<=N)out=b;
 }
 return out;
}
const blind=[[11,13,15],[10,12,14],[9,11,13],[9,10,12],[8,9,11],[7,8,10]];
for(let r=15;r<=20;r++){
 const row=[0,1,2].map(k=>cap(r,k));
 if(String(row)!==String(blind[r-15]))throw Error("blind");
 const maxslots=[0,1,2].map(k=>Math.min(560,Math.floor(240*(r-2*k)/(r-8-k))));
 console.log(r,JSON.stringify(row),JSON.stringify(maxslots),JSON.stringify(row.map((b,k)=>b*maxslots[k])));
}
for(let u=10;u<=17;u++){
 const caps=[];
 for(let k=0;k<=u-10;k++){
  const m=u-k;
  caps.push(Math.floor((m*m-19*m+99-k)/3));
 }
 console.log("sum",2*u,JSON.stringify(caps));
}

function both(u,k){
 let n=0,m=u-k,C=m*m-19*m+99-k;
 for(let dp=0;dp<=k;dp++){let dn=k-dp;
  for(let E=4*Math.abs(dp-dn);5*E<=2*C;E+=2){
   n=Math.max(n,Math.min(Math.floor((2*C-5*E)/6),Math.floor((4*u+E-16*k+4*dp*dn)/4)));
  }
 }
 return n;
}
for(let u=10;u<=17;u++)console.log("joint",2*u,JSON.stringify(Array.from({length:u-9},(_,k)=>both(u,k))));
