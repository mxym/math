#!/usr/bin/env node
"use strict";
// Finite synthetic fixtures for the affine-direction identities.
function ok(v,s){if(!v)throw new Error(s);}
function pop(x){let p=0;while(x){x&=x-1;++p;}return p;}
function pt(x){return pop(x)&1;}
const bit = s => [...s].reduce((p,i)=>p|(1<<(Number(i)-1)),0);
const range=n=>Array.from({length:n},(_,i)=>i);
const fd=(p,a,b,x)=>p[x]^p[x^a]^p[x^b]^p[x^a^b];
function* planes(m){
  for(let a=1;a<1<<m;a++)for(let b=a+1;b<1<<m;b++)if((a^b)>b)
    yield [a,b,range(1<<m).filter(x=>x<(x^a)&&x<(x^b)&&x<(x^a^b))];
}
function perm(p){return new Set(p).size===p.length;}
function apn(p){
  for(let a=1;a<p.length;a++){
    const s=new Set;
    for(let x=0;x<p.length;x++)if(x<(x^a)){const y=p[x]^p[x^a];if(s.has(y))return false;s.add(y);}
  }
  return true;
}
function lift(p,h){
  return range(2*p.length).map(i=>{const x=i%p.length,t=Number(i>=p.length),s=t^h[x];return p[x]^(s?x^p.length:0);});
}
function crit(p,a,b,x){return [0,a,b,a^b].includes(fd(p,a,b,x));}
function bruteTest(p,h,m){
  for(const [a,b,rs] of planes(m))for(const x of rs)if(crit(p,a,b,x)&&!fd(h,a,b,x))return false;
  return true;
}
function mobius(v,m){
  const r=v.slice();
  for(let i=0;i<m;i++)for(let x=0;x<1<<m;x++)if(x>>i&1)r[x]^=r[x^(1<<i)];
  return r;
}
function decompDegree(v,m){
  const f=mobius(v,m);
  return Math.max(...f.map((a,x)=>a?pop(x):0));
}
function fieldMul(a,b,n,mod){
  let r=0;
  while(b){if(b&1)r^=a;b>>>=1;a<<=1;if(a>>n)a^=mod;}
  return r;
}
function linearCount(rows, n){
  const piv=new Uint32Array(n);let r=0;
  for(let a of rows){let c=a&((1<<n)-1), b=a>>n;
    while(c){
      let i=31-Math.clz32(c);
      if(!piv[i]){piv[i]=c|(b<<n);++r;c=0;b=0;break;}
      c^=piv[i]&((1<<n)-1);b^=piv[i]>>n;
    }
    if(b)return [false,r];
  }
  return [true,r];
}
let planeSystems=0, criticalChecks=0;
function checkBranches(p,h,m){
  const g=p.map((v,x)=>v^(h[x]?x:0));ok(decompDegree(g,m)<=3,"branch cubic representative");
  const q=range(1<<m).filter(i=>pop(i)===2), rows=[], covered=new Set();
  let parallelConflict=false;
  for(const [a,b,rs] of planes(m)){
    let cs=[0,0]; ++planeSystems;
    for(let x of rs){
      const e=fd(h,a,b,x), ans=crit(g,a,b,x) && e===0;
      const gl=fd(g,a,b,x)^(e?x:0);
      const b0=ans, b1=(e===1 && [0,a,b,a^b].includes(gl));
      ok((b0||b1)===crit(p,a,b,x),"two branches");
      cs[0]+=Number(b0);cs[1]+=Number(b1);++criticalChecks;
    }
    if(cs[0]+cs[1]){
      covered.add(a);covered.add(b);covered.add(a^b);
      if(cs[0]&&cs[1])parallelConflict=true;
      else{
        const z=q.reduce((acc,mask,i)=>acc|(fd(range(1<<m).map(x=>Number((x&mask)===mask)),a,b,0)<<i),0);
        rows.push(z|((cs[0]>0?1:0)<<q.length));
      }
    }
  }
  ok(covered.size===p.length-1,"every direction covered");
  if(parallelConflict)return 0;
  const [can,r]=linearCount(rows,q.length);
  return can?2**(q.length-r+m+1):0;
}
function* perms(a,i=0){
  if(i===a.length){yield a.slice();return;}
  for(let j=i;j<a.length;j++){
    [a[i],a[j]]=[a[j],a[i]];
    yield* perms(a,i+1);
    [a[i],a[j]]=[a[j],a[i]];
  }
}
let complete=0, parityChecks=0, positive=0;
for(const m of [2,3]){
  let supplied=0;
  for(const p of perms(range(1<<m))){
    if(!perm(p.map((v,x)=>v^x)))continue;
    if(m===3 && supplied===24)break;
    ++supplied;++complete;
    for(let j=0;j<1<<p.length;j++){
      const h=range(p.length).map(s=>j>>s&1), f=lift(p,h), ans=bruteTest(p,h,m);
      ok(perm(f)&&ans===apn(f),"critical parity iff");++parityChecks;positive+=Number(ans);
    }
  }
}
ok(positive>0,"positive synthetic lifts");

