// Node.js standard library. Active negative triangles as vertices, eligible pairs as edges.
'use strict';
const es=[];for(let i=0;i<6;i++)for(let j=0;j<i;j++)es.push([i,j]);
const all=Array(16).fill(0),active=Array(16).fill(0);
for(let mask=0;mask<32768;mask++){
 const e=es.filter((t,i)=>(mask>>i)&1);
 if(!e.every(t=>e.filter(v=>v.every(x=>!t.includes(x))).length<=4))continue;
 all[e.length]++;if(new Set(e.flat()).size===6)active[e.length]++;
}
if(all[10]!==6||active[10]!==0||active[9]===0||all.slice(11).some(n=>n)) throw Error('coverage');
console.log('all',all,'all 6 active',active,'PASS 32768');
