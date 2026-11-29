#!/usr/bin/env node
'use strict';
// Exact integer (BigInt) oracle, for synthetic forward specifications only.
const assert=(x,s)=>{if(!x)throw Error(s)};
const abs=x=>x<0n?-x:x;
const mod=(x,q)=>((x%q)+q)%q;
const runBox=(n,l,h,f)=>{
  const a=Array(n).fill(l);
  function rec(i){if(i===n){f(a);return}for(let v=l;v<=h;++v){a[i]=v;rec(i+1)}}
  rec(0)
};
function energy(Q,u){
  let e=0n;for(let i=0;i<u.length;++i){
    e+=Q[i][i]*u[i]*u[i];
    for(let j=0;j<i;++j)e+=2n*Q[i][j]*u[i]*u[j];
  }
  return e
}
const zrow=n=>Array(n).fill(0n);
const unit=(n,i,s=1n)=>zrow(n).map((_,j)=>i===j?s:0n);
const key=u=>u.join(',');
function setMin(M,k,e){if(!M.has(k)||e<M.get(k))M.set(k,e)}
function shape(off,d){
  const n=d.length,Q=Array.from({length:n},()=>zrow(n));
  for(const [i,j,w] of off)Q[i][j]=Q[j][i]=BigInt(w);
  for(let i=0;i<n;++i)Q[i][i]=BigInt(d[i]);
  return Q
}
const delta=Q=>Q.map((a,i)=>a[i]-a.reduce((s,x,j)=>s+(i===j?0n:abs(x)),0n));
const supportLower=(Q,u)=>u.reduce((acc,x,i)=>acc+(x===0n?0n:Q[i][i]-
  2n*u.slice(0,i).reduce((s,y,j)=>s+(y===0n?0n:abs(Q[i][j])),0n)),0n);