const C=range(32).map(x=>fieldMul(fieldMul(x,x,5,37),x,5,37));
ok(perm(C)&&apn(C),"five-dimensional mathematical fixture");
const image=C[0]^C[16], cols=range(4).map(j=>C[1<<j]^C[16^(1<<j)]^image);
const transform=range(32).map(x=>cols.reduce((r,v,j)=>x>>j&1?r^v:r,x&16?image:0));
ok(perm(transform),"normalization basis");
const norm=C.map(x=>transform.indexOf(x));
const p0=range(16).map(x=>norm[x&15]&16?norm[x^16]:norm[x]);
const h0=range(16).map(x=>norm[x]>>4&1);
ok(String(lift(p0,h0))===String(norm)&&perm(p0)&&perm(p0.map((v,x)=>v^x)),"normalization reproduction");
ok(decompDegree(p0,4)<=3,"fixed degree in the five-dimensional fixture");
const nb=checkBranches(p0,range(16).fill(0),4), q1=range(16).filter(i=>pop(i)<=2);
let actual=0;
for(let b=0;b<1<<q1.length;b++){
  const h=range(16).map(x=>pt(q1.reduce((s,a,i)=>(x&a)===a?s^(b>>i&1):s,0)));
  if(bruteTest(p0,h,4))actual++;
}
ok(actual===nb&&actual>0,"exact completion count");

const q3=range(32).map(x=>Number((x&7)===7));
const p1=range(32).map(x=>fieldMul(x&7,2,3,11)^((fieldMul(x>>3,2,2,7)^(q3[x]?(x>>3):0))<<3));
ok(perm(p1)&&perm(p1.map((v,x)=>v^x))&&decompDegree(p1,5)===4,"quartic prescribed complete map");
const pTop=mobius(p1,5);
for(const a of range(32).filter(v=>pop(v)===4))ok(pTop[a]===((a&7)===7?a^7:0),"quartic wedge");
const nr=checkBranches(p1,q3,5);
ok(nr===0,"prescribed quartic negative fixture");

const all8=range(256), tb=all8.filter(x=>pop(x)===3), tRoot=128;
function top(lambda){
  const yf=lambda&120, b=((yf&40)<<1)^((yf&80)>>1), T=[];
  if(lambda&1)T.push(7);
  for(let j=3;j<7;j++)if(b>>j&1)T.push(120^(1<<j));
  if(lambda&2)T.push(bit("145"));
  if(lambda&4)T.push(bit("146"));
  if(lambda&128)T.push(bit("147"));
  return [T,b];
}
function gamma(T){
  let s=new Set;
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++)if(!(T[i]&T[j])){
    let v=255^T[i]^T[j];if(s.has(v))s.delete(v);else s.add(v);
  }
  return s;
}
function act(T,a,x,b){
  let h=0;
  // Work directly with the third difference of the cubic polynomial.
  const J=[0,a,x,b,a^x,a^b,x^b,a^x^b];
  for(const y of J)for(const t of T)if((y&t)===t)h^=1;
  return h;
}
function rank(vals){
  const ps=new Uint32Array(32);let r=0;
  for(let v of vals)while(v){const j=31-Math.clz32(v);if(ps[j])v^=ps[j];else{ps[j]=v;++r;break;}}
  return r;
}
function fwht(w){
  for(let j=1;j<w.length;j*=2)for(let i=0;i<w.length;i+=2*j)for(let t=i;t<i+j;t++){
    const a=w[t],b=w[t+j];w[t]=a+b;w[t+j]=a-b;
  }
  return w;
}
let labels=0, walsh=0;
for(const l of all8){
  const [T,b]=top(l), G=gamma(T);let B=[...G].reduce((a,x)=>a^x^tRoot,0);
  ok((b&&(l&1))?G.size===pop(b)&&B===b:G.size===0,"top gamma");
  if(B){
    ok(!pt(l&B),"top plane span certificate");
    const C=range(7).map(i=>range(7).reduce((r,j)=>r|act(T,B,1<<i,1<<j)<<j,0));
    ok(rank(C)<=2,"eligible contraction");++labels;
  }
  const vals=all8.map(x=>{
    const u=Number(Boolean(x&tRoot)), xp=x&127, u0=Number(Boolean(l&128));
    return 1-2*(T.reduce((v,m)=>v^Number((xp&m)===m),0)^(u*(pt(l&xp)^u0)));
  });
  ok(fwht(vals).every(x=>!(x&15)),"barrier has divisible Walsh");walsh+=256;
  ok(l===0||T.length>0,"injective top");
}
ok(labels===120,"top count");
let radical=all8.filter(x=>range(8).every(j=>{
  const [T]=top(1<<j);
  return range(7).every(i=>range(7).every(k=>act(T,x,1<<i,1<<k)===0));
}));
ok(String(radical)==="0,128","one common radical");
console.log("PASS complete pairs / parity equivalences / positive tests =",complete,parityChecks,positive);
console.log("PASS exact positive completion count / plane systems / their cosets =",actual,planeSystems,criticalChecks);
console.log("PASS eligible barrier labels / integer Walsh divisibilities =",labels,walsh);
