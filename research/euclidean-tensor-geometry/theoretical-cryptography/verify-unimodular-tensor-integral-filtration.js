#!/usr/bin/env node
'use strict';
// Exact integer checks for independent instances of the tensor-filtration argument.
const ok=(x,s)=>{if(!x)throw Error(s);};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const pop=x=>{let n=0;while(x){x&=x-1;n++;}return n;};
const dot=(x,y)=>x.reduce((s,t,i)=>s+t*y[i],0);
function box(n,b,visit){let x=Array(n).fill(0);function rec(i){if(i===n){visit(x);return;}for(let j=-b;j<=b;j++){x[i]=j;rec(i+1);}}rec(0);}
function connected(v){const p=Array.from({length:v},(_,i)=>i);function get(j){while(p[j]!==j)j=p[j];return j;}return (i,j)=>{i=get(i);j=get(j);if(i===j)return true;p[j]=i;return false;};}
function spanning(v,e,mask=(1<<e.length)-1){const conn=connected(v),tree=[],free=[];for(let x=0;x<e.length;x++)if(mask>>x&1){if(conn(...e[x]))free.push(x);else tree.push(x);}return {tree,free};}
function graphBasis(v,e,mask){
  const {tree,free}=spanning(v,e,mask),adj=Array.from({length:v},()=>[]);
  for(const k of tree){const [i,j]=e[k];adj[i].push([j,k,1]);adj[j].push([i,k,-1]);}
  const basis=[];
  function route(from,to,prev,out){if(from===to)return true;for(const [j,k,d] of adj[from])if(j!==prev&&route(j,to,from,out)){out[k]=d;return true;}return false;}
  for(const k of free){const [i,j]=e[k],x=Array(e.length).fill(0);x[k]=1;ok(route(j,i,-1,x),'forest path');basis.push(x);}
  return {basis,free};
}
function balance(v,e,values){let a=Array(v).fill(0);e.forEach(([i,j],k)=>{a[i]+=values[k];a[j]-=values[k];});return a.every(t=>t===0);}
function parityLift(v,e,mask){
  let rest=mask, x=Array(e.length).fill(0);
  while(rest){
    const k=e.findIndex((_,i)=>rest>>i&1);const start=e[k][0];let u=start;
    do{
      const g=e.findIndex((f,i)=>rest>>i&1&&f.includes(u));ok(g>=0,'closed even-degree walk');
      if(e[g][0]===u){x[g]=1;u=e[g][1];}else{x[g]=-1;u=e[g][0];}
      rest^=1<<g;
    }while(u!==start);
  }
  ok(balance(v,e,x),'integer circulation');return x;
}
function pairs(k){return Array.from({length:k},(_,i)=>Array.from({length:k-i-1},(_,j)=>[i,i+j+1])).flat();}
function bip(k,n){return Array.from({length:k},(_,i)=>Array.from({length:n},(_,j)=>[i,k+j])).flat();}
let words=0,forms=0,quotients=0,latticeVectors=0;
for(const [v,e] of [[4,pairs(4)],[5,pairs(5)],[6,bip(3,3)],[7,bip(3,4)]]){
  const all=(1<<e.length)-1,w=e.map((_,i)=>1+(i*7+v)%5),best=[null];
  for(let S=1;S<=all;S++){const f=spanning(v,e,S).free.length;if(!f)continue;const W=w.reduce((s,u,j)=>s+((S>>j&1)?u:0),0);if(!best[f]||W<best[f][0])best[f]=[W,S];}
  for(let r=1;r<best.length;r++){
    const [weight,S]=best[r],{basis,free}=graphBasis(v,e,S);
    ok(free.length===r,'exact support rank');
    const Q=Array.from({length:r},()=>Array(r).fill(0)),seen=new Set();
    for(let u=0;u<1<<r;u++){
      const y=e.map((_,j)=>basis.reduce((s,x,k)=>s^((u>>k&1)&&(x[j]!==0)?1:0),0));
      const m=y.reduce((s,x,j)=>s|(x<<j),0);
      ok(!seen.has(m)&&(m&~S)===0,'distinct binary words');seen.add(m);
      const z=parityLift(v,e,m);
      ok(z.every((x,j)=>Math.abs(x)===y[j]),'full support parity lift');
      const f=free.map(k=>z[k]);
      ok(e.every((_,j)=>z[j]===dot(f,basis.map(x=>x[j]))),'exact basis reconstruction');
      for(let i=0;i<r;i++)for(let j=0;j<r;j++)Q[i][j]+=f[i]*f[j];
      words++;
    }
    const p=1<<(r-1), form=x=>x.reduce((s,z,i)=>s+z*dot(x,Q[i]),0);let num=0;
    for(let i=0;i<e.length;i++){
      const z=basis.map(c=>c[i]);if(S>>i&1){ok(form(z)===p,'coordinate functional shortest');num+=w[i]*form(z);}else ok(form(z)===0,'unused coordinate');
    }
    ok(num===p*weight,'attaining tensor energy');forms++;
    box(r,2,x=>{if(x.some(Boolean)){ok(form(x)>=p,'exact minimum check');latticeVectors++;}});
    for(const q of [2,4,6])for(let j=0;j<32;j++){
      const c=free.map((_,i)=>(j*(i+3)+i*i)%q),x=e.map((_,i)=>dot(c,basis.map(z=>z[i])));
      const red=z=>((z%q)+q)%q;
      const z=x.map(red),bal=Array(v).fill(0);e.forEach(([i,k],b)=>{bal[i]+=z[b];bal[k]-=z[b];});
      ok(bal.map(red).every(t=>t===0)&&free.every((k,i)=>z[k]===c[i]),'modular exact restriction');
      quotients++;
    }
  }
}
let checked=0;
const q=(a,b)=>2*a*a+2*a*b+5*b*b,levels=[Infinity,Infinity,Infinity,Infinity];
box(4,6,([a,b,c,d])=>{
  const Q=q(a+c,b+d)+2*q(a,b)+4*q(c,d);if(Q>50)return;
  [a,b,c,d].forEach((x,i)=>{if(x)levels[i]=Math.min(levels[i],Q);});
  ok((Q>=6||!a)&&(Q>=15||!b)&&(Q>=10||!c)&&(Q>=25||!d),'weighted filtration');
  checked++;
});
ok(eq(levels,[6,15,10,25]),'sharp generated levels');
let partitions=0;
for(let p=2;p<=8;p++){const x=Array(p).fill(0),best=Array(p+1).fill(Infinity);
  function rec(i,blocks){if(i===p){const cut=pairs(p).filter(([a,b])=>x[a]!==x[b]).length;best[blocks]=Math.min(best[blocks],cut);partitions++;return;}
    for(let j=0;j<=blocks;j++){x[i]=j;rec(i+1,Math.max(blocks,j+1));}}
  rec(1,1);
  for(let r=1;r<p;r++)ok(best[r+1]===r*(2*p-r-1)/2,'complete graph support hierarchy');
}
function det(M){const A=M.map(x=>x.map(BigInt)),n=A.length;let s=1n,h=1n;
  for(let i=0;i<n-1;i++){
    let j=i;while(j<n&&A[j][i]===0n)j++;if(j===n)return 0n;
    if(i!==j){[A[i],A[j]]=[A[j],A[i]];s=-s;}
    const u=A[i][i];for(let r=i+1;r<n;r++){for(let c=i+1;c<n;c++){
      const a=u*A[r][c]-A[r][i]*A[i][c];ok(a%h===0n,'Bareiss division');A[r][c]=a/h;}
      A[r][i]=0n;}h=u;
  }return s*A[n-1][n-1];}
{
  const faces=["123","124","135","146","156","236","245","256","345","346"].map(x=>[...x].reduce((s,j)=>s|(1<<(Number(j)-1)),0));
  const v=Array.from({length:63},(_,i)=>i+1).filter(i=>faces.some(z=>(i&z)===i));
  const lookup=new Map(),e=[];
  for(const [i,j] of pairs(v.length))if((v[i]&v[j])===v[i]){lookup.set(i+','+j,e.length);e.push([i,j]);}
  const F=[];
  for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)for(let k=j+1;k<v.length;k++)
    if(lookup.has(i+','+j)&&lookup.has(i+','+k)&&lookup.has(j+','+k))
      F.push([lookup.get(i+','+j),lookup.get(j+','+k),lookup.get(i+','+k)]);
  const conn=connected(v.length),free=[];
  for(let i=0;i<e.length;i++)if(conn(...e[i]))free.push(i);
  ok(eq([v.length,e.length,F.length,free.length],[31,90,60,60]),'barycentric dimensions');
  const M=free.map(i=>F.map(([a,b,c])=>(a===i||b===i)?1:c===i?-1:0));
  const d=det(M);ok(d===2n||d===-2n,'integral index exactly 2');console.log('PASS triangulated projective plane:',v.length,e.length,F.length,String(d));
}
console.log('PASS exact parity realizations (forms, words, lattice vectors, quotient computations):',forms,words,latticeVectors,quotients);
console.log('PASS weighted filtration vectors and complete-graph partitions:',checked,partitions);
