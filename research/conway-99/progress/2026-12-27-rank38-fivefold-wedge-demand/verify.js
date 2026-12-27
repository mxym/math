'use strict';
const assert = require('node:assert/strict');
const R=[53,77,83,106,154,166,169,212];
const pc=n=>n.toString(2).replaceAll('0','').length;
const N=R.map(x=>x<<8).concat(R.map((_,j)=>R.reduce((s,y,i)=>s+(((y>>j)&1)<<i),0)));
for(let a=0;a<16;a++){
 const tips=Array.from({length:16},(_,k)=>k).filter(k=>(N[a]>>k)&1);
 assert.equal(tips.length,4);
 const os=Array.from({length:16},(_,k)=>k).filter(k=>k!==a&&(k<8)===(a<8));
 assert.deepEqual(os.map(z=>pc(N[a]&N[z])).sort(),[1,1,2,2,2,2,2]);
 let holes=[];for(let i=0;i<4;i++)for(let j=0;j<i;j++)if(pc(N[tips[i]]&N[tips[j]])===1)holes.push([tips[i],tips[j]]);
 assert.equal(holes.length,1);const sa=os.filter(z=>pc(N[a]&N[z])===1);
 assert.deepEqual(sa.map(z=>tips.find(k=>N[z]>>k&1)).sort(),holes[0].sort());
}
const partition=()=>{let pairs=[];for(let i=0;i<5;i++)for(let j=0;j<i;j++)pairs.push([i,j]);
let w=[];for(let m=1;m<32;m++)if(pairs.some(([i,j])=>(m>>i&1)&&(m>>j&1)))w.push([m,pairs.reduce((s,[i,j],k)=>s+(((m>>i&1)&&(m>>j&1))<<k),0)]);
let all=[];function c(x,ms){if(x==1023){all.push(ms);return}let j=0;while(x>>j&1)j++;for(let [m,t]of w)if(!(x&t)&&(t>>j&1))c(x|t,ms.concat(m))}
c(0,[]);const perms=a=>a.length?a.flatMap(x=>perms(a.filter(y=>y!=x)).map(b=>[x,...b])):[[]];let pi=perms([0,1,2,3,4]),seen=new Set(),ret=[];
for(let ms of all){let key=ms.slice().sort((a,b)=>a-b).join(',');if(seen.has(key))continue;for(let p of pi){seen.add(ms.map(m=>p.reduce((s,b,a)=>s+(((m>>a)&1)<<b),0)).sort((a,b)=>a-b).join(','))}ret.push(ms)}
return [all.length,ret]};
const [n,reps]=partition();assert.equal(n,32);assert.deepEqual(reps.map(bs=>bs.map(pc).sort().join('')),['2222222222','22222223','222233','22224','5']);
const slots=99*(14*13/2-7);assert.equal(slots,8316);
for(const [D,H] of [[350,336],[370,2256],[380,3216]])assert.equal(96*D-4*slots,H);
for(let k=1;k<=2;k++)for(let nx=0;nx<=2;nx++)for(let ny=0;ny<=2;ny++)if(nx+ny===2+k){const paths=nx*ny*(ny-1)/2+ny*nx*(nx-1)/2;assert.ok(paths<=2*k)}
console.log('PASS all 16 local 4-tip decks, 8316 paths, 32 labelled clique partitions / five orbits, exceptional accounting 1/4, and 336 / 2256 / 3216.');
