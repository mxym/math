#!/usr/bin/env node
"use strict";
function main() {
  const ok=x=>{if(!x)throw Error("exact check failed");};
  const range=n=>Array.from({length:n},(_,i)=>i);
  const degree=x=>31-Math.clz32(x);
  function rem(a,b){const d=degree(b);while(a&&degree(a)>=d)a^=b<<(degree(a)-d);return a;}
  function gp(a,b){while(b)[a,b]=[b,rem(a,b)];return a;}
  function field(n) {
    const S=1<<n;
    function mul(P,x,y) {
      let a=0;
      while(y){if(y&1)a^=x;y>>>=1;x<<=1;if(x&S)x^=P;}
      return a;
    }
    function irred(P) {
      let x=2;
      for(let k=1;k<=n;k++){
        x=mul(P,x,x);
        if(2*k<=n&&gp(P,x^2)!==1)return false;
      }
      return x===2;
    }
    let P=S|1;
    while(P<2*S&&!irred(P))P+=2;
    ok(P<2*S);
    const mulF=(x,y)=>mul(P,x,y);
    function pow(x,e){
      let a=1;
      while(e){if(e%2)a=mulF(a,x);e=Math.floor(e/2);x=mulF(x,x);}
      return a;
    }
    return {S,P,mul:mulF,pow};
  }
  function subspaceBasis(S){
    const p=Array(32).fill(0),B=[];
    for(let x of S){
      for(let j=31;j>=0&&x;j--)if(x>>j&1){
        if(p[j])x^=p[j];
        else { p[j]=x; B.push(x);break; }
      }
    }
    return B;
  }
  const values=B=>range(1<<B.length).map(x=>B.reduce((s,a,j)=>s^((x>>j&1)?a:0),0));
  function enumReduced(n,r,consume){
    const pivots=[];
    function next(j,p){
      if(j===r){
        const free=[];
        for(let i=0;i<r;i++)for(let c=pivots[i]+1;c<n;c++){
          if(!pivots.includes(c))free.push([i,c]);
        }
        for(let mask=0;mask<1<<free.length;mask++){
          const B=pivots.map(i=>1<<i);
          for(let k=0;k<free.length;k++)if(mask>>k&1){
            const [i,c]=free[k];B[i]|=1<<c;
          }
          consume(B);
        }
        return;
      }
      for(let c=p;c<n-r+j+1;c++){pivots.push(c);next(j+1,c+1);pivots.pop();}
    }
    next(0,0);
  }
  function lifts(A,pi,B,r,n) {
    const H=values(B);
    const P=Array(r*r).fill(0n),Q=Array(r*r).fill(0);
    let rank=0;
    for(let x=1;x<A.length;x++){
      const y=H.indexOf(pi[A[x]]);ok(y>0);
      let row=0n,rhs=1-(n%2);
      for(let i=0;i<r;i++)if(x>>i&1)for(let j=0;j<r;j++)if(y>>j&1){
        row|=1n<<BigInt(i*r+j);
      }
      for(let j=r*r-1;j>=0&&row;j--)if(row&(1n<<BigInt(j))){
        if(P[j]){ row^=P[j];rhs^=Q[j]; }
        else{ P[j]=row;Q[j]=rhs;rank++;break; }
      }
      if(!row&&rhs)return 0n;
    }
    return 1n<<BigInt(r*r-rank);
  }
  let subspaces=0, compatible=0;
  const table={};
  for(let n=2;n<=8;n++){
    const {S,mul,pow}=field(n),N=S-1;
    const pi=range(S).map(x=>x===0?0:pow(x,N-3));
    table[n]=[];
    for(let r=0;r<=n;r++){
      let lift=0n;
      enumReduced(n,r,B=>{
        subspaces++;
        const A=values(B), Y=A.map(x=>pi[x]), H=subspaceBasis(Y);
        const found=new Set(Y).size===A.length&&H.length===r;
        let expected=r<=1;
        if(r>=2){
          const inv=pow(B[0],S-2);
          if(r===2){
            expected=n%3===0&&B.every(u=>{const t=mul(u,inv);return pow(t,8)===t;});
          } else {
            expected=r%2===1&&n%r===0&&B.every(u=>{
              const t=mul(u,inv);return pow(t,1<<r)===t;
            });
          }
        }
        ok(found===expected);
        if(found){compatible++;lift+=lifts(A,pi,H,r,n);}
      });
      let expectLifts=0n;
      if(r===0)expectLifts=1n;
      if(r===1)expectLifts=BigInt(N);
      if(r===2&&n%3===0)expectLifts=2n*BigInt(N);
      if(r>=3&&n%2===1&&r%2===1&&n%r===0)expectLifts=BigInt((1<<r)*N/((1<<r)-1));
      ok(lift===expectLifts);table[n].push(Number(lift));
    }
  }

  // Exhaust arbitrary sparse reciprocal coefficient vectors over F4.
  // This does not assume the coefficients came from an actual subspace.
  const {mul:X,pow:pow4}=field(2);
  function pprod(A,B){
    const P=new Map();
    for(const [i,a] of A)for(const [j,b] of B) {
      const t=(P.get(i+j)??0)^X(a,b);
      if(t)P.set(i+j,t);else P.delete(i+j);
    }
    return P;
  }
  const cube=A=>pprod(pprod(A,A),A);
  let coeffs=0;
  for(let r=2;r<=7;r++)for(let u=0;u<4**(r-1);u++){
    const c=range(r+1).map(j=>j===r?1:j===0?0:(u>>(2*(j-1)))&3);
    const A=new Map([[0,1]]),B=new Map();
    for(let j=1;j<=r;j++)if(c[j]){
      const even=j%2===0;
      (even?A:B).set(((1<<j)-(even?1:2))/3,c[j]);
    }
    const norm=cube(A);
    for(const [j,b] of cube(B)){
      const t=(norm.get(j+1)??0)^b;
      if(t)norm.set(j+1,t);else norm.delete(j+1);
    }
    const degrees=[...norm.keys()].filter(j=>j%2!==0);
    const actual=degrees.length===1&&degrees[0]===(1<<r)-1;
    const expected=r%2===1?c.slice(1,r).every(x=>!x)
                         :r===2&&pow4(c[1],3)===c[2];
    ok(actual===expected);coeffs++;
  }

  let orbitTests=0;
  for(let r=3;r<=61;r+=2){
    const m=(1n<<BigInt(r))-1n,O=[];
    for(let j=0;j<r;j++){
      const e=((1n<<BigInt(j))+m-3n)%m;
      let o=e,S=new Set();
      while(!S.has(o)){S.add(o);o=2n*o%m;}
      ok(S.size===r&&o===e&&!S.has(0n));
      for(let i=0;i<O.length;i++)ok(O[i].has(e)===(i===0&&j===1));
      O.push(S);orbitTests++;
    }
  }
  return {subspaces,compatible,table,coeffs,orbitTests};
}
if(typeof process!=="undefined"&&typeof console!=="undefined")
  console.log("PASS",JSON.stringify(main()));
