'use strict';
const assert=require('node:assert/strict');
const I=Array.from({length:14},(_,i)=>i),mate=i=>i^1;
const pairs=I.flatMap(i=>I.slice(i+1).filter(j=>j!=mate(i)).map(j=>[i,j]));
const triples=I.flatMap(i=>I.slice(i+1).filter(j=>j!=mate(i)).flatMap(j=>I.slice(j+1).filter(k=>k!=mate(j)&&k!=mate(i)).map(k=>[i,j,k])));
assert.equal(pairs.length,84);assert.equal(triples.length,280);
// Four exceptional endpoints for q=[0,2]. An independent remaining edge not a native mate or q may be a side or the diagonal.
let s=[0,1,2,3],u=s.flatMap((i,k)=>s.slice(k+1).filter(j=>j!=mate(i)&&!(i==0&&j==2)).map(j=>[i,j]));assert.deepEqual(u,[[0,3],[1,2],[1,3]]);
// Cross-sectional check of the high case, independent of the defect count: after 3 cycles in N(p) v N(q) residual is 3+3.
// 0 is the last ordinary row/column and 1,2 are paired to the two common neighbors. No fixed cross contact between like special indices.
let a=[];for(let m=0;m<512;m++){let A=[0,1,2].map(i=>[0,1,2].map(j=>(m>>(3*i+j))&1));if(A[1][1]||A[2][2])continue;if(A.some((r,i)=>r.reduce((u,v)=>u+v,0)!=(i?1:2)||A.reduce((u,r)=>u+r[i],0)!=(i?1:2)))continue;a.push(m)}assert.deepEqual(a,[78,99,141]);
assert.equal(99*14*6,8316);assert.equal(99*280,27720);assert.equal(99*84*2+8316/2,20790);assert.equal(99*280-8316/2,23562);assert.equal(Math.floor(20790/8),2598);assert.equal(3*2598,7794);assert.equal(15029-7794,7235);
console.log('PASS',pairs.length,triples.length,u,a,'K <= min(3118,floor((20790+9P)/8))');
