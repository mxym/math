#!/usr/bin/env node
'use strict';
const ok=(v,s)=>{if(!v)throw Error(s);};
function parts(N){
  let g=3;while((g+2)**2<=N)g+=2;
  const h=(g-1)/2,total=(N-g)/2,q=Math.floor(total/h),r=total%h;
  const m=[g];for(let j=0;j<h;j++)m.push(q+(j<r?1:0),q+(j<r?1:0));
  ok(m.reduce((a,b)=>a+b,0)===N&&Math.min(...m)===g&&Math.max(...m)<=g+8,'block partition');
  return m;
}
function create(N,m){
 const sw=x=>{const y=x.slice();[y[0],y[1]]=[y[1],y[0]];return y;};
 const g=m.length;
 function map(x){
   const U=[],B=[];let off=0;
   for(const p of m){const z=x.slice(off,off+p);B.push(z[0]);U.push(z.map(v=>v-z[0]));off+=p;}
   const B2=sw(U[0]).map(v=>-v),U2=[sw(B)];
   for(let i=1;i<g;i+=2)U2.push(sw(U[i+1]),sw(U[i]).map(v=>-v));
   const Z=U2.flatMap((vec,i)=>vec.map(v=>v-vec[0]+B2[i]));
   return Z.map(v=>v-Z.at(-1));
 }
 return map;
}
function LPD(A){
 const B=A.map(r=>r.slice()),n=B.length;let old=1n;
 for(let i=0;i<n-1;i++){
   const p=B[i][i];ok(p>0n,'positive leading minor');
   for(let j=i+1;j<n;j++)for(let k=j;k<n;k++){
     const q=B[j][k]*p-B[j][i]*B[i][k];ok(q%old===0n,'exact Bareiss');
     B[k][j]=B[j][k]=q/old;
   }
   old=p;
 }
 ok(B[n-1][n-1]>0n,'positive full determinant');
}
let E=0;
for(const N of [9,11,15,23,25,27,35,37,47,49,51,63,65,79,81,83,99]){
 const n=N-1,m=parts(N),g=m.length,up=3*g+Math.max(...m)*(2*g+5),map=create(N,m),V=[];
 for(let j=0;j<n;j++){
   const x=Array(N).fill(0);x[j]=1;
   const y=map(x),z=map(y);ok(z.every((v,h)=>v===-x[h]),'exact lattice square');V.push(y.slice(0,n));E++;
   const x2=x.map(v=>v+5),y2=map(x2);ok(y.every((v,h)=>v===y2[h]),'quotient invariance');
 }
 const sum=V.map(x=>x.reduce((u,v)=>u+v,0));
 const A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>{
   const dots=V[i].reduce((u,v,h)=>u+v*V[j][h],0),base=(i===j?N:0)-1;
   const f=N*dots-sum[i]*sum[j];
   return BigInt(up*base-g*f);
 }));
 LPD(A);
 console.log('PASS N, block sizes, rational squared-norm upper:',N,JSON.stringify(m),up+'/'+g);
}
console.log('PASS exact integral action columns and 17 rational operator checks:',E);
