#!/usr/bin/env node
"use strict";

// Replays finite algebra used in the restriction argument; it does not certify a limit.
const ck=(p,s)=>{if(!p)throw Error(s);};
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
const eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
function* subspaces(n) {
  const m=1<<n, queue=[[0]], seen=new Set(["0"]);
  for(let p=0;p<queue.length;p++) {
    const h=queue[p];
    yield h;
    for(let x=1;x<m;x++) if(!h.includes(x)) {
      const k=uniq(h.concat(h.map(y=>x^y))), s=k.join(",");
      if(!seen.has(s)){seen.add(s);queue.push(k);}
    }
  }
}
const sw=(x,i)=>(((x>>i)^(x>>(i+1)))&1) ? x^(3<<i) : x;
function main() {
  const out={subspaces:0,subgroupSeparation:0,quotientPushLift:0,gapBoundary:0,blockSquares:0};
  for(let n=2;n<=5;n++) {
    const m=1<<n;
    for(const h of subspaces(n)) {
      out.subspaces++;
      const rep=Array.from({length:m},(_,x)=>Math.min(...h.map(y=>x^y)));
      for(let i=0;i<n-1;i++) {
        const j=uniq(h.map(x=>sw(x,i)));
        if(!eq(h,j)) {
          ck(2*h.filter(x=>j.includes(x)).length<=h.length,"distinct uniform subgroup TV >= 1/2");
          out.subgroupSeparation++;
          continue;
        }
        for(let salt=0;salt<7;salt++) {
          const rates=Array.from({length:m},(_,x)=>(x*x+salt*(x+4))%13);
          const qr=Array(m).fill(0), pr=Array(m).fill(0);
          for(let x=0;x<m;x++) {
            qr[rep[x]]+=rates[x];
            pr[rep[x]]+=rates[sw(x,i)];
          }
          for(let x=0;x<m;x++) {
            ck(pr[rep[x]]===qr[rep[sw(x,i)]],"push-forward is equivariant");
            const lhs=qr[rep[x]]+pr[rep[x]], rhs=qr[rep[x]]+qr[rep[sw(x,i)]];
            ck(lhs===rhs,"coset-uniform lifting commutes with generator symmetrization");
          }
          out.quotientPushLift++;
        }
      }
    }
  }
  const B=[1,2,4,8,16];
  for(let a=0;a<=17;a++)for(let b=0;b<=17;b++)for(let c=0;c<=17;c++) {
    const rates=[a,b,c], i=[0,1,2,3].find(i=>rates.every(r=>!(B[i]<r&&r<=B[i+1])));
    ck(i!==undefined&&rates.every(r=>r<=B[i]||r>B[i+1]),"strict fast / weak slow boundary");
    out.gapBoundary++;
  }
  const pop=x=>{let t=0;while(x){t++;x&=x-1;}return t;};
  for(let s=1;s<=6;s++)for(let wt=0;wt<=2*s;wt++){
    let freq=0,pair=0,sq=0,N=0;
    for(let x=0;x<(1<<(2*s));x++)if(pop(x)===wt){
      freq+=x&1;pair+=(x&3)===3 ? 1:0;
      const diff=pop(x & ((1<<s)-1))-pop(x>>s);sq+=diff*diff;N++;
    }
    ck(s>=1&&N>0&&sq===2*s*(freq-pair),"exact two-block moment on exchangeable shell");
    out.blockSquares++;
  }
  console.log("PASS compound-Poisson restriction checks:",JSON.stringify(out));
  return out;
}
main();
