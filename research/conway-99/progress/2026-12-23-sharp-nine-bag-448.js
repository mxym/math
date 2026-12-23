// Independent integer replay of the sharp nine-bag coordinate shift.
'use strict';
const assert=require('node:assert/strict');
const rt=[1,-1,1,-1,-1],E=[[0,1],[1,2],[2,3],[0,3],[0,4]],coeff=[-1,2,-2,2,3];
const adj=rt.map((_,i)=>new Set(E.filter(([a,b])=>a===i||b===i).map(([a,b])=>a===i?b:a)));
const D=[0,0,1,-2,-2,-6,-2,-6,2,3,4,3,5,4,0,4,8,8,0,-8,8,12,-8],pair=[];
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)pair.push([i,j]);
const cap=pair.map(([i,j])=>2-Number(adj[i].has(j))-[...adj[i]].filter(k=>adj[j].has(k)).length);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);let hist=[],number=0;
for(let mask=0;mask<32;mask++){
 let b=rt.map((_,i)=>Number((mask&(1<<i))>0));
 if(pair.some(([i,j],k)=>!cap[k]&&b[i]&&b[j])||adj.some((a,i)=>[...a].reduce((s,j)=>s+b[j],0)>2-b[i]))continue;
 let row=new Set;
 for(let a=0;a<=9;a++)for(let z=0;z<=9-a;z++){
  if(b.some((v,i)=>v&&(rt[i]>0?a:z)))continue;
  const c=[1,a,z,...b,...b.map((v,i)=>v*(rt[i]>0?z:a)),...pair.map(([i,j])=>b[i]*b[j])];
  const slack=(a-z)**2+a*z-dot(D,c);assert(slack>=0);
  if(!slack)row.add(a-z-dot(b,coeff));number++;
 }
 hist.push([mask,[...row].sort((a,b)=>a-b)]);
}
assert.equal(number,133);
assert.deepEqual(hist,[[0,[-1,0]],[1,[-1,0]],[2,[-1,0]],[3,[-1]],[4,[-1,0]],[6,[0]],[8,[-1,0]],[9,[-1]],[12,[0]],[16,[-1,0]],[17,[-2]],[18,[-1]],[20,[-1]],[22,[]],[24,[-1]],[28,[]]]);
assert.deepEqual(rt.map((v,i)=>9*v+3*coeff[i]-[...adj[i]].reduce((s,j)=>s+coeff[j],0)),[-1,0,-1,0,1]);
assert.equal(coeff.reduce((a,b)=>a+b,0),4);
console.log('PASS: 133 columns, only mask17 is a negative double; five roots -1,0,-1,0,1, charge4');
