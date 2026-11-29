#!/usr/bin/env node
"use strict";
// Exact checks on synthetic grid slices. No external data or deployment inputs.
const rg=n=>Array.from({length:n},(_,i)=>i), mod=(a,b)=>(a%b+b)%b;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function ok(x,s){if(!x)throw new Error(s);}
function rat(a,b=1){const g=gcd(a,b);return b<0?[-a/g,-b/g]:[a/g,b/g];}
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const mul=(x,y)=>rat(x[0]*y[0],x[1]*y[1]);
const cmp=(x,y)=>Math.sign(x[0]*y[1]-x[1]*y[0]);
const neg=x=>[-x[0],x[1]], dprod=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0);
function nSigned(v, shift, u, g){return Math.floor((v-1-u)/g)-Math.floor((v-shift-1-u)/g);}
const bnds=L=>[-Math.floor(L/2),Math.ceil(L/2)];
function conv(a,L,p){
  const q=L*p,[lo,hi]=bnds(L);let c=rg(q).map(()=>0);c[0]=1;
  for(const b of a){const h=rg(q).map(()=>0);
    for(let i=0;i<q;i++)for(let j=lo;j<hi;j++)h[mod(i+b*j,q)]+=c[i];
    c=h;
  }
  return c;
}
function diff2(c,k,e){const q=c.length;return c[mod(k+e,q)]+c[mod(k-e,q)]-2*c[mod(k,q)];}
let resonance=0;
for(let n=2;n<=5;n++)for(let L=1;L<=23;L++){
  const a=[1,...rg(n-1).map(()=>2)], C=conv(a,L,2), d=C[0]-C[L], D=L**(n-1);
  ok(C[0]+C[L]===D,"two-bin mass");
  ok(L%2?d===(-1)**((L-1)/2)*D/L:d===0,"exact Smith resonance");
  const dp=diff2(C,0,1)-diff2(C,L,1);
  ok(dp===-4*d,"symmetric unit shift flips mode");
  ++resonance;
}
let odd=0;
for(let L=7;L<=41;L+=2){
  const c=conv([1,2,2],L,3), c4=conv([1,2,2],L+4,3);
  const k=(-1)**((L-1)/2);
  for(let s=0;s<3;s++)ok(diff2(c4,(L+4)*s,1)-diff2(c,L*s,1)===k*[-6,3,3][s],"odd-grid exact leading slope");
  ++odd;
}
// Fine alias congruences after a known unimodular change of coordinates.
let aliases=0;
for(let p=2;p<=7;p++)for(let L=1;L<=7;L++)for(let d1=1;d1<=5;d1++)for(let d2 of [0,d1,2*d1,3*d1]){
  const q=p*L,u=2,v=-3, U=new Set();
  // v(c)=V*c for the unimodular shear V=((1,u),(v,1+uv)).
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)if(mod(d1*a,q)===0&&mod(d2*b,q)===0)
    U.add(mod(a+u*b,p)+p*mod(v*a+(1+u*v)*b,p));
  const g1=gcd(p,q/gcd(q,d1)),g2=gcd(p,q/gcd(q,d2));
  for(let a=0;a<p;a++)for(let b=0;b<p;b++){
    const x=mod((1+u*v)*a-u*b,p), y=mod(-v*a+b,p);
    ok(U.has(a+p*b)===(mod(x,g1)===0&&mod(y,g2)===0),"Smith residue image");
    ++aliases;
  }
}

// A quotient slice with B=(I_r|A), r=1 or 2 and exactly two free coordinates.
// Integrate normalized facet lengths in its two-dimensional kernel lattice.
function rows(B,t){
  return [...B.map((r,j)=>[t[j],-r[B.length],-r[B.length+1]]),[0,1,0],[0,0,1]];
}
function facet(R,j,sign){
  const [c,a,b]=R[j],g=gcd(a,b);
  if(!g)return [[0,1],g];
  const h=rat(sign,2), rhs=add(h,[-c,1]);
  const z0=a?[mul(rhs,rat(1,a)),[0,1]]:[[0,1],mul(rhs,rat(1,b))];
  const w=[b/g,-a/g];
  let lo=null,hi=null;
  for(let i=0;i<R.length;i++)if(i!==j){
    const [c,f,h]=R[i], n=f*w[0]+h*w[1], t=add(add([c,1],mul([f,1],z0[0])),mul([h,1],z0[1]));
    if(!n){if(cmp(t,[-1,2])<0||cmp(t,[1,2])>0)return [[0,1],g]; continue;}
    let a=mul(add([-1,2],neg(t)),rat(1,n)), b=mul(add([1,2],neg(t)),rat(1,n));
    if(n<0)[a,b]=[b,a];
    if(!lo||cmp(a,lo)>0)lo=a;
    if(!hi||cmp(b,hi)<0)hi=b;
  }
  return [cmp(hi,lo)>0?add(hi,neg(lo)):[0,1],g];
}
function twoLayerDiff(B,t,L,E){
  const r=B.length, [lo,hi]=bnds(L), D=[0,...E], T=B.map((x,j)=>dprod(x,E));
  function ct(s){
    let n=0;
    for(let a=lo;a<hi;a++)for(let b=lo;b<hi;b++){
      let pass=true;
      for(let i=0;i<r;i++){
        const z=L*t[i]+s*T[i]-a*B[i][r]-b*B[i][r+1];if(z<lo||z>=hi){pass=false;break;}
      }
      n+=Number(pass);
    }
    return n;
  }
  return ct(1)+ct(-1)-2*ct(0);
}
function coefficient(B,t,L,E){
  const R=rows(B,t),[a,b]=bnds(L);let c=[0,1];
  for(let j=0;j<R.length;j++){
    const [Lw,g]=facet(R,j,-1),[Up]=facet(R,j,1);
    if(!g)continue;
    const y=L*R[j][0],u=E[j];
    const n=(v)=>nSigned(v,u,y,g)+nSigned(v,-u,y,g);
    c=add(c,add(mul([n(a),2],Lw),mul([-n(b),2],Up)));
  }
  return c;
}
let layers=0, primitive=0;
const fixtures=[
  {B:[[1,2,2]],period:4,E:[1,0,0],t:rg(7).map(x=>[x-3])},
  {B:[[1,2,3]],period:12,E:[1,-2,1],t:rg(9).map(x=>[x-4]),primitive:true},
  {B:[[1,0,2,4],[0,1,1,3]],period:24,E:[1,1,0,-1],t:rg(9).flatMap(x=>rg(7).map(y=>[x-4,y-3]))},
  {B:[[1,0,1,1],[0,1,1,2]],period:4,E:[2,1,-1,0],t:rg(7).flatMap(x=>rg(7).map(y=>[x-3,y-3])),primitive:true}
];
for(const f of fixtures)for(let L=31;L<=40;L++)for(const t of f.t){
  const c=coefficient(f.B,t,L,f.E), d0=twoLayerDiff(f.B,t,L,f.E), d1=twoLayerDiff(f.B,t,L+f.period,f.E);
  ok((d1-d0)*c[1]===2*c[0]*f.period,"rational facet layer slope");
  if(f.primitive){ok(c[0]===0,"primitive centered slope zero");++primitive;}
  ++layers;
}
console.log("PASS exact resonance / odd-grid slope / Smith residue checks =",resonance,odd,aliases);
console.log("PASS rational boundary layer slopes / primitive centered cancellations =",layers,primitive);