let exRows=0,pairs=0,clipFails=0;
function exactMarked(Q,q){
  const n=Q.length,D=delta(Q),dmin=D.reduce((a,b)=>a<b?a:b);
  assert(dmin>0n,'strict margin');
  const h=q/2n,standard=new Map();
  runBox(n,-h,h,u=>setMin(standard,key(u.map(x=>mod(x,q))),energy(Q,u)));
  const W=[...standard.values()].reduce((a,b)=>a>b?a:b);
  let L=0n;while(dmin*(L+1n)*(L+1n)<=W)L++;
  const M=new Map();
  runBox(n,-L,L,u=>{
    exRows++;
    const r=u.map(x=>mod(x,q)),supp=r.map(x=>x?1n:0n),e=energy(Q,u);
    const lower=supportLower(Q,supp)+u.reduce((s,x,i)=>s+D[i]*(x*x-supp[i]),0n);
    assert(e>=lower,'signed lower bound');
    if(q===2n){
      const clipped=supp.map((t,i)=>u[i]<0n?-t:t);
      assert(e-energy(Q,clipped)>=u.reduce((s,x,i)=>s+D[i]*(x*x-supp[i]),0n),'binary clipping')
    }
    setMin(M,key(r),e);
  });
  assert(M.size===standard.size,'box covers the support');
  for(let i=0;i<n;++i)assert(M.get(key(unit(n,i)))===Q[i][i],'singleton');
  for(let i=0;i<n;++i)for(let j=0;j<i;++j){
    const e=[];
    for(const s of [-1n,1n]){
      const v=unit(n,i);v[j]=mod(s,q);e.push(M.get(key(v)))
    }
    const b=Q[i][i]+Q[j][j]-2n*abs(Q[i][j]);
    assert(e[0]>=b&&e[1]>=b,'pair lower');
    if(q===2n||!Q[i][j])assert(e[0]===b&&e[1]===b,'pair tied');
    else {
      const a=Q[i][j]>0n?0:1;
      const gap=4n*abs(Q[i][j])<3n*dmin?4n*abs(Q[i][j]):3n*dmin;
      assert(e[a]===b&&e[1-a]>=b+gap,'pair orientation');
    }
    pairs++;
  }
  for(const [k,e] of M)if(e<standard.get(k))clipFails++;
  return M
}
for(let q=2n;q<=8n;++q){
  for(const c of [-3,-2,-1,0,1,2,3])
    for(const i of [1,2])exactMarked(shape([[0,1,c]],[Math.abs(c)+i,Math.abs(c)+1]),q);
  if(q<=5n)for(const A of [[1,2,-2],[-2,1,-1],[2,0,-1]]){
    const r=[Math.abs(A[0])+Math.abs(A[1]),Math.abs(A[0])+Math.abs(A[2]),Math.abs(A[1])+Math.abs(A[2])];
    exactMarked(shape([[0,1,A[0]],[0,2,A[1]],[1,2,A[2]]],r.map(x=>x+1)),q)
  }
}
assert(clipFails>0,'fixture must include general nearest-representative failures');
function spins(Q,T){
  const n=Q.length,ind=Array.from({length:n},(_,i)=>i).filter(i=>T>>i&1);
  let e=null;
  runBox(ind.length,0n,1n,s=>{
    const u=zrow(n);ind.forEach((j,i)=>u[j]=2n*s[i]-1n);
    const k=energy(Q,u);if(e===null||k<e)e=k
  });
  return e
}
let cycles=0,proper=0;
for(let n=3;n<=8;++n)for(let b=0;b<1<<n;++b){
  const off=Array.from({length:n},(_,j)=>[j,(j+1)%n,(1+j%3)*(b>>j&1?-1:1)]);
  const W=3n,d=Array(n).fill(2n*W+1n),Q=shape(off,d);
  const full=(1<<n)-1,supp=zrow(n).map(()=>1n);
  const neg=off.filter(e=>e[2]<0).length;
  assert(spins(Q,full)===supportLower(Q,supp)+(neg%2===n%2?0n:4n),'cycle gap');
  cycles++;
  if(b<2)for(let T=0;T<full;++T){
    const v=zrow(n).map((_,i)=>T>>i&1?1n:0n);
    assert(spins(Q,T)===supportLower(Q,v),'induced forest has no frustration');
    proper++
  }
}
const switchSig=Q=>{
  let best=null;const n=Q.length;
  runBox(n,0n,1n,u=>{
    const vals=[];for(let i=0;i<n;++i)for(let j=0;j<i;++j)
      vals.push(Q[i][j]*(u[i]===u[j]?1n:-1n));
    const s=key(vals);if(best===null||s<best)best=s
  });
  return best
};
const sc=new Map(),cs=new Map();
const es=[];for(let i=0;i<4;++i)for(let j=0;j<i;++j)es.push([i,j]);
runBox(es.length,-1n,1n,w=>{
  const Q=shape(es.map(([i,j],k)=>[i,j,w[k]]),[5,5,5,5]);
  const s=switchSig(Q),e=key(Array.from({length:16},(_,T)=>spins(Q,T)));
  assert(!sc.has(s)||sc.get(s)===e,'switching invariance');
  assert(!cs.has(e)||cs.get(e)===s,'profile inverse');
  sc.set(s,e);cs.set(e,s)
});
let tiers=0,witnesses=0;
for(let q=2n;q<=7n;++q){
  const n=3,Q=shape([[0,1,1],[1,2,-1]],[3,6,3]);
  const E=exactMarked(Q,q), M=new Map();
  const mark=u=>[mod(u[0]+u[1],q),mod(u[1]+u[2],q),mod(u[2],q)];
  for(const [k,e] of E)M.set(key(mark(k.split(',').map(BigInt))),e);
  let H=new Set([key(zrow(n))]);
  for(const tier of [[0,2],[1]]){
    const rest=[...M].filter(([k])=>!H.has(k));
    const val=rest.reduce((a,[_,e])=>a===null||e<a?e:a,null);
    const attained=new Set(rest.filter(([_,e])=>e===val).map(([k])=>k));
    const expected=new Set(tier.flatMap(i=>[-1n,1n].map(s=>key(mark(unit(n,i,s))))));
    assert(val===Q[tier[0]][tier[0]]&&attained.size===expected.size&&[...expected].every(k=>attained.has(k)),'intrinsic tier');
    for(const i of tier){
      const v=mark(unit(n,i)),next=new Set();
      for(const k of H){const x=k.split(',').map(BigInt);for(let t=0n;t<q;++t)next.add(key(x.map((xi,j)=>mod(xi+t*v[j],q))))}
      H=next;
    }
    tiers++
  }
  const Q0=shape([[0,1,-1]],[2,2]),Q1=shape([[0,1,1]],[2,2]);
  const E0=exactMarked(Q0,q),E1=exactMarked(Q1,q);
  for(const [k,e] of E1){
    const [u,v]=k.split(',').map(BigInt);
    assert(E0.get(key([mod(u+v,q),v]))===e,'uniform factor-two obstruction');
    witnesses++
  }
}
console.log('PASS exact box rows / pair probes / non-nearest rows:',exRows,pairs,clipFails);
console.log('PASS oriented cycles / proper subsets / signed switching classes:',cycles,proper,sc.size);
console.log('PASS intrinsic tiers / boundary shear energy identities:',tiers,witnesses);
