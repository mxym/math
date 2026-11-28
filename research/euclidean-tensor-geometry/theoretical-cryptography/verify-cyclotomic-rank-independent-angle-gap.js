#!/usr/bin/env node
"use strict";

const ck=(p,s)=>{if(!p)throw Error(s);};
const abs=x=>x<0n?-x:x;
const idx=n=>Array.from({length:n},(_,i)=>i);
function* choose(xs,k,prefix=[]){
  if(k===0){yield prefix;return;}
  for(let i=0;i+k<=xs.length;i++)yield* choose(xs.slice(i+1),k-1,[...prefix,xs[i]]);
}
function det(A){
  const n=A.length;
  if(!n)return 1n;
  if(n===1)return A[0][0];
  return A[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
}
function pivot(A){
  for(let s=Math.min(A.length,A[0].length);s>=0;s--)
    for(const I of choose(idx(A.length),s))for(const J of choose(idx(A[0].length),s)){
      const M=I.map(i=>J.map(j=>A[i][j])),d=det(M);
      if(d)return {I,J,M,d};
    }
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
function main(){
  const out={gapIntervals:0,rankCases:0,rowRelations:0,inconsistent:0,corrections:0,binaryGram:0};
  let seed=97165643;
  const rnd=n=>{seed=(1664525*seed+1013904223)>>>0;return (seed>>>8)%n;};
  for(let m=1;m<=16;m++)for(let trial=0;trial<80;trial++){
    const q=BigInt(4*m), ts=idx(m+2).map(i=>q**BigInt(m+1-i));
    const vals=Array.from({length:rnd(m+1)},()=>{const t=ts[rnd(ts.length)];return t+BigInt(rnd(3)-1);});
    const i=idx(m+1).find(j=>vals.every(t=>!(t>ts[j+1]&&t<=ts[j])));
    ck(i!==undefined&&vals.every(t=>t<=ts[i+1]||t>ts[i]),"half-open gap");
    ck(8n*ts[i]-4n*BigInt(m)*ts[i+1]===7n*ts[i],"small-vector lift loss exactly bounded");
    out.gapIntervals++;
  }
  for(let trial=0;trial<750;trial++){
    const n=1+rnd(5),m=1+rnd(5),r=rnd(Math.min(n,m)+1);
    const U=idx(n).map(()=>idx(r).map(()=>BigInt(rnd(7)-3))),
          V=idx(r).map(()=>idx(m).map(()=>BigInt(rnd(7)-3)));
    const A=U.map(row=>idx(m).map(j=>dot(row,V.map(x=>x[j]))));
    const {I,J,M,d}=pivot(A),s=I.length;
    const x=idx(m).map(()=>BigInt(rnd(19)-9));
    const xx=x.map(t=>t+BigInt(rnd(5)-2));
    const target=A.map(row=>dot(row,x));
    if(trial%3===1)target[rnd(n)]+=1n;
    const res=target.map((z,i)=>z-dot(A[i],xx));
    const rho=res.reduce((v,t)=>abs(t)>v?abs(t):v,0n);
    let inconsistent=false,H=1n;
    for(let i=0;i<n;i++)if(!I.includes(i)){
      const cof=I.map((_,l)=>det(M.map((row,j)=>j===l?J.map(k=>A[i][k]):row)));
      for(let k=0;k<m;k++)ck(d*A[i][k]===dot(cof,I.map(j=>A[j][k])),"full-row integer relation");
      const v=d*target[i]-dot(cof,I.map(j=>target[j]));
      ck(v===d*res[i]-dot(cof,I.map(j=>res[j])),"same relation on residual");
      for(const w of cof)if(abs(w)>H)H=abs(w);
      if(abs(d)>H)H=abs(d);
      if(v){inconsistent=true;ck(abs(v)>=1n&&abs(v)<=BigInt(s+1)*H*rho,"integral infeasibility certificate");}
      out.rowRelations++;
    }
    const augmented=A.map((row,i)=>[...row,target[i]]);
    ck((pivot(augmented).I.length>s)===inconsistent,"independent augmented-rank check");
    if(inconsistent)out.inconsistent++;
    else{
      const c=Array(m).fill(0n);
      for(let t=0;t<s;t++)c[J[t]]=det(M.map((row,i)=>row.map((v,j)=>j===t?res[I[i]]:v)));
      for(let i=0;i<n;i++)ck(dot(A[i],xx)*d+dot(A[i],c)===target[i]*d,"pivot correction exact");
      const entry=A.flat().reduce((z,x)=>abs(x)>z?abs(x):z,1n),Ht=BigInt(Math.max(s,1))**BigInt(Math.max(s,1))*entry**BigInt(Math.max(s,1));
      for(const u of c) ck(abs(u)<=BigInt(Math.max(s,1))*Ht*rho*abs(d),"cofactor correction bound");
      out.corrections++;
    }
    out.rankCases++;
  }
  for(let y=-8;y<=8;y++)for(let x=-8;x<=8;x++)if(x||y){
    const q=5*x*x+2*x*y+15*y*y;
    ck(q>=5&&(q!==5||(Math.abs(x)===1&&y===0)),"unique shortest pair");
    out.binaryGram++;
  }
  for(const b of [-1,1])for(let a=-4;a<=4;a++)
    ck((5*a+b===1)===(a===0&&b===1),"automorphism fixing e1");
  console.log("PASS rank-independent cyclotomic defect checks:",JSON.stringify(out));
  return out;
}
main();
