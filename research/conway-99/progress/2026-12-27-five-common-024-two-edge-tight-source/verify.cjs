#!/usr/bin/env node
'use strict';
// Regenerate the 371 tight boards and measure actual labeled receiver-key inventories.
// Pinned prior enumerators supply the old-board census, original Schur tests and canonicalization.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=process.argv[2]||path.resolve(__dirname,'..');
const get=(f,w)=>{const b=fs.readFileSync(path.join(root,f));const h=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');assert.equal(h,w);return b.toString('utf8')};
const s=get('2026-12-27-all-tight125-no-common-key-fano/verify.cjs','36d9fc1fe4f2713bf93c458bb91b203c7ccee127');
const bs=new Function('require','console','process',s.slice(0,s.indexOf('function Ds(board)'))+';return base')(require,{log:()=>{}},{argv:[]});assert.equal(bs.length,371);
const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24;};
const pp=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pp.push([i,j]);
const full=(1<<18)-1,all10=[];for(let d=0;d<=full;d++)if(pc(d)==10)all10.push(d);
let z=[0,0,0,0],hist={};
for(let [tt,q1,q2,match,A]of bs){let pn=Array.from({length:7},(_,i)=>A[i].slice(7).reduce((s,x,j)=>s+(x<<j),0)),np=A.slice(7).map(r=>r.slice(0,7).reduce((s,x,j)=>s+(x<<j),0)),pe=pp.filter(([i,j])=>A[i][j]),ne=[];
for(let i=0;i<18;i++)for(let j=0;j<i;j++)if(A[7+i][7+j])ne.push(1<<i|1<<j);if(pe.length!==2)continue;z[0]++;
for(let q of [q1,q2]){let [p,r]=pp[q],diag=1<<p|1<<r,g=pn[p]&pn[r];assert.equal(pc(g),2);assert(pe.every(([i,j])=>(1<<i|1<<j)&diag));
for(let[i,j]of pp){let am=1<<i|1<<j,K=127^am;if(am&diag||pe.some(([k,l])=>(K>>k&K>>l)&1))continue;assert(!A[i][j]);let w=[0,0,0,0];for(let v=0;v<18;v++){let c=pc(np[v]&K);assert(c<=3);w[c]|=1<<v;}
for(let D of all10){if(D&g)continue;z[1]++;let M=full^D;
 let slack=pc(D&(w[0]|w[3]))+3*pc(M&w[0])+pc(M&w[1]);if(slack>2)continue;z[2]++;
 if(ne.filter(e=>(e&D)===e).length>1)continue;z[3]++;
 let x=pc(D&pn[i]),y=pc(D&pn[j]);let ky=[Math.min(x,y),Math.max(x,y)].join(',');hist[ky]=(hist[ky]||0)+1;assert(x+y>=10);
}}}}
assert.deepEqual(z,[308,4932928,49638,40989]);assert.deepEqual(hist,{'5,6':19385,'4,7':3627,'5,7':4058,'6,6':4995,'5,5':4479,'4,6':4182,'3,7':263});
console.log('PASS 308 two-positive-edge tight sources: 4932928 cuts, 49638 old-slack, 40989 intrinsic-negedge; all violate A-to-D <=9.',hist);
