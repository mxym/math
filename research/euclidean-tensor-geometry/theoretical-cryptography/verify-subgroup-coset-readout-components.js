#!/usr/bin/env node
"use strict";
// Exact finite checks; no dependencies and no finite experiment in the proof.
const a=(x,s)=>{if(!x)throw Error(s)};
const pc=x=>{let r=0;for(;x;x&=x-1)r++;return r};
const msk=n=>(1<<n)-1;
const ids=n=>Array.from({length:n},(_,i)=>i);
const seq=s=>ids(31).filter(i=>(s>>i)&1);
const subs=s=>{const z=[];for(let t=s;;t=(t-1)&s){z.push(t);if(!t)return z}};
let seed=12438651;
const rng=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n};
const table=(n,f)=>ids(n).map(x=>ids(n).map(y=>f(x,y)));
const add=(p,q)=>table(p*q,(x,y)=>(x+y)%p+p*((Math.floor(x/p)+Math.floor(y/p))%q));
const folds=[
  ["C2xC2",table(4,(x,y)=>x^y)],
  ["C2^3",table(8,(x,y)=>x^y)],
  ["C4xC2",add(4,2)],
  ["C3xC3",add(3,3)],
  ["D8",table(8,(x,y)=>((x%4+(x>=4?-1:1)*(y%4)+4)%4)+4*((x>=4)^(y>=4)))],
  ["S3",(()=>{
    const p=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
    return table(6,(x,y)=>p.findIndex(z=>z.every((v,k)=>v===p[x][p[y][k]])))
  })()],
  ["C9",table(9,(x,y)=>(x+y)%9)]
];
function subgroup(T){
  const n=T.length, all=msk(n);
  const bs=ids(all+1).filter(s=>(s&1)&&seq(s).every(i=>seq(s).every(j=>s&(1<<T[i][j]))));
  const cos=new Map(bs.map(b=>[b,ids(n).map(i=>Math.min(...seq(b).map(j=>T[i][j])))]));
  return {n,all,bs,cos};
}
function rankCounts(xs,base){
  return ids(1<<xs.length).map(s=>pc(seq(s).reduce((u,i)=>u&xs[i],base)));
}
function graphWeights(W,n) {
  const full=msk(n), root=ids(n);
  function find(i){while(root[i]!==i)i=root[i];return i}
  for(let i=0;i<n;i++)for(let j=0;j<i;j++){
    const u=1<<i,v=1<<j;
    for(const s of subs(full^u^v)){
      const l=W[s|u|v]*W[s],r=W[s|u]*W[s|v];
      a(l>=r,"MTP2");
      if(l>r)root[find(i)]=find(j);
    }
  }
  return root.map((_,i)=>find(i));
}
const masksFromRoots=roots=>[...new Set(roots)].map(r=>roots.reduce((b,x,j)=>b|(x===r?(1<<j):0),0)).sort((x,y)=>x-y);
function incremental(W,n){
  let cs=[];
  for(let i=0;i<n;i++){
    const prefix=msk(i+1);
    let c=1<<i;
    const old=cs;cs=[];
    for(const b of old)
      if(W[b]*W[prefix^b]===W[0]*W[prefix])cs.push(b);
      else c|=b;
    cs.push(c);
  }
  return cs.sort((x,y)=>x-y);
}
function coefPair(S,E,A,B,g){
  const m=E.length, L=1<<m, W=rankCounts([...E,A,B],g.all), p=ids(m).map(i=>3**i);
  const code=ids(L).map(s=>seq(s).reduce((w,i)=>w+p[i],0)), C=Array(3**m).fill(0);
  for(let x=0;x<L;x++)for(let y=0;y<L;y++)
    C[code[x]+code[y]]+=W[x|L|(2*L)]*W[y]-W[x|L]*W[y|(2*L)];
  let lead=Infinity, square=Infinity;
  for(let i=0;i<C.length;i++){
    let s=i,t=g.all,d=[], cost=0, T=0;
    for(let j=0;j<m;j++,s=Math.floor(s/3)){
      const z=s%3;
      if(z===2){t&=E[j];T++}
      if(z===1)d.push(E[j]);
      cost+=z*(j+1);
    }
    const xs=[...d,A,B], R=rankCounts(xs,t);
    // The support criterion is tested with all possible separating index cuts,
    // not with the covariance or with the incremental algorithm.
    const b=1<<d.length,c=2*b, all=msk(xs.length);
    const connected=!subs(all).some(u=>(u&b)&&!(u&c)&&R[u]*R[all^u]===R[0]*R[all]);
    a(C[i]>=0&&(C[i]>0)===connected,"pair coefficient support");
    if(connected){lead=Math.min(lead,cost);if(!T)square=Math.min(square,cost)}
    ++S.coef;
  }
  a(lead===square,"minimum power is squarefree");
}
function splitLaw(g,X,E,M,B,equal=false){
  const C=msk(M.length)^B, U=new Map(),V=new Map(),J=new Map();
  let N=0;
  const residue=(x,B)=>seq(B).reduce((u,j)=>g.n*u+g.cos.get(M[j])[x],0);
  for(const x of X){
    let w=1;for(let i=0;i<E.length;i++)if(E[i]&(1<<x))w*=equal?2:2+i%3;
    const l=residue(x,B), r=residue(x,C), k=l*g.n**pc(C)+r;
    U.set(l,(U.get(l)||0)+w);V.set(r,(V.get(r)||0)+w);
    J.set(k,(J.get(k)||0)+w);N+=w;
  }
  for(const [l,u] of U)for(const [r,v] of V)
    if((J.get(l*g.n**pc(C)+r)||0)*N!==u*v)return false;
  return true;
}
function partitionTrial(S,g,E,M,C){
  const H=C.reduce((b,e)=>b&e,g.all), W=rankCounts([...E,...M],H);
  const n=E.length+M.length, cs=incremental(W,n), R=masksFromRoots(graphWeights(W,n));
  a(cs.join(",")===R.join(","),"incremental vs conditional odds graph");
  const m=M.length, mfull=msk(m), fib=new Map();
  for(let x=0;x<g.n;x++){
    const k=C.reduce((u,c)=>g.n*u+g.cos.get(c)[x],0);
    const prev=fib.get(k)||[];prev.push(x);fib.set(k,prev);
  }
  const K=seq(H);
  for(let b=1;b<mfull;b+=2){
    const pred=cs.every(u=>!((u>>E.length)&b)||!((u>>E.length)&(mfull^b)));
    const neutral=splitLaw(g,K,E,M,b), all=[...fib.values()].every(X=>splitLaw(g,X,E,M,b));
    a(neutral===pred&&all===pred,"direct full coset law conditional split");
    ++S.cuts;
  }
  ++S.components;
}
function generic(S,n){
  const lim=1<<n, all=lim-1, W=[],f=[],g=[], obs=()=>ids(1+rng(6)).map(()=>[rng(lim),1+rng(3)]);
  const f0=obs(),g0=obs(),inter=ids(2+rng(9)).map(()=>[rng(lim),1+rng(3)]), single=ids(n).map(()=>rng(5)-2);
  for(let s=0;s<lim;s++){
    const power=2*n+seq(s).reduce((r,j)=>r+single[j],0)+inter.reduce((r,[i,w])=>r+((s&i)===i?w:0),0);
    W[s]=1n<<BigInt(power);
    f[s]=f0.reduce((r,[i,w])=>r+((s&i)===i?w:0),0);
    g[s]=g0.reduce((r,[i,w])=>r+((s&i)===i?w:0),0);
  }
  const values=Array(3**n).fill(0n), radix=ids(n).map(i=>3**i);
  const code=ids(lim).map(s=>seq(s).reduce((u,i)=>u+radix[i],0));
  for(let x=0;x<lim;x++)for(let y=0;y<lim;y++)
    values[code[x]+code[y]]+=W[x]*W[y]*BigInt(f[x]*(g[x]-g[y]));
  for(const T of subs(all))for(const D of subs(all^T)){
    const I=seq(D), lift=ids(1<<I.length).map(v=>seq(v).reduce((b,j)=>b|(1<<I[j]),T));
    const roots=graphWeights(lift.map(v=>W[v]),I.length);
    const essential=h=>ids(I.length).filter(j=>lift.some(u=>!(u&(1<<I[j]))&&h[u]!==h[u|(1<<I[j])]));
    const ok=essential(f).some(i=>essential(g).some(j=>roots[i]===roots[j]));
    const value=values[2*code[T]+code[D]];
    a(value>=0n&&(value>0n)===ok,"arbitrary log-supermodular polynomial support");
    ++S.generic;
  }
}
function main(){
  const out=[];
  for(const [name,T] of folds) {
    const g=subgroup(T), bs=g.bs, b=()=>bs[rng(bs.length)];
    const S={name,subgroups:bs.length,cuts:0,coef:0,components:0};
    for(const A of bs)for(const B of bs){
      coefPair(S,[],A,B,g);
      for(const e of bs)coefPair(S,[e],A,B,g);
      for(let r=0;r<18;r++)coefPair(S,ids(2+r%2).map(b),A,B,g);
    }
    for(let r=0;r<1300;r++)partitionTrial(S,g,ids(rng(5)).map(b),ids(2+rng(3)).map(b),ids(rng(3)).map(b));
    if(name==="C2^3"){
      const E=[0b10011001,0b01101001], M=[0b01010101,0b00110011],Z=0b00001111;
      a(!splitLaw(g,seq(Z),E,M,1,true)&&splitLaw(g,seq(g.all^Z),E,M,1,true),"frustrated nonneutral clamp");
      partitionTrial(S,g,E,M,[Z]);
    }
    out.push(S);
  }
  const S={generic:0};
  for(let r=0;r<420;r++)generic(S,1+r%5);
  console.log("PASS subgroup coset readout components and strict coefficient support:",JSON.stringify({out,...S}));
  return {out,...S};
}
main();
