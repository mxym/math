#!/usr/bin/env node
"use strict";
function main() {
  const assert = v => { if (!v) throw Error("exact check failed"); };
  const range = n => Array.from({length:n},(_,i)=>i);
  const key = v => v.join(",");
  const dmod = (x,p) => (x % p + p) % p;
  const unit = (d,i) => range(d).map(j=>Number(i===j));
  const zero = (d) => range(d).map(()=>0);
  const pv = (p,d) => d===0?[[]]:pv(p,d-1).flatMap(v=>range(p).map(i=>[...v,i]));
  const plus = (p,v,w) => v.map((x,i)=>dmod(x+w[i],p));
  const dot = (p,v,w) => dmod(v.reduce((s,x,i)=>s+x*w[i],0),p);
  const dual = (p,L,a) => L.map(v=>dot(p,v,a));
  const primal = (p,L,s) => L[0].map((_,j)=>dmod(L.reduce((a,x,i)=>a+x[j]*s[i],0),p));
  const lin = (p,d,t) => {const v=zero(d);for(const [i,x] of t)v[i]=dmod(v[i]+x,p);return v;};
  const full = (p,d,w,den) => ({den:BigInt(den),s:pv(p,d).map(v=>[v,BigInt(w(v))])});
  const total = T => T.s.reduce((u,[,w])=>u+w,0n);
  const abs = x=>x<0n?-x:x;
  const mu = p => full(p,2,([x,y])=>2+(x===0?(y===0?p-1:-1):0),2*p*p);
  const nu = p => full(p,1,([x])=>1+(x===0?p:0),2*p);
  const uni = p => full(p,1,()=>1,p);

  function normal(H) { return H.slice(0,-1).map(x=>x-H[H.length-1]); }
  function hist(p,T,a) {
    const H=range(p).map(()=>0n);
    for(const [x,w] of T.s)H[dot(p,x,a)]+=w;
    return H;
  }
  function four(p,T,a) {return {num:normal(hist(p,T,a)),den:T.den};}
  const eq=(a,b)=>a.num.every((v,i)=>v*b.den===b.num[i]*a.den);
  const support=a=>a.num.some(x=>x!==0n);
  function mul(p,x,y) {
    return range(p).map(i=>range(p).reduce((u,j)=>u+x[j]*y[dmod(i-j,p)],0n));
  }
  function spectral(p,L,a,shift=null) {
    let den=1n, U=range(p).map(i=>BigInt(i===(shift?dot(p,a,shift):0)));
    for(const [M,T] of L){U=mul(p,U,hist(p,T,dual(p,M,a)));den*=T.den;}
    return {num:normal(U),den};
  }
  function combine(list) {
    const D=new Map();
    for(const [x,w] of list) if(w!==0n) {
      const k=key(x); D.set(k,[x,w+(D.get(k)?.[1]??0n)]);
    }
    return [...D.values()];
  }
  function direct(p,d,L,b=null) {
    let P={den:1n,s:[[b??zero(d),1n]]};
    for(const [M,T] of L) {
      const U=combine(T.s.map(([y,w])=>[primal(p,M,y),w]));
      P={den:P.den*T.den,s:combine(P.s.flatMap(([x,v])=>U.map(([y,w])=>[plus(p,x,y),v*w])))};
    }
    return P;
  }
  function equalP(P,Q){
    const w=new Map(Q.s.map(([y,w])=>[key(y),w]));
    return total(P)===P.den&&total(Q)===Q.den&&
      P.s.every(([y,v])=>v*Q.den===(w.get(key(y))??0n)*P.den);
  }
  const pairs=n=>range(n).flatMap(i=>range(n-i-1).map(j=>[i,i+j+1]));
  const color=(a,E)=>E.every(([i,j])=>a[i]!==a[j]);
  const nae=(a,E)=>E.every(([i,j,k])=>a[i]!==a[j]||a[j]!==a[k]);
  const gf=(p,n,E,lead)=>E.map(([i,j])=>lead?
    [unit(n+1,0),lin(p,n+1,[[i+1,1],[j+1,-1]])]:[lin(p,n,[[i,1],[j,-1]])]);
  const nf=(n,E)=>E.map(([i,j,k])=>[
    lin(2,n+1,[[0,1],[i+1,1],[j+1,1]]),lin(2,n+1,[[j+1,1],[k+1,1]])]);
  let tableChecks=0;
  for(const p of [2,3,5,7,11,13]){
    const T=mu(p);
    assert(total(T)===T.den && T.s.every(([,w])=>w>0n));
    assert(T.s.reduce((a,[,w])=>a+abs(w-2n),0n)===2n*BigInt(p-1));
    for(const [u,v] of pv(p,2)) {
      const den=BigInt(v?2*p:1), x=BigInt(v||!u?1:0);
      assert(eq(four(p,T,[u,v]),{num:[x,...range(p-2).map(()=>0n)],den})); tableChecks++;
    }
  }
  const graphCases=[[3,3,pairs(3)],[3,4,pairs(4)],[5,3,[[0,1],[0,2]]]];
  const fano=[...new Map(pairs(7).map(([i,j])=>{
    const f=[i,j,((i+1)^(j+1))-1].sort((x,y)=>x-y);return [key(f),f];})).values()];
  const naeCases=[[4,[[0,1,2],[1,2,3]]],[7,fano]];
  const hardCases=graphCases.map(([p,n,E])=>[p,n,gf(p,n,E,true),a=>color(a,E)])
    .concat(naeCases.map(([n,E])=>[2,n,nf(n,E),a=>nae(a,E)]));
  let hardCounts=[];
  for(const [p,n,R,ok] of hardCases){
    const L=R.map(M=>[M,mu(p)]), K=[...L,[[unit(n+1,0)],uni(p)]];
    const P=direct(p,n+1,L),Q=direct(p,n+1,K);
    let count=0;
    for(const a of pv(p,n+1)){
      const A=four(p,P,a),B=four(p,Q,a);
      assert(eq(A,spectral(p,L,a)));
      if(a[0]===0)assert(eq(A,B));
      else{
        const h=range(p).find(x=>dmod(x*a[0],p)===1);
        assert(!support(B)&&support(A)===ok(a.slice(1).map(x=>dmod(x*h,p))));
        if(support(A))count++;
      }
    }
    assert(equalP(P,Q)===(count===0));
    hardCounts.push(count);
  }
  assert(key(hardCounts)==="12,0,320,10,0");
  let digits=[];
  const colCases=graphCases.map(([p,n,E])=>[p,n,gf(p,n,E,false),E.length,a=>color(a,E)])
    .concat([[3,[[0,1,2]]],[4,[[0,1,2],[1,2,3]]],[3,[[0,0,1],[1,1,2]]],[3,[[0,0,0]]]].map(
      ([n,E])=>[2,n,E.flatMap(([i,j,k])=>[[i,j],[j,k],[k,i]].map(([u,v])=>[lin(2,n,[[u,1],[v,1]])])),
      2*E.length,a=>nae(a,E)]));
  for(const [p,n,R,M,ok] of colCases) {
    const r=n*Math.ceil(Math.log2(p))+1, B=2n**BigInt(2*r);
    const P=direct(p,n,R.flatMap(L=>range(r).map(()=>[L,nu(p)])));
    const expected=pv(p,n).filter(ok).length;
    const top=BigInt(p)**BigInt(n)*B**BigInt(M)*P.s.reduce((s,[,w])=>s+w*w,0n);
    const bottom=P.den*P.den;
    assert(top%bottom===0n && (top/bottom)%B===BigInt(expected));
    digits.push(expected);
  }
  assert(key(digits)==="6,0,80,6,10,2,0");

  function span(p,S,d) {
    let A=new Map([[key(zero(d)),zero(d)]]);
    for(const x of S) if(!A.has(key(x)))
      A=new Map([...A.values()].flatMap(y=>range(p).map(j=>{
        const v=plus(p,y,x.map(a=>dmod(j*a,p))); return [key(v),v];
      })));
    return A;
  }
  let seedState=9411, splitCases=0, periods=0;
  const rng=n=>{seedState=(Math.imul(1664525,seedState)+1013904223)>>>0;return (seedState>>>12)%n;};
  for(const p of [2,3]){
    const V=pv(p,3);
    const local=[mu(p),nu(p),uni(p),{den:mu(p).den,s:mu(p).s.map(([y,w])=>[[...y,0],w])}];
    for(let k=0;k<25;k++){
      const L=range(2).map(()=>range(3).map(()=>{
        const T=local[rng(local.length)], d=T.s[0][0].length;
        return [range(d).map(()=>V[rng(V.length)]),T];
      }));
      if(k===0)L[0].push([[unit(3,0),unit(3,1),unit(3,2)],local[3]]);
      const b=[V[rng(V.length)],V[rng(V.length)]];
      if(k%5===0){L[1]=[...L[0]].reverse();b[1]=b[0];}
      const records=L.map(F=>{
        let H=new Set(V.map(key)), records=[];
        for(const [M,T] of F){
          const W=new Map(V.map(a=>{const q=dual(p,M,a);return [key(q),q];}));
          const S=[...W.values()].filter(u=>support(four(p,T,u)));
          const ss=new Set(S.map(key));
          if(span(p,S,M.length).size===ss.size) {
            H=new Set(V.filter(a=>H.has(key(a))&&ss.has(key(dual(p,M,a)))).map(key));continue;
          }
          const K=[...W.values()].filter(y=>S.every(x=>ss.has(key(plus(p,x,y)))));
          if(K.length>1)periods++;
          const cosets=new Map([...W].map(([u,y])=>[u,K.map(x=>key(plus(p,x,y))).sort()[0]]));
          records.push([M,ss,cosets]);
        }
        return {H,records};
      });
      const F=new Map(), all=records.flatMap(r=>r.records);
      for(const a of V){
        const id=all.map(([M,,K])=>K.get(key(dual(p,M,a)))).join(";");
        if(!F.has(id))F.set(id,[]);
        F.get(id).push(a);
      }
      let same=true;
      for(const fiber of F.values()) {
        const masks=records.map(({H,records})=>(
          records.every(([M,S])=>S.has(key(dual(p,M,fiber[0]))))
        ? fiber.filter(x=>H.has(key(x))) : []));
        if(masks[0].map(key).join(";")!==masks[1].map(key).join(";"))same=false;
        else for(const a of masks[0])if(!eq(spectral(p,L[0],a,b[0]),spectral(p,L[1],a,b[1])))same=false;
      }
      assert(same===equalP(direct(p,3,L[0],b[0]),direct(p,3,L[1],b[1])));
      splitCases++;
    }
  }
  assert(periods>=2);
  let affineSets=0, affineTests=0;
  for(const p of [3,5,7,11]) for(let mask=0;mask<2**p;mask++) {
    const A=range(p).filter(x=>(mask>>x)&1), K=new Set(A);
    if(A.length<2||A.length===p)continue;
    const tests=[];
    for(let t=2;t<p;t++) {
      const pair=A.flatMap(x=>A.filter(y=>x!==y&&!K.has(dmod(x+t*(y-x),p))).map(y=>[x,y]))[0];
      assert(pair);
      tests.push(pair); affineTests++;
    }
    const ok=z=>tests.every(([x,y])=>K.has(dmod(x+z*(y-x),p)));
    assert(key(range(p).filter(ok))==="0,1");
    for(const x of [0,1])for(const y of [0,1])for(const z of [0,1]){
      assert((ok((x+y+z)%p)&&ok(dmod(x+y+z-1,p)))===(x+y+z===1));
    }
    affineSets++;
  }
  return {tableChecks,hardCounts,digits,splitCases,periods,affineSets,affineTests};
}
if (typeof process !== "undefined" && typeof console !== "undefined")
  console.log("PASS",JSON.stringify(main()));
