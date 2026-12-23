const assert=require('node:assert/strict');
const N=[53,77,83,106,154,166,169,212],I=[0,1,2,3,4,5,6,7],row=I.map(i=>N.reduce((s,x,j)=>s+((x>>i&1)<<j),0));
const pc=x=>{let c=0;while(x){x&=x-1;c++}return c};
for(const M of [row,N])for(let p of I){const q=M[p],r=q^255,W=I.filter(i=>i!==p);assert.equal(pc(q),4);
assert.deepEqual(W.map(i=>pc(M[i]&q)).sort(),[1,1,2,2,2,2,2]);assert.deepEqual(W.map(i=>pc(M[i]&r)).sort(),[2,2,2,2,2,3,3]);
let singles=W.filter(i=>pc(M[i]&q)===1);assert((M[singles[0]]&M[singles[1]]&q)===0)}
console.log('PASS: both shores, all sixteen roots, all complementary spectra and the two distinct single-parent Q positions.');