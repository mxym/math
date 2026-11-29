#!/usr/bin/env node
"use strict";
// Exact finite checks for the divided-square plane manuscript; no external data.
function ok(x, s) { if (!x) throw new Error(s); }
function pop(x) { let n=0; while (x) { x &= x-1; ++n; } return n; }
function par(x) { x ^= x>>>16; x ^= x>>>8; x ^= x>>>4; return 0x6996 >>> (x&15) & 1; }
const subsets = (n,d) => Array.from({length:1<<n},(_,i)=>i).filter(i=>pop(i)===d);
const bitset = s => [...s].reduce((p,c)=>p|(1<<(Number(c)-1)),0);
function rank(vals) {
  let basis=new Uint32Array(32), r=0;
  for (let w of vals) while (w) {
    const i=31-Math.clz32(w);
    if (!basis[i]) { basis[i]=w; ++r; break; }
    w ^= basis[i];
  }
  return r;
}
const E=subsets(6,2), T=subsets(6,3), E4=subsets(6,4), ixT=new Map(T.map((s,i)=>[s,i]));
const Wedge22 = E.map(a=>E.map(b=>((a&b)===0 ? (1<<E4.indexOf(a|b)) : 0)));
const Wedge21 = E.map(a=>Array.from({length:6},(_,i)=>((a&(1<<i))===0 ? (1<<ixT.get(a|(1<<i))) : 0)));
const form2 = (...ms) => ms.reduce((a,m)=>a^(1<<E.indexOf(bitset(m))),0);
function coeff2(A) {
  return E.flatMap((v,j)=>A>>j&1?[v]:[]);
}
function rank2(A) {
  const r=new Uint32Array(6);
  for (let a of coeff2(A)) {
    const i=31-Math.clz32((a&-a)>>>0), j=31-Math.clz32(a);
    r[i] ^= 1<<j; r[j] ^= 1<<i;
  }
  return rank(r);
}
function wedge22(A,B) {
  let z=0;
  for(let i=0;i<15;i++)if(A>>i&1)for(let j=0;j<15;j++)if(B>>j&1)z^=Wedge22[i][j];
  return z;
}
function rows(A) {
  return Array.from({length:6},(_,j)=>Wedge21.reduce((r,w,i)=>r^(A>>i&1?w[j]:0),0));
}
const Ap=[0,form2("12"),form2("12","34"),form2("12","34","56")];
const multiplicities=Array(7).fill(0), Btypes=Uint8Array.from({length:1<<15},(_,B)=>{
  const r=rank2(B);multiplicities[r]++;return r;
});
ok(String(multiplicities)==="1,0,651,0,18228,0,13888","alternating rank frequencies");
const all=Array(9).fill(0), permitted=Array(9).fill(0);
let bScan=0;
for(let i=0;i<Ap.length;i++)for(let B=0;B<1<<15;B++){
  const A=Ap[i]; if(wedge22(A,B)) continue;
  const rA=2*i, rB=Btypes[B], independent=A && B && (A!==B);
  const w=rank([...rows(A),...rows(B)]); ++bScan;
  all[w]+=multiplicities[rA];
  if(Math.max(rA,rB)<=4 && (!independent || (rA===2&&rB===2)))permitted[w]+=multiplicities[rA];
}
ok(String(all)==="1,0,0,0,1953,0,96348,58590,820260","all pairs");
ok(String(permitted)==="1,0,0,0,1953,0,54684,58590,0","minimal pairs");
const cPairs=[[0,0],[Ap[1],0],[Ap[2],0],[Ap[1],form2("13")],[Ap[2],form2("13")]];
const dualPairs=T.flatMap((s,i)=>i<ixT.get(63^s)?[[i,ixT.get(63^s)]]:[]);
function gamma6(c) {
  let v=0;
  for(let [i,j] of dualPairs)v^=(c>>i)&(c>>j)&1;
  return v;
}
function dualize20(c) {
  return T.reduce((v,s,i)=>v|((c>>i&1)<<ixT.get(63^s)),0);
}
let cOK=[];
for (const [A,B] of cPairs) {
  const ws=[...rows(A),...rows(B)].filter(Boolean).map(dualize20);
  const r=rank(ws);
  let ct=0;
  for(let c=0;c<1<<20;c++)if(gamma6(c)&&ws.every(w=>!par(w&c)))ct++;
  ok(ct===(1<<(19-r))-(1<<9),"conditional divided-square count");
  cOK.push(ct);
}
const num = (v)=>v.reduce((s,h,r)=>s+BigInt(h)*((1n<<BigInt(19-r))-512n),0n);
ok(num(all)===2273378304n && num(permitted)===693479424n,"fixed-plane totals");
const nplanes=10795n, pop3=1n<<56n, pnum=nplanes*num(permitted);
ok(nplanes*num(all)*(1n<<40n)===pop3*374467755n,"full probability");
ok(pnum*(1n<<45n)===pop3*3655327335n,"eligible probability");
let hi=pnum**7n, lo=pop3**7n;
for(let i=0n;i<7n;i++){hi*=256n-(1n<<i);lo*=86n-(1n<<i);}
ok((hi<<79n)<lo,"rational rarity bound");

