'use strict';
// node verify.js, only the standard library
const assert=require('node:assert/strict');
const col=[53,77,83,106,154,166,169,212], U=Array.from({length:8},(_,i)=>i);
const row=U.map(i=>U.reduce((a,j)=>a+((col[j]>>i&1)<<j),0));
const pop=Array.from({length:256},(_,x)=>x.toString(2).replace(/0/g,'').length);
function deficit(B){const E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){const d=2-pop[B[i]&B[j]];assert(d===0||d===1);if(d)E.push([i,j]);}assert.equal(E.length,8);return Array.from({length:256},(_,x)=>E.filter(([i,j])=>(x>>i&1)&&(x>>j&1)).length)}
const div=[deficit(row),deficit(col)],B=[row,col],side=[[],[]];
for(let b=0;b<2;b++)for(let p=0;p<256;p++)for(let n=0;n<256;n++)if(!(p&n)){
 const mask=p|n, v=U.map(i=>((p>>i)&1)-((n>>i)&1)),opp=B[1-b].map(z=>pop[z&p]-pop[z&n]);
 side[b].push({p,n,v,opp,bal:pop[p]-pop[n],m:pop[mask],e:[div[b][p],div[b][n]]});
}
const types=[16,20,24], allowed=types.map(()=>Array(17).fill(false));
let pairs=0;for(const p of side[0])for(const n of side[1]){
 if(p.bal!==n.bal)continue;pairs++;
 const ok=[true,true,true], siz=p.m+n.m;
 for(const [v,u] of [[p,n],[n,p]]) for(let sg=0;sg<2;sg++){
   const mask=sg?v.n:v.p, sign=sg?-1:1;
   const available0=sg?pop[v.p]+pop[u.p]:pop[v.n]+pop[u.n];
   let d=0,mx=0;
   for(let i=0;i<8;i++)if(mask>>i&1){const h=4+sign*u.opp[i];d+=h;mx=Math.max(mx,h);if(B[v===p?0:1][i]&(sg?u.n:u.p))ok[0]=false;}
   for(let j=0;j<3;j++){const k=types[j]/2-available0;if(k<0||d>Math.min(2*k,k+v.e[sg])||mx>k)ok[j]=false;}
 }
 for(let j=0;j<3;j++)if(ok[j])allowed[j][siz]=true;
}
const actual=allowed.map(z=>z.flatMap((x,i)=>x?[i]:[]));
assert.deepEqual(actual,[[0,2,4,6],[0,2,4,6,8],[0,2,4,6,8]]);
function perms(a){return a.length?a.flatMap(v=>perms(a.filter(x=>x!==v)).map(p=>[v,...p])):[[]];}
const e=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
function shapes(S){
 const use=perms([0,1,2,3]).filter(p=>S.every((v,i)=>v===S[p[i]])),data=new Map();
 for(let a=0;a<=16;a+=2)for(let b=0;b<=16;b+=2){let c=S[0]-a-b,d=(S[0]+S[1]+S[2]-S[3])/2-a-b;
  const n=[a,b,c,d,S[1]-a-d,S[2]-b-d];if(n.some(x=>x<0||(x&1)))continue;
  const im=use.map(p=>e.map(([i,j])=>n[e.findIndex(t=>t.includes(p[i])&&t.includes(p[j]))]));
  const key=im.map(r=>r.map(x=>String(x).padStart(2,'0')).join(',')).sort()[0];data.set(key,key.split(',').map(Number));
 }
 const alive=[...data.values()].filter(n=>e.every(([i,j],k)=>S[i]!==16||!!allowed[types.indexOf(S[j])][n[k]]));
 return [data.size,alive.sort((a,b)=>JSON.stringify(a).localeCompare(JSON.stringify(b)))];
}
const A=shapes([16,16,16,24]),C=shapes([16,16,20,20]);
assert.equal(A[0],7);assert.deepEqual(A[1],[[4,4,8,4,8,8]]);assert.equal(C[0],25);assert.equal(C[1].length,6);
console.log('PASS',pairs,'equal-balance signed C8 assignments;',JSON.stringify(actual),'; A 7 ->',JSON.stringify(A[1]),'; C 25 ->',JSON.stringify(C[1]));