let reverse=0;
for(let p=3;p<=7;p++)for(let L=2;L<=21;L++){
  const c=conv([1,1],L,p);
  for(let s=0;s<p;s++)ok(diff2(c,L*s,1)===(L%2?(s===0?-2:(s===1||s===p-1?1:0)):0),"reverse wall discrepancy");
  ++reverse;
}
function grouped(B,t,L,E){
  const R=rows(B,t),[a,b]=bnds(L), G=new Map;
  for(let j=0;j<R.length;j++){
    const [r,x,y]=R[j]; let c=gcd(x,y);
    if(c===0){if(r!==0)return [0,1];continue;}
    if((x||y)<0)c=-c;
    const key=[x/c,y/c].join(",");
    const lo=rat(-Math.sign(c)-2*r,2*c), hi=rat(Math.sign(c)-2*r,2*c);
    const ends=e=>c>0?[Math.ceil((a-e-L*r)/c),Math.ceil((b-e-L*r)/c)]
       :[Math.floor((b-e-L*r)/c)+1,Math.floor((a-e-L*r)/c)+1];
    const [l0,u0]=ends(0),[lE,uE]=ends(E[j]);
    if(!G.has(key))G.set(key,{lo,hi,l0,u0,lE,uE,jl:j,ju:j,sl:-Math.sign(c),su:Math.sign(c)});
    else{
      const t=G.get(key);
      if(cmp(lo,t.lo)>0){t.lo=lo;t.jl=j;t.sl=-Math.sign(c);}
      if(cmp(hi,t.hi)<0){t.hi=hi;t.ju=j;t.su=Math.sign(c);}
      t.l0=Math.max(l0,t.l0);t.u0=Math.min(u0,t.u0);
      t.lE=Math.max(lE,t.lE);t.uE=Math.min(uE,t.uE);
    }
  }
  const groups=[...G.values()];
  if(groups.some(g=>cmp(g.lo,g.hi)>0))return [0,1];
  const on=groups.filter(g=>cmp(g.lo,g.hi)===0);
  if(on.length>1)return [0,1];
  if(on.length===1){
    const g=on[0], [vol]=facet(R,g.jl,g.sl);
    return mul(vol,[Math.max(g.uE-g.lE,0)-Math.max(g.u0-g.l0,0),1]);
  }
  return groups.reduce((o,g)=>add(o,add(mul(facet(R,g.jl,g.sl)[0],[g.l0-g.lE,1]),
                                      mul(facet(R,g.ju,g.su)[0],[g.uE-g.u0,1]))),[0,1]);
}
let collisions=0;
for(const f of [
  {B:[[1,1,0]],E:[1,0,0],t:rg(5).map(x=>[x-2])},
  {B:[[1,0,1,0],[0,1,0,1]],E:[1,1,0,0],t:rg(5).flatMap(x=>rg(5).map(y=>[x-2,y-2]))},
  {B:[[1,0,2,4],[0,1,1,3]],E:[1,0,0,-1],t:rg(7).flatMap(x=>rg(5).map(y=>[x-3,y-2]))}
])for(let L=29;L<=36;L++)for(const t of f.t){
  const c=add(grouped(f.B,t,L,f.E),grouped(f.B,t,L,f.E.map(x=>-x)));
  const D=twoLayerDiff(f.B,t,L+24,f.E)-twoLayerDiff(f.B,t,L,f.E);
  ok(D*c[1]===24*c[0],"coincident-group first slope");
  ++collisions;
}
console.log("PASS reverse wall grids / grouped collapsed and independent slices =",reverse,collisions);
