#!/usr/bin/env node
"use strict";
const ck=(x,s)=>{if(!x)throw Error(s);};
const ran=n=>Array.from({length:n},(_,i)=>i);
const add=(a,b)=>a+b;
function par(x){let t=0;for(;x;x&=x-1)t^=1;return t;}
const dot=(a,b)=>par(a&b);
let state=0x69685af2;
function rng(n){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)%n;}
const uniq=a=>[...new Set(a)];
const word=(x,a)=>a.reduce((r,y)=>r+dot(x,y),0);
function minword(n,C){return Math.min(...ran(1<<n).slice(1).map(x=>word(x,C)));}
function gadget(n,C){
  const len=C.length;let b=1;while((1<<(b-1))<=len)b++;
  const Q=1<<b,st={},S=ran(Q).slice(1).map(z=>z<<n);
  for(const a of C){const j=st[a]||0;st[a]=j+1;S.push(a|(j<<n));}
  ck(S.every(a=>a>0)&&uniq(S).length===S.length,"distinct mark gadget");
  for(let l=1;l<(1<<(n+b));l++){
    const wt=word(l,S);
    if(l>>n)ck(wt>=Q/2&&wt>len,"nonzero dummy excluded");
    else ck(wt===word(l,C),"true codeword retained");
  }
  ck(minword(n+b,S)===minword(n,C),"same minimum exact");
  return (1<<(n+b))-1;
}
function exactReduction(){
  let runs=0,words=0,graphs=0;
  for(let n=1;n<=5;n++)for(let j=0;j<90;j++){
    const B=ran(n).map(i=>1<<i),C=[...B,...ran(rng(8)).map(()=>1+rng((1<<n)-1))];
    words+=gadget(n,C);runs++;
  }
  for(let n=3;n<=7;n++)for(let j=0;j<70;j++){
    const es=[],marks=[],vertex=i=>i?1<<(i-1):0;
    for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(b===a+1||rng(2)){
      es.push([a,b]);marks.push(vertex(a)^vertex(b));
    }
    for(let x=1;x<(1<<(n-1));x++){
      const sides=[0,...ran(n-1).map(i=>x>>i&1)];
      ck(word(x,marks)===es.filter(([a,b])=>sides[a]!==sides[b]).length,"graphic cut");
    }
    const w=minword(n-1,marks);
    ck(w>=1&&w<=n-1,"connected graph cut bound");
    const best=ran(1<<(n-1)).slice(1).flatMap(l=>ran(1<<(n-1)).filter(v=>dot(l,v)).map(v=>word(l,marks)-Number(marks.includes(v))));
    ck(Math.min(...best)===w-1,"thin split chosen from crossing mark");
    graphs++;
  }
  return {runs,words,graphs};
}
function entropy(delta){
  return delta.reduce((s,x)=>s+(1+x)*Math.log1p(x)-x,0)/delta.length;
}
const mean=a=>a.reduce(add,0)/a.length;
function numerical(n,S,t){
  const M=S.length,Q=1<<n,ids=ran(Q),F=ids.map(x=>M-2*word(x,S)),u=Math.atanh(t);
  const density=F.map(x=>Math.exp(u*x)),Z=mean(density),p=density.map(w=>w/Z),d0=entropy(p.map(x=>x-1));
  const pol=F.map(x=>41n**BigInt((M+x)/2)*39n**BigInt((M-x)/2));
  let count=0,exact=0,maxI=0,maxH=0;
  for(let l=1;l<Q;l++)for(let v=1;v<Q;v++)if(dot(l,v)){
    const X=ids.filter(x=>!dot(v,x)),U=X.map(x=>p[x]),V=X.map(x=>p[x^l]);
    const dA=entropy([mean(U)-1,mean(V)-1]),dB=entropy(U.map((w,i)=>(w+V[i])/2-1));
    const I=d0-dA-dB;
    const A=U.map((w,i)=>(Math.sqrt(w)+Math.sqrt(V[i]))/2);
    const B=U.map((w,i)=>(w-V[i])/(2*(Math.sqrt(w)+Math.sqrt(V[i]))));
    const aa=mean(A.map(x=>x*x)),aB=mean(B.map((x,i)=>x*A[i]));
    const det=aa*mean(B.map((x,i)=>(x-aB/aa*A[i])**2));
    ck(det>=0&&det<0.25,"Gram determinant");
    const s1sq=(1+Math.sqrt(1-4*det))/2,small=det/s1sq,h2=small/(1+Math.sqrt(1-small));
    const c=word(l,S)-Number(S.includes(v));
    ck(X.every(x=>pol[x]*pol[l]===pol[0]*pol[x^l])===(c===0),"exact product, rational 1/40 factors");
    exact++;
    maxI=Math.max(maxI,Math.abs(2*I/t**2-c));maxH=Math.max(maxH,Math.abs(8*h2/t**2-c));
    ck(Math.abs(2*I/t**2-c)<=256*t*M**2+1e-6,"entropy expansion");
    ck(Math.abs(8*h2/t**2-c)<=256*t*M**2+1e-6,"best Hellinger expansion");
    count++;
  }
  return {count,exact,maxI,maxH};
}
function directConvolution(){
  let checks=0;
  for(const n of [2,3])for(let K=0;K<50;K++){
    const Q=1<<n,ids=ran(Q),S=ids.slice(1).filter(()=>rng(2));if(S.length<2)continue;
    const gd=1n<<BigInt(n+20),one=BigInt(Q/2)*gd;
    let arr=ids.map(x=>x?0n:1n);
    for(const a of S){
      const factor=ids.map(x=>(dot(a,x)?0n:gd-1n)+(x?0n:BigInt(Q/2)));
      ck(factor.reduce(add,0n)===one,"factor mass");
      arr=ids.map(z=>ids.reduce((r,x)=>r+arr[x]*factor[z^x],0n));
    }
    const den=one**BigInt(S.length);
    for(const x of ids){
      const a=ids.reduce((s,i)=>s+(dot(i,x)?-arr[i]:arr[i]),0n);
      ck(a*(x?gd**BigInt(S.length-Number(S.includes(x))):1n)===den,"exact convolution spectral gap");
      checks++;
    }
  }
  return checks;
}
function main(){
  const out={...exactReduction(),entropySplits:0,exactProducts:0,maxI:0,maxH:0,convolutionCharacters:directConvolution()};
  for(let n=2;n<=5;n++)for(let j=0;j<45;j++){
    const Q=1<<n,marks=ran(Q).slice(1).filter(()=>rng(4)<2);
    if(!marks.length)marks.push(1);
    const t=j%2?1/(4096*(marks.length+1)**2):1/(64*marks.length);
    const s=numerical(n,marks,t);
    out.entropySplits+=s.count;out.exactProducts+=s.exact;out.maxI=Math.max(out.maxI,s.maxI);out.maxH=Math.max(out.maxH,s.maxH);
  }
  console.log("PASS supplied-law exact and approximate split:",JSON.stringify(out));return out;
}
main();
