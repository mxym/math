"use strict";
// Run with node verify.js. No external dependencies.
const N=11,K=4,CAP=15;
const mod=x=>(x%7+7)%7,inv=[0,1,4,5,2,3,6],dp=(a,b)=>a.reduce((v,z,i)=>v+z*b[i],0),sum=a=>a.reduce((a,b)=>a+b,0);
// Fraction-free Schur updates. A null diagonal in a PSD matrix forces its entire working row to vanish.
function psd(G){
 const M=G.map(r=>r.map(y=>BigInt(y))); let prev=1n;
 for(let k=0;k<M.length;k++){
   const d=M[k][k]; if(d<0n)return false;
   if(d===0n){if(M[k].slice(k+1).some(x=>x!==0n))return false;continue}
   for(let i=k+1;i<M.length;i++)for(let j=i;j<M.length;j++){
     const u=d*M[i][j]-M[i][k]*M[j][k];if(u%prev!==0n)throw Error("nonintegral Schur update");
     M[i][j]=M[j][i]=u/prev;
   } prev=d;
 } return true;
}
for(const lam of [1,3]){
 const V=[];const mid=(a,b)=>mod(-dp(a,b)+sum(a)*sum(b)*inv[K-1]);
 for(let mask=0;mask<1<<K;mask++){
   const a=Array.from({length:K},(_,i)=>1+((mask>>i)&1));
   for(let z=0;z<7;z++)for(let w=0;w<7;w++)if(mod(mid(a,a)+z*z+lam*w*w)===0)V.push([a,z,w,sum(a)-K]);
 }
 const B=V.map(([a,z,w])=>V.map(([b,t,h])=>mod(mid(a,b)+z*t+lam*w*h)));
 const ix=Array.from({length:N},(_,i)=>i);let nodes=0,pre=0,left=0;
 function go(pool,sel,m){
   nodes++;
   const r=N-K-sel.length;
   if(m>CAP)return;
   if(r===0){
     pre++;
     const G=ix.map(i=>ix.map(j=>{
       if(i===j)return 35;
       const b=(i<K&&j<K)?1:i<K?V[sel[j-K]][0][i]:j<K?V[sel[i-K]][0][j]:B[sel[i-K]][sel[j-K]];
       if(b!==1&&b!==2)throw Error("incompatible physical scores");
       return b===1?-1:-10;
     }));
     if(psd(G))left++;return;
   }
   if(pool.length<r)return;
   const lo=pool.map(a=>a[1]).sort((a,b)=>a-b).slice(0,r);
   if(m+sum(lo)>CAP)return;
   for(let j=0;j<=pool.length-r;j++){
     const [u,c]=pool[j];if(m+c>CAP)continue;const next=[];
     for(let t=j+1;t<pool.length;t++){
       const [v,p]=pool[t],s=B[u][v];if(s===1||s===2)next.push([v,p+Number(s===2)]);
     }
     go(next,[...sel,u],m+c);
   }
 }
 go(V.map((v,i)=>[i,v[3]]),[],0);
 console.log('lambda, candidate types, recursion nodes, heavy-cap 11-tuples, PSD survivors:',lam,V.length,nodes,pre,left);
 if(V.length!==(lam===1?128:96)||nodes!==(lam===1?12995:439)||left!==0)throw Error("incomplete certificate");
}
console.log("PASS: at most ten actual paying Fano lines per native 123 on the rank-38 no-true-026 locus.");
