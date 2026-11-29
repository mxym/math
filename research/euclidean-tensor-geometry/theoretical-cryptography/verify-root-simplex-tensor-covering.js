#!/usr/bin/env node
'use strict';
const ok=(v,s)=>{if(!v)throw Error(s);};
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function centered(x,n){return ((x+n)%(2*n)+2*n)%(2*n)-n;}
let sc=0;
for(let N=2;N<=1000;N++){
 let s=0;for(let j=0;j<N;j++){const u=centered(2*j-(N+1),N);s+=u*u;sc++;}
 ok(3*s===N*(N*N-1),'exact equispaced midpoint value');
}
function tuple(r,k,fn){const x=Array(r).fill(0);function go(i){if(i===r){fn(x);return;}for(let a=0;a<k;a++){x[i]=a;go(i+1);}}go(0);}
const mod=(a,b)=>((a%b)+b)%b, dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
let fibers=0;
for(let N=2;N<=37;N++)for(let d=1;d<=3;d++){
 for(let run=0;run<13;run++){
  const k=Array.from({length:d},(_,i)=>((run+5)*(i+1)**3+3*i*i+7*N)%((i+2)*N)-N);
  const g=k.reduce(gcd,N);let count=0;
  tuple(d,N,a=>{if(mod(dot(k,a),N)===0)count++;});
  ok(count===g*N**(d-1),'exact composite character fibers');
  let div=0;for(let j=1;j<=g;j++)if(g%j===0){for(let a=1;a<=j;a++)if(gcd(a,j)===1)div++;}
  ok(div===g,'totient divisor identity');fibers++;
 }
}
let corr=0;
for(let d=1;d<=5;d++)for(let n=1;n<=5;n++)for(let j=0;j<15;j++){
 const v=Array.from({length:n},(_,i)=>Array.from({length:d},(_,h)=>mod((i+1)**2*(h+2)+3*j,7)-3));
 const y=Array.from({length:n},(_,i)=>Array.from({length:d},(_,h)=>mod((i+2)*(h+1)+j,5)-2));
 const q=Array.from({length:n},(_,i)=>2+((i+j)%3)),w=v.map((x,i)=>(q[i]-1)*dot(x,x));
 const count=q.reduce((a,b)=>a*b,1),norm=x=>dot(x,x),E=Array(n).fill(0);
 function go(i,X){
  if(i<n){for(let b=0;b<q[i];b++)go(i+1,[...X,v[i].map(x=>x*(b===0?q[i]-1:-1))]);return;}
  const R=Array.from({length:d},(_,h)=>X.reduce((s,x)=>s+x[h],0));
  for(let l=0;l<n;l++){
   const Z=X[l].map((x,h)=>x-y[l][h]),D=Z.map((x,h)=>x-R[h]);
   E[l]+=norm(D)-norm(Z);
  }
 }
 go(0,[]);
 for(let i=0;i<n;i++){ok(E[i]===count*(w.reduce((a,b)=>a+b,0)-2*w[i]),'exact dependent-sum variance correction');corr++;}
}
console.log('PASS exact scalar distances, character fibers, and variance correction cases:',sc,fibers,corr);