const E8=subsets(8,2), T8=subsets(8,3), N8=[...E8,...T8];
function gamma8(C) {
  return E8.filter(s=>{
    const t=255^s;let p=0;
    for(let i of C) if((t&i)===i && i<(t^i) && C.includes(t^i))p^=1;
    return p;
  });
}
function j8(C) {
  let r=0;
  for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++)for(let k=j+1;k<C.length;k++)
    if((C[i]|C[j]|C[k])===255)r^=1;
  return r;
}
function val(mask,x) { let s=0; for(let m of mask)if((x&m)===m)s^=1;return s; }
function fwht(values) {
  let w=Int32Array.from(values);
  for(let d=1;d<w.length;d*=2)for(let s=0;s<w.length;s+=2*d)for(let j=s;j<s+d;j++){
    const x=w[j],y=w[j+d];w[j]=x+y;w[j+d]=x-y;
  }
  return w;
}
function checkTruth(truth,mask) {
  const w=fwht(truth.map(f=>1-2*f)), c=mask.filter(m=>pop(m)===3), g=gamma8(c);
  let j=j8(c);for(let q of g)j^=Number(mask.includes(q));
  ok(w.every(v=>(v&15)===8*j),"mod16 residue");
  if (j) return false;
  let P=Uint8Array.from(w,x=>x/16&1);
  for(let i=0;i<8;i++)for(let t=0;t<256;t++)if(t>>i&1)P[t]^=P[t^(1<<i)];
  ok(P.every((p,m)=>pop(m)>=3?!p:pop(m)===2?p===Number(g.includes(m)):true),"Walsh parity quadratic part");
  return true;
}
let seed=0x71137;
function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0;}
let parity=0;
for(let i=0;i<768;i++) {
  const mask=[0,...subsets(8,1),...N8].filter(()=>rand()&1);
  parity+=checkTruth(Array.from({length:256},(_,x)=>val(mask,x)),mask);
}
let planeTests=0;
for(const [A,B] of [...cPairs,[Ap[3],Ap[3]]])for(let it=0;it<24;it++) {
  const hs=[...rows(A),...rows(B)].filter(Boolean).map(dualize20);
  let z;
  do{z=rand()&((1<<20)-1);}while(!gamma6(z)||hs.some(s=>par(s&z)));
  const cubics=[...T.filter((_,i)=>z>>i&1),...coeff2(A).map(x=>x|64),...coeff2(B).map(x=>x|128)];
  ok(String(gamma8(cubics))==="192","canonical divided-square plane");
  const mask=[...cubics,...E8.filter(m=>m!==192&&(rand()&1)),...subsets(8,1).filter(()=>rand()&1)];
  const f=Array.from({length:256},(_,x)=>val(mask,x));
  ok(checkTruth(f,mask),"canonical plane affine");
  ok(!checkTruth(f.map((a,x)=>a^Number((x&192)===192)),[...mask,192]),"canonical plane non-affine");
  planeTests+=2;
}

function checkExample(f, H, cost) {
  const w=fwht(Array.from({length:256},(_,x)=>1-2*f(x))), hist={};
  for(let x of w)hist[Math.abs(x)]=(hist[Math.abs(x)]||0)+1;
  ok(w[0]===0 && String(Object.entries(hist))===String(Object.entries(H)),"example spectrum");
  const c=fwht(w.map(x=>x*x/256));
  let M=0;
  for(let a=1;a<256;a++){
    let s=0;for(let x=0;x<256;x++)s+=1-2*(f(x)^f(x^a));
    ok(s===c[a] && s%32===0,"exact autocorrelation");M+=s*s/256;
  }
  ok(M===cost,"example cost");
  return w;
}
function vars(x){return Array.from({length:8},(_,i)=>x>>i&1);}
checkExample(i=>{
  const [a,b,c,d,z,t,v,w]=vars(i);
  return a*b ^ z*(a*d^b*c) ^ t*(a*c^a*d^b*d) ^ v*z ^ w*t ^ c;
},{0:48,16:192,32:16},192);
const exampleW=checkExample(i=>{
  const [a,b,c,d,z,t,v,w]=vars(i);
  const q=a*b^c*d, p=(1^a)*(1^c), h=b*d^a*b, g=a*b^a*d^b*c;
  return h^z*p^t*(h^g)^v*(q^t*z)^w*t^v^z;
},{0:52,16:190,32:12,48:2},288);
const spikes=[...exampleW].flatMap((val,i)=>Math.abs(val)===48?[i]:[]),
      support=[...exampleW].flatMap((val,i)=>Math.abs(val)===32?[i]:[]);
ok(String(spikes)==="80,112"&&exampleW.every((w,i)=>Math.abs(w)===Math.abs(exampleW[i^32])),"spike direction");
const reduced=support.filter(i=>!(i&32)), off=reduced[0];
ok(reduced.length===6 && new Set(reduced.flatMap((v,i)=>reduced.slice(i+1).map(w=>v^w))).size===15
   && rank(reduced.map(v=>v^off))===4,"six-point difference set");
console.log("PASS pair wedge checks / ranks / C enumerations =",bScan,Btypes.length,cOK.join(","));
console.log("PASS exact probabilities and parity / canonical-plane / direct autocorrelation checks =",parity,planeTests,510);
